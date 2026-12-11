"""Descriptive sweep over all MultiXC-QM9 levels (not decision-bearing). Morgan groups, no bootstrap."""
import numpy as np, pandas as pd
from e0_stats import q
d = pd.read_csv("data/qm9_molecules.csv")
allb = np.load("data/qm9_bias_all_levels.npy")[np.load("data/qm9_ok_mask.npy")]
names = open("data/qm9_levels.txt").read().split("\n")
P = pd.read_csv("data/qm9_pairs.csv")
P = P[P.metric == "Morgan"]
cal = (d.split == "cal").values
XB = d[["nC", "nH", "nN", "nO", "nF", "b1", "b2", "b3", "ba", "rings"]].values.astype(float)
sel = {g: (P[(P.split == "test") & (P.group == g)].i.values, P[(P.split == "test") & (P.group == g)].k.values) for g in ["A", "D", "A_iso", "D_iso"]}
cA = P[(P.split == "cal") & (P.group == "A")]; cI = P[(P.split == "cal") & (P.group == "A_iso")]
rows = []
for j, nm in enumerate(names):
    b0 = allb[:, j].astype(float)
    coef, *_ = np.linalg.lstsq(XB[cal], b0[cal], rcond=None)
    for lab, b in (("raw", b0), ("bond-additive-corrected", b0 - XB @ coef)):
        B = q(np.abs(b[cal]), .99)
        med = {g: np.median(np.abs(b[i] - b[k])) for g, (i, k) in sel.items()}
        dA = q(np.abs(b[cA.i.values] - b[cA.k.values]), .95); dI = q(np.abs(b[cI.i.values] - b[cI.k.values]), .95)
        iA, kA = sel["A"]; iI, kI = sel["A_iso"]
        basis = nm.split("_")[-1] if "_" in nm else ("xTB" if nm == "GFNXTB" else "G16")
        rows.append(dict(level=nm, basis=basis, variant=lab, B_q99=B, R_A=med["A"] / med["D"], R_iso=med["A_iso"] / med["D_iso"],
                         tau_g=dA / (2 * B), tau_g_iso=dI / (2 * B), coverage=np.mean(np.abs(b[iA] - b[kA]) <= dA),
                         coverage_iso=np.mean(np.abs(b[iI] - b[kI]) <= dI), med_A_iso=med["A_iso"], med_D_iso=med["D_iso"]))
S = pd.DataFrame(rows)
S.to_csv("results/qm9_sweep.csv", index=False, float_format="%.4f")
print(S.groupby("variant")[["R_A", "R_iso", "tau_g", "tau_g_iso", "coverage", "coverage_iso"]].describe().T.to_string())
