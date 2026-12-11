"""External evaluation (X1: PDS 10-14 heavy atoms, G4(MP2); X2: C8H8, W1-F12) of every Delta-model under the frozen
Stage-2 construction (QM9 calibration unchanged; external sets never used for tuning). GFN2-xTB only (the only level
available externally). X3 (PAF64, 16-35 heavy atoms) is not evaluated for Q1: exact simulation needs up to 35 qubits.
usage (from analysis/QML): python3 scripts/qml_external.py -> results/qml_external.json"""
import os, sys, json, time
import numpy as np, pandas as pd
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qml_common import setup, DATA, RES, QSEED, LEVELS, wl_keep  # noqa: E402
import qgd, krr  # noqa: E402
from rdkit import Chem, DataStructs  # noqa: E402

C = setup()
ns, EDGES = C["ns"], C["E"]
S2 = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "S2"))
S2J = json.load(open(os.path.join(S2, "results", "s2_final.json")))
LV, EH, SEED = "GFN2-xTB", 627.5095, ns["SEED"]
F = np.load(os.path.join(DATA, "features_ideal.npz"))
U = F["U"]
META = json.load(open(os.path.join(DATA, "preds_meta.json")))
d0 = ns["d"]; N0 = len(d0)
pos = np.full(N0, -1); pos[U] = np.arange(len(U))
sub = C["sub"]
LJ = LEVELS.index(LV)
bc0 = ns["correct"](d0["b_" + LV].values.astype(float), ns["BOND"], ns["por"] == "TRAIN")[0]

# ---------- verbatim construction of the frozen Stage-2 external rows (analysis/S2/scripts/s2_main.py section 4) ----------
X1 = pd.read_csv(os.path.join(S2, "data", "x1_molecules.csv"))
X2 = pd.read_csv(os.path.join(S2, "data", "x2_molecules.csv"))


def ext_rows(X, tag, ref_ae, b_lv):
    R = X.copy()
    R["index"] = -1 - np.arange(len(R))
    R["portion"] = tag
    R["ref_AE"] = ref_ae
    R["b_" + LV] = b_lv
    R["group_key"] = tag + ":" + R.xid
    R["split"] = tag
    R["scaffold"] = R.scaffold.fillna("")
    return R


x1_ref = -X1.E_G4MP2_elec_Eh.values * EH
x1_app = -X1.E_xtb_Eh.values * EH
x2_ref = -X2.dE_W1F12_kcal.values
x2_app = -X2.E_xtb_Eh.values * EH
ext = pd.concat([ext_rows(X1, "X1", x1_ref, x1_app - x1_ref), ext_rows(X2, "X2", x2_ref, x2_app - x2_ref)], ignore_index=True)
d = pd.concat([d0, ext.reindex(columns=list(d0.columns))], ignore_index=True)
ns["d"] = d
ns["form"] = d.chemformula.values
ns["por"] = np.r_[ns["por"], ext.portion.values].astype(object)
ns["can"] = d.can.values
ns["ref"] = d.ref_AE.values.astype(float)
ns["eclass"] = d.family.str.split("|").str[0].values
ns["arom"] = d.arom.values > 0
ns["FP"] = list(ns["FP"]) + [ns["gen"].GetFingerprint(Chem.MolFromSmiles(sm)) for sm in ext.smiles.values]
por, form = ns["por"], ns["form"]
isX1, isX2 = por == "X1", por == "X2"


