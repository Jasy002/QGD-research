"""QML stage main experiment (QML_PROTOCOL.md).
usage (from analysis/QML):
  python3 scripts/qml_main.py --stage models     # fit Q1, B3, B4, B5-MF, B5-WL (+ controls) -> data/preds_*.npz
  python3 scripts/qml_main.py --stage noise      # Q1 trained/evaluated on finite-shot / noisy-analog features
  python3 scripts/qml_main.py --stage family     # element-class holdout
  python3 scripts/qml_main.py --stage evaluate   # frozen B0 decision layer for every model -> results/qml_results.json
"""
import os, sys, json, time, datetime, platform
import numpy as np, pandas as pd
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qml_common import setup, DATA, RES, QSEED, LEVELS, PRIMARY_LEVEL, NSUB, wl_keep  # noqa: E402
import krr  # noqa: E402

STAGE = sys.argv[sys.argv.index("--stage") + 1]
C = setup()
ns, E = C["ns"], C["E"]
d, por = ns["d"], ns["por"]
N = len(d)
F = np.load(os.path.join(DATA, "features_ideal.npz"))
U = F["U"]
pos = np.full(N, -1); pos[U] = np.arange(len(U))
BC = {lv: ns["correct"](d["b_" + lv].values.astype(float), ns["BOND"], por == "TRAIN")[0] for lv in LEVELS}
fold = C["fold"]
sub, tr_edge = C["sub"], C["tr_edge_mol"]
os.makedirs(RES, exist_ok=True)


def Ymat(mols):
    return np.stack([BC[lv][mols] for lv in LEVELS], 1)


def run_kernel(kind, X, train_mols, Y=None, hp=None, pred_mols=None, xfit=True):
    """X rows aligned with U. Returns g (N x L, NaN outside predicted molecules), hp, cv table, seconds"""
    t0 = time.time()
    pred_mols = U if pred_mols is None else pred_mols
    Y = Ymat(train_mols) if Y is None else Y
    rep = krr.Rep(kind, X, pos[train_mols])
    table = None
    if hp is None:
        hp, table = krr.tune(rep, pos[train_mols], Y, fold[train_mols])
    g = np.full((N, len(LEVELS)), np.nan)
    groups = {}
    for j, k in enumerate(hp):
        groups.setdefault(k, []).append(j)
    for (h, lam), js in groups.items():
        g[pred_mols[:, None], np.array(js)[None, :]] = krr.fit_predict(rep, pos[train_mols], Y[:, js], h, lam, pos[pred_mols])
        if xfit:  # cross-fitted predictions for TRAIN-edge molecules (used only by the frozen scale model)
            for f in np.unique(fold[tr_edge]):
                trm = fold[train_mols] != f
                pm = tr_edge[fold[tr_edge] == f]
                g[pm[:, None], np.array(js)[None, :]] = krr.fit_predict(rep, pos[train_mols[trm]], Y[trm][:, js], h, lam, pos[pm])
    return g, [list(map(float, k)) for k in hp], table, time.time() - t0


def run_b3():
    """strongest classical ML: histogram gradient boosting, full TRAIN, RDKit descriptors + Morgan counts"""
    from sklearn.ensemble import HistGradientBoostingRegressor
    t0 = time.time()
    b3idx, B3 = F["b3idx"], F["B3"].astype(np.float64)
    B3[~np.isfinite(B3)] = np.nan
    p3 = np.full(N, -1); p3[b3idx] = np.arange(len(b3idx))
    trainm = C["train_idx"]
    g = np.full((N, len(LEVELS)), np.nan)

    def model():
        return HistGradientBoostingRegressor(max_iter=600, learning_rate=0.1, max_leaf_nodes=63, early_stopping=True,
                                             validation_fraction=0.1, random_state=QSEED)
    for j, lv in enumerate(LEVELS):
        y = BC[lv]
        m = model().fit(B3[p3[trainm]], y[trainm])
        g[U, j] = m.predict(B3[p3[U]])
        for f in np.unique(fold[tr_edge]):
            tm = trainm[fold[trainm] != f]; pm = tr_edge[fold[tr_edge] == f]
            g[pm, j] = model().fit(B3[p3[tm]], y[tm]).predict(B3[p3[pm]])
        print("B3", lv, time.time() - t0, flush=True)
    return g, time.time() - t0


