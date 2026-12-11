"""STAGE-1 audit A5: failure-first diagnostics NOT present in the QML stage (GFN2-xTB level only; every model re-tuned on
the unchanged pre-registered 5x4 grid with the unchanged formula-grouped folds; certification by the independent layer).
  V   : validation - re-tuning Q1 and B5-MF with the audit runner must reproduce the stored predictions.
  COMP: RBF-KRR on 11 classical composition / bond-count descriptors (nC,nH,nN,nO,nF,b1,b2,b3,ba,rings,heavy).
  U0  : QGD features with the interaction switched off (U = 0; the quantum dynamics is then a product of single-qubit
        rotations, and the unit test shows the exact and mean-field features coincide).
  ABL : feature-block ablations of Q1 and B5-MF (only P(N=k) block / only element block / only bond-order block).
  SEED: two additional random 8,000-molecule TRAIN subsamples for Q1 and B5-MF.
Nothing here changes the frozen study; results are diagnostic.
usage (repo root): python3 analysis/STAGE1_AUDIT/scripts/a5_failure_first.py"""
import os, sys, json, time
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audit_common as A
import qgd
from krr_runner import run_single

C, ns, d, por, E, F = A.load()
U = F["U"]; N = len(d)
pos = np.full(N, -1); pos[U] = np.arange(len(U))
CAN = d.can.values
bc = A.bond_correct(d, por, "GFN2-xTB")
m_tr, m_ca, m_te = C["m_tr"], C["m_ca"], C["m_te"]
OUTP = os.path.join(A.RES, "a5_failure_first.json")
OUT = json.load(open(OUTP)) if os.path.exists(OUTP) else {}
CERT = {}
B0, recB0 = A.independent_certify(E, d, bc, m_tr, m_ca, m_te)
CERT["B0"] = recB0["cert"]
inv = recB0["inv"]; ng = int(inv.max() + 1)


def signflip(ca, cb, nperm=100_000, seed=99):
    da = A.graph_diff(inv, ng, ca, cb); obs = da.sum()
    rng = np.random.default_rng(seed)
    s = (rng.choice([-1.0, 1.0], size=(nperm, ng)) * da).sum(1)
    bs = da[rng.integers(0, ng, size=(20000, ng))].sum(1)
    return dict(diff=float(obs), p=float((np.sum(np.abs(s) >= abs(obs) - 1e-9) + 1) / (nperm + 1)),
                ci95=[float(np.quantile(bs, .025)), float(np.quantile(bs, .975))])


def fit_eval(name, kind, X, sub=None, compare=()):
    t = time.time()
    sub = C["sub"] if sub is None else sub
    g, hp = run_single(kind, X, pos, sub, bc, C["fold"], C["tr_edge_mol"], U, N)
    r, rec = A.independent_certify(E, d, bc - g, m_tr, m_ca, m_te)
    CERT[name] = rec["cert"]
    te_s = rec["s"]
    OUT[name] = dict(hp=hp, n_cert=r["n_cert"], n_wrong=r["n_wrong"], graph_coverage=r["graph_coverage"], q=r["q"],
                     mae_pair_residual=float(np.mean(te_s)), seconds=time.time() - t,
                     vs_B0=signflip(rec["cert"], CERT["B0"]))
    for c in compare:
        OUT[name]["vs_" + c] = signflip(rec["cert"], CERT[c])
    json.dump(OUT, open(OUTP, "w"), indent=1)
    print(name, {k: v for k, v in OUT[name].items()}, flush=True)
    return g


def f_q(i):
    return qgd.qgd_features(CAN[i]).astype(np.float32)


def f_m(i):
    return qgd.mf_features(CAN[i]).astype(np.float32)


def f_u0(i):
    return qgd.qgd_features(CAN[i], U=0.0).astype(np.float32)