def build_ext(popname, groups, types=("P1",), miniso=5, min_edges=2):
    can, FP, CAP = ns["can"], ns["FP"], ns["CAP"]
    out = []
    for f in sorted(groups):
        S = groups[f]
        if len(S) < miniso:
            continue
        rng = np.random.default_rng(ns["hseed"](f"{SEED}|S1G|{f}|{popname}"))
        anchors = rng.choice(S, min(CAP, len(S)), replace=False)
        for a in anchors:
            iso = S[can[S] != can[a]]
            if len(iso) == 0:
                continue
            if "P1" in types:
                sims = np.array(DataStructs.BulkTanimotoSimilarity(FP[a], [FP[j] for j in iso]))
                out.append((a, iso[np.lexsort((iso, -sims))[0]], "P1", f))
            if "P2" in types:
                out.append((a, iso[rng.integers(len(iso))], "P2", f))
    E = pd.DataFrame(out, columns=["i", "k", "type", "formula"])
    E["lo"] = E[["i", "k"]].min(axis=1); E["hi"] = E[["i", "k"]].max(axis=1)
    E = E.drop_duplicates(["lo", "hi", "type", "formula"]).drop(columns=["lo", "hi"])
    E["graph"] = popname + "|" + E.type + "|" + E.formula
    sz = E.groupby("graph").size()
    E = E[E.graph.map(sz).values >= min_edges].reset_index(drop=True)
    E["pop"] = popname
    return E


EX = {}
EX["X1A"] = build_ext("X1", ns["groups_of"](isX1), ("P1",), miniso=2, min_edges=1).assign(pop="X1A")
x2idx = np.where(isX2)[0]
allp = [(a, b, "ALL", "C8H8") for ii, a in enumerate(x2idx) for b in x2idx[ii + 1:] if ns["can"][a] != ns["can"][b]]
EX["X2ALL"] = pd.DataFrame(allp, columns=["i", "k", "type", "formula"]).assign(graph="X2|ALL|C8H8", pop="X2ALL")
for k in EX:
    EX[k]["graph"] = k + "|" + EX[k].type + "|" + EX[k].formula
FEX = {k: ns["features"](v) for k, v in EX.items()}
bc_ext, coef = ns["correct"](d["b_" + LV].values.astype(float), ns["BOND"], por == "TRAIN")
assert np.allclose(bc_ext[:N0], bc0, equal_nan=True)

# ---------- representations of the external molecules ----------
xm = np.where(isX1 | isX2)[0]
CANX = d.can.values
t0 = time.time()
QX = np.array([qgd.qgd_features(CANX[i]) for i in xm]); T_Q = time.time() - t0
MFX = np.array([qgd.mf_features(CANX[i]) for i in xm])
nqX = np.array([len(qgd.mol_graph(CANX[i])[0]) for i in xm])
MBX = np.array([np.array(list(ns["FP"][i]), np.uint8) for i in xm])
sys.argv = ["compute_features.py"]
import compute_features as cf  # noqa: E402  (reuses the identical WL / B3 feature code; CAN re-bound below)
cf.CAN = CANX
WLsub = [cf.wl_labels(i) for i in sub]
vocab = {}
for labs in WLsub:
    for l in labs:
        vocab.setdefault(l, len(vocab))
assert len(vocab) == F["WL"].shape[1]


def wl_vec(labs):
    v = np.zeros(len(vocab), np.float32)
    for l in labs:
        if l in vocab:
            v[vocab[l]] += 1
    return v


WLX = np.array([wl_vec(cf.wl_labels(i)) for i in xm])
B3X = np.array([cf.f_b3(i) for i in xm])


def kernel_pred(name, kind, Xq, Xx):
    """refit the stored hyper-parameters on the matched subsample; predict external molecules"""
    h, lam = META[name]["hp"][LJ]
    Xall = np.r_[Xq, Xx]
    rows_sub = pos[sub]
    rep = krr.Rep(kind, Xall, rows_sub)
    y = bc0[sub][:, None]
    return krr.fit_predict(rep, rows_sub, y, h, lam, len(Xq) + np.arange(len(Xx)))[:, 0]