def save(name, g, meta):
    np.savez_compressed(os.path.join(DATA, f"preds_{name}.npz"), g=g[U].astype(np.float64))
    mp = os.path.join(DATA, "preds_meta.json")
    M = json.load(open(mp)) if os.path.exists(mp) else {}
    M[name] = meta
    json.dump(M, open(mp, "w"), indent=1)
    print("saved", name, meta.get("seconds"), flush=True)


def load_pred(name):
    g = np.full((N, len(LEVELS)), np.nan)
    g[U] = np.load(os.path.join(DATA, f"preds_{name}.npz"))["g"]
    return g


WLF = F["WL"][:, wl_keep(F["WL"], pos[sub])]
REPS = dict(Q1=("rbf", F["QGD"]), B5MF=("rbf", F["MF"]), B5WL=("rbf", WLF), B4=("tanimoto", F["MB"]))

if STAGE == "models":
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else None
    HP = {}
    for name, (kind, X) in REPS.items():
        if only and name not in only:
            continue
        g, hp, table, sec = run_kernel(kind, X, sub)
        HP[name] = hp
        save(name, g, dict(kind=kind, hp=hp, cv=table, seconds=sec, n_train=int(len(sub))))
    if not only or "B3" in only:
        g, sec = run_b3()
        save("B3", g, dict(kind="HGB", seconds=sec, n_train=int(len(C["train_idx"]))))
    if not only or "controls" in only:
        M = json.load(open(os.path.join(DATA, "preds_meta.json")))
        hpQ = [tuple(x) for x in M["Q1"]["hp"]]
        hpM = [tuple(x) for x in M["B5MF"]["hp"]]
        rng = np.random.default_rng(QSEED + 1)
        # shuffled labels (Q1 representation, Q1 hyper-parameters)
        Ysh = Ymat(sub)[rng.permutation(len(sub))]
        g, hp, _, sec = run_kernel("rbf", F["QGD"], sub, Y=Ysh, hp=hpQ)
        save("CTRL_shuffled", g, dict(hp=hp, seconds=sec))
        # random graph-independent features with the same dimension (Q1 hyper-parameters)
        RF = np.random.default_rng(QSEED + 2).standard_normal(F["QGD"].shape).astype(np.float32)
        g, hp, _, sec = run_kernel("rbf", RF, sub, hp=hpQ)
        save("CTRL_randfeat", g, dict(hp=hp, seconds=sec))
        # circuit-depth / evolution-time sensitivity: first T time points (t_max = 0.5 T)
        for T in (2, 4):
            cols = np.arange(T * 18)
            for nm, X, hpx in (("Q1", F["QGD"], hpQ), ("B5MF", F["MF"], hpM)):
                g, hp, _, sec = run_kernel("rbf", X[:, cols], sub, hp=hpx)
                save(f"{nm}_T{T}", g, dict(hp=hp, seconds=sec, times=T))
        # small-data regime (re-tuned), nested subsamples of the matched subsample
        for n in (500, 2000):
            s2 = np.sort(np.random.default_rng(QSEED + 3).choice(sub, n, replace=False))
            for nm, (kind, X) in REPS.items():
                g, hp, _, sec = run_kernel(kind, X, s2)
                save(f"{nm}_n{n}", g, dict(hp=hp, seconds=sec, n_train=n))