if __name__ == "__main__":
    OUT["B0"] = dict(n_cert=B0["n_cert"], n_wrong=B0["n_wrong"])
    # V: validation against stored predictions
    gq = fit_eval("Q1_retuned", "rbf", F["QGD"])
    gm = fit_eval("B5MF_retuned", "rbf", F["MF"], compare=("Q1_retuned",))
    OUT["validation"] = dict(Q1_max_abs_diff_vs_stored=float(np.nanmax(np.abs(gq[U] - A.load_pred(A.QML, "Q1", U, N)[U, 0]))),
                             B5MF_max_abs_diff_vs_stored=float(np.nanmax(np.abs(gm[U] - A.load_pred(A.QML, "B5MF", U, N)[U, 0]))))
    json.dump(OUT, open(OUTP, "w"), indent=1); print(OUT["validation"], flush=True)
    # COMP
    Xc = d[A.BOND + ["heavy"]].values.astype(np.float32)[U]
    fit_eval("COMP_descriptor_rbf", "rbf", Xc, compare=("Q1_retuned", "B5MF_retuned"))
    # ABL
    T = 8; per = qgd.NFEAT_PER_T
    blocks = dict(PN=np.arange(0, 10), EL=np.arange(10, 14), BO=np.arange(14, 18))
    for bname, bc_ in blocks.items():
        cols = np.concatenate([t * per + bc_ for t in range(T)])
        fit_eval(f"Q1_only{bname}", "rbf", F["QGD"][:, cols], compare=("Q1_retuned",))
        fit_eval(f"B5MF_only{bname}", "rbf", F["MF"][:, cols], compare=(f"Q1_only{bname}",))
    # U0
    t = time.time()
    with Pool(8) as p:
        XU0 = np.array(p.map(f_u0, U, chunksize=64))
    OUT["U0_feature_seconds"] = time.time() - t
    np.savez_compressed(os.path.join(A.RES, "..", "features_U0.npz"), X=XU0)
    fit_eval("Q1_U0_noninteracting", "rbf", XU0, compare=("Q1_retuned", "B5MF_retuned"))
    # SEED: new independent 8,000-molecule TRAIN subsamples; features computed for molecules outside the universe
    for j in (1, 2):
        s2 = np.sort(np.random.default_rng(20260929 + 100 + j).choice(C["train_idx"], 8000, replace=False))
        new = s2[pos[s2] < 0]
        t = time.time()
        with Pool(8) as p:
            XQn = np.array(p.map(f_q, new, chunksize=64)); XMn = np.array(p.map(f_m, new, chunksize=64))
        OUT[f"seed{j}"] = dict(n_new_molecules=int(len(new)), overlap_with_frozen_sub=int(len(set(s2) & set(C["sub"]))), feature_seconds=time.time() - t)
        pos_ext = pos.copy(); pos_ext[new] = len(U) + np.arange(len(new))
        for nm, X, Xn in (("Q1", F["QGD"], XQn), ("B5MF", F["MF"], XMn)):
            Xe = np.vstack([X, Xn])
            tt = time.time()
            g, hp = run_single("rbf", Xe, pos_ext, s2, bc, C["fold"], C["tr_edge_mol"], U, N)
            r, rec = A.independent_certify(E, d, bc - g, m_tr, m_ca, m_te)
            CERT[f"{nm}_seed{j}"] = rec["cert"]
            OUT[f"{nm}_seed{j}"] = dict(hp=hp, n_cert=r["n_cert"], n_wrong=r["n_wrong"], graph_coverage=r["graph_coverage"],
                                        mae_pair_residual=float(np.mean(rec["s"])), seconds=time.time() - tt, vs_B0=signflip(rec["cert"], CERT["B0"]))
            if nm == "B5MF":
                OUT[f"Q1_seed{j}"]["vs_B5MF_seed%d" % j] = signflip(CERT[f"Q1_seed{j}"], rec["cert"])
            json.dump(OUT, open(OUTP, "w"), indent=1)
            print(nm, j, OUT[f"{nm}_seed{j}"], flush=True)
    print("done")