G = {"B0": np.zeros(len(xm))}
G["Q1"] = kernel_pred("Q1", "rbf", F["QGD"], QX)
G["B5MF"] = kernel_pred("B5MF", "rbf", F["MF"], MFX)
keep = wl_keep(F["WL"], pos[sub])
G["B5WL"] = kernel_pred("B5WL", "rbf", F["WL"][:, keep], WLX[:, keep])
G["B4"] = kernel_pred("B4", "tanimoto", F["MB"], MBX)
from sklearn.ensemble import HistGradientBoostingRegressor  # noqa: E402
b3idx, B3 = F["b3idx"], F["B3"].astype(np.float64)
p3 = np.full(N0, -1); p3[b3idx] = np.arange(len(b3idx))
trm = C["train_idx"]
hgb = HistGradientBoostingRegressor(max_iter=600, learning_rate=0.1, max_leaf_nodes=63, early_stopping=True,
                                    validation_fraction=0.1, random_state=QSEED).fit(B3[p3[trm]], bc0[trm])
G["B3"] = hgb.predict(B3X.astype(np.float64))


def gq(name):
    """QM9 part: stored predictions (same as the internal evaluation); external part: predictions above"""
    g = np.zeros(len(d))
    if name != "B0":
        gi = np.full(N0, np.nan); gi[U] = np.load(os.path.join(DATA, f"preds_{name}.npz"))["g"][:, LJ]
        g[:N0] = gi
        g[xm] = G[name]
    return g


OUT = dict(n_x1=int(isX1.sum()), n_x2=int(isX2.sum()), qubits_x=dict(min=int(nqX.min()), max=int(nqX.max())),
           qgd_sim_seconds_external=T_Q, sets={})
for key in ("X1A", "X2ALL"):
    q = EDGES[(EDGES["pop"].isin(["mainTRAIN", "mainCAL"])) & (EDGES.type == "P1")]
    E = pd.concat([q, FEX[key]], ignore_index=True)
    tr = E["pop"].values == "mainTRAIN"; ca = E["pop"].values == "mainCAL"; te = E["pop"].values == key
    OUT["sets"][key] = {}
    for nm in ("B0", "Q1", "B3", "B4", "B5MF", "B5WL"):
        o, rec = ns["evaluate"](E, bc_ext - gq(nm), tr, ca, te, por == "CAL", full=False)
        dd = rec["sig"][te] * rec["qGM"]; dh = rec["dhat"][te]; dr = rec["dref"][te]
        cert = np.abs(dh) > dd
        OUT["sets"][key][nm] = dict(n_test_graphs=o["n_test_graphs"], n_test_edges=o["n_test_edges"],
                                    GM=dict(n_cert=o["GM"]["n_cert"], n_wrong=o["GM"]["n_wrong"],
                                            graph_coverage=o["GM"]["graph_coverage"]["est"], graph_coverage_cp=o["GM"]["graph_coverage"]["cp"],
                                            edge_coverage=o["GM"]["edge_coverage"]["est"], median_bound=float(np.median(dd))),
                                    BF=dict(n_cert=o["BF"]["n_cert"], n_wrong=o["BF"]["n_wrong"]),
                                    M0=dict(n_cert=o["M0"]["n_cert"], n_wrong=o["M0"]["n_wrong"]),
                                    mae_pair_residual=float(np.mean(rec["s"][te])),
                                    mae_mol=float(np.mean(np.abs((bc_ext - gq(nm))[np.where(isX1 if key == "X1A" else isX2)[0]]))))
# gate: B0 reproduces the frozen Stage-2 external numbers
for key in ("X1A", "X2ALL"):
    f = S2J["external_methods"][key]["GM"]; b = OUT["sets"][key]["B0"]["GM"]
    assert (b["n_cert"], b["n_wrong"]) == (f["n_cert"], f["n_wrong"]) and abs(b["graph_coverage"] - f["graph_coverage"]["est"]) < 1e-9, key
OUT["b0_reproduces_frozen_S2"] = True
json.dump(OUT, open(os.path.join(RES, "qml_external.json"), "w"), indent=1, default=float)
for key in OUT["sets"]:
    print(key, {nm: (v["GM"]["n_cert"], v["GM"]["n_wrong"], round(v["GM"]["graph_coverage"], 3), round(v["mae_pair_residual"], 2))
                for nm, v in OUT["sets"][key].items()})
