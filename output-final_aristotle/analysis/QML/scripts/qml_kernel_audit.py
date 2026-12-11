"""Quantum-specific kernel audit (exploratory diagnostics, TRAIN subsample only):
* geometric difference g(K_C || K_Q) = sqrt(|| sqrt(K_Q) (K_C + eps I)^-1 sqrt(K_Q) ||_inf), kernels trace-normalised to N
  (projected-kernel advantage test of "Power of data in QML", arXiv 2011.01938): small g means a classical kernel can
  learn anything the quantum kernel learns with comparable data;
* centred kernel-target alignment with the GFN2-xTB target;
* correlation of Q1 and B5-MF out-of-sample predictions on TEST-edge molecules.
usage (from analysis/QML): python3 scripts/qml_kernel_audit.py -> results/qml_kernel_audit.json"""
import os, sys, json
import numpy as np
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qml_common import setup, DATA, RES, QSEED, LEVELS, wl_keep  # noqa: E402
import krr  # noqa: E402

C = setup(); ns = C["ns"]; d = ns["d"]; por = ns["por"]; N = len(d)
F = np.load(os.path.join(DATA, "features_ideal.npz")); U = F["U"]
pos = np.full(N, -1); pos[U] = np.arange(len(U))
META = json.load(open(os.path.join(DATA, "preds_meta.json")))
LJ = LEVELS.index("GFN2-xTB")
bc = ns["correct"](d["b_GFN2-xTB"].values.astype(float), ns["BOND"], por == "TRAIN")[0]
sub = C["sub"]
rows = pos[np.sort(np.random.default_rng(QSEED + 5).choice(sub, 2000, replace=False))]
y = bc[U[rows]]; y = y - y.mean()
WLF = F["WL"][:, wl_keep(F["WL"], pos[sub])]
REPS = dict(Q1=("rbf", F["QGD"]), B5MF=("rbf", F["MF"]), B5WL=("rbf", WLF), B4=("tanimoto", F["MB"]))
K = {}
for nm, (kind, X) in REPS.items():
    rep = krr.Rep(kind, X, pos[sub])
    Kn = rep.gram(rows, rows, META[nm]["hp"][LJ][0])
    K[nm] = Kn * len(rows) / np.trace(Kn)


def psd_sqrt(A):
    w, V = np.linalg.eigh((A + A.T) / 2); w = np.clip(w, 0, None)
    return (V * np.sqrt(w)) @ V.T


def geo(KC, KQ, eps):
    sQ = psd_sqrt(KQ)
    M = sQ @ np.linalg.solve(KC + eps * np.eye(len(KC)), sQ)
    return float(np.sqrt(np.linalg.eigvalsh((M + M.T) / 2).max()))


def kta(Kx):
    H = np.eye(len(Kx)) - 1.0 / len(Kx)
    Kc = H @ Kx @ H
    return float(y @ Kc @ y / (np.linalg.norm(Kc) * (y @ y)))


OUT = dict(n=int(len(rows)), alignment={nm: kta(Kx) for nm, Kx in K.items()}, geometric_difference={})
for eps in (1e-3, 1e-1):
    OUT["geometric_difference"][str(eps)] = {f"g({c}||Q1)": geo(K[c], K["Q1"], eps) for c in ("B5MF", "B5WL", "B4")}
    OUT["geometric_difference"][str(eps)]["g(Q1||B5WL)"] = geo(K["Q1"], K["B5WL"], eps)
te_mol = C["te_edge_mol"]
gq = np.load(os.path.join(DATA, "preds_Q1.npz"))["g"][pos[te_mol], LJ]
gm = np.load(os.path.join(DATA, "preds_B5MF.npz"))["g"][pos[te_mol], LJ]
gw = np.load(os.path.join(DATA, "preds_B5WL.npz"))["g"][pos[te_mol], LJ]
OUT["pred_corr_test_mols"] = dict(Q1_vs_B5MF=float(np.corrcoef(gq, gm)[0, 1]), Q1_vs_B5WL=float(np.corrcoef(gq, gw)[0, 1]))
json.dump(OUT, open(os.path.join(RES, "qml_kernel_audit.json"), "w"), indent=1)
print(json.dumps(OUT, indent=1))