if STAGE == "noise":
    M = json.load(open(os.path.join(DATA, "preds_meta.json")))
    hpQ = [tuple(x) for x in M["Q1"]["hp"]]
    FN = np.load(os.path.join(DATA, "features_noise.npz"))
    idx = FN["idx"]
    for mode in ("shots100", "shots1000", "shots10000", "analog"):
        X = F["QGD"].copy()
        X[pos[idx]] = FN[mode]  # noisy features for every molecule used in training or in an edge
        g, hp, _, sec = run_kernel("rbf", X, sub, hp=hpQ)
        save(f"Q1_{mode}", g, dict(hp=hp, seconds=sec, sim_seconds=float(FN["sec_" + mode]),
                                   note="CAL molecules outside edges keep ideal-feature predictions (enter only the 2B envelope)"))

if STAGE == "family":
    # element-class holdout (mirrors the frozen S1 `loeo`): the class is removed from the bond-correction fit, the
    # Delta-model training set, the TRAIN edges of the scale model and the CAL graphs; evaluated on TEST graphs of the class
    M = json.load(open(os.path.join(DATA, "preds_meta.json")))
    FROZ = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "S1", "results", "s1_qm9_final.json")))
    eclass = ns["eclass"]
    lv = PRIMARY_LEVEL; LJ = LEVELS.index(lv)
    b = d["b_" + lv].values.astype(float)
    OUTF = {}
    for c in sorted(set(eclass)):
        tem = C["m_te"] & (E.eclass.values == c)
        ntg = len(set(E.graph.values[tem]))
        if ntg < 20:
            continue
        bcc = ns["correct"](b, ns["BOND"], (por == "TRAIN") & (eclass != c))[0]
        trm = C["m_tr"] & (E.eclass.values != c); cam = C["m_ca"] & (E.eclass.values != c)
        subc = sub[eclass[sub] != c]
        res = {}
        for nm in ("B0", "Q1", "B5MF", "B5WL", "B4"):
            if nm == "B0":
                g = np.zeros(N)
            else:
                kind, X = REPS[nm]
                Yc = np.stack([bcc[subc]], 1)
                gg, _, _, _ = run_kernel(kind, X, subc, Y=np.repeat(Yc, len(LEVELS), 1), hp=[tuple(x) for x in M[nm]["hp"]])
                g = gg[:, LJ]
            o, rec = ns["evaluate"](E, bcc - g, trm, cam, tem, (por == "CAL") & (eclass != c), full=False)
            res[nm] = dict(n_test_graphs=o["n_test_graphs"], n_cert=o["GM"]["n_cert"], n_wrong=o["GM"]["n_wrong"],
                           graph_coverage=o["GM"]["graph_coverage"]["est"], graph_coverage_cp=o["GM"]["graph_coverage"]["cp"],
                           mae_pair_residual=float(np.mean(rec["s"][tem])))
        fr = FROZ["levels"][lv]["loeo"][c]
        res["B0_matches_frozen_loeo"] = bool(abs(res["B0"]["graph_coverage"] - fr["graph_coverage"]["est"]) < 1e-9)
        OUTF[c] = res
        print(c, {k: (v["n_cert"], v["n_wrong"], round(v["graph_coverage"], 3)) for k, v in res.items() if isinstance(v, dict)}, flush=True)
    json.dump(OUTF, open(os.path.join(RES, "qml_family_holdout.json"), "w"), indent=1, default=float)

if STAGE == "gridcheck":
    # EXPLORATORY (post hoc, logged as deviation D2): every RBF model selected the smallest bandwidth multiplier of the
    # pre-registered grid (0.25). Re-tune Q1, B5-MF and B5-WL on an extended grid, identical for all three.
    krr.GAMMA_MULT = [0.03125, 0.0625, 0.125, 0.25, 0.5]
    for name in ("Q1", "B5MF", "B5WL"):
        kind, X = REPS[name]
        g, hp, table, sec = run_kernel(kind, X, sub)
        save(f"{name}_gridx", g, dict(kind=kind, hp=hp, cv=table, seconds=sec, exploratory=True))
