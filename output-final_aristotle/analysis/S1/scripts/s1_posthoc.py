"""Stage-1 POST-HOC descriptive analyses (not pre-registered, not decision-bearing; labelled as such in S1_REPORT.md).
Reads results/s1_qm9_final_edges.csv.gz (TEST P1 graphs, bond correction, graph-max bound) and ../E0/data/qm9_molecules.csv.
usage from analysis/S1: python3 scripts/s1_posthoc.py"""
import json
import numpy as np, pandas as pd
from scipy.stats import beta

LV = ["GFN2-xTB", "PBE/SZ", "PBE/DZP", "B3LYP/TZP"]
E = pd.read_csv("results/s1_qm9_final_edges.csv.gz")
d = pd.read_csv("../E0/data/qm9_molecules.csv", usecols=["chemformula", "heavy"])
fsize = d.chemformula.value_counts()
E["fsize"] = E.formula.map(fsize).values
E["M"] = E.graph.map(E.graph.value_counts()).values


def cp(x, n):
    return (0.0 if x == 0 else float(beta.ppf(.025, x, n - x + 1)), 1.0 if x == n else float(beta.ppf(.975, x + 1, n - x)))


out = {}
for lv in LV:
    viol = E["s_" + lv] > E["dgraph_" + lv]
    g = pd.DataFrame(dict(viol=viol, graph=E.graph, fsize=E.fsize, M=E.M, eclass=E.eclass)).groupby("graph").agg(
        viol=("viol", "any"), fsize=("fsize", "first"), M=("M", "first"), eclass=("eclass", "first"))
    res = {}
    for name, m in (("M_eq_10", g.M == 10), ("M_lt_10", g.M < 10), ("formula_size_lt_50", g.fsize < 50),
                    ("formula_size_50_500", (g.fsize >= 50) & (g.fsize < 500)), ("formula_size_ge_500", g.fsize >= 500)):
        n = int(m.sum()); x = int((~g.viol[m]).sum())
        res[name] = dict(n_graphs=n, graph_coverage=x / n if n else None, cp=cp(x, n) if n else None)
    res["by_eclass"] = {c: dict(n=int((g.eclass == c).sum()), graph_coverage=float((~g.viol[g.eclass == c]).mean())) for c in sorted(set(g.eclass))}
    # certification-level summaries for graph-only certificates
    dh, dg, dr = E["dhat_" + lv].abs(), E["dgraph_" + lv], E["dref_" + lv]
    cert = dh > dg
    res["certified_margin_over_d_median"] = float(np.median((dh - dg)[cert])) if cert.any() else None
    res["certified_ref_gap_median"] = float(np.median(dr.abs()[cert])) if cert.any() else None
    out[lv] = res
# reference-definition sensitivity: ZPE scaling convention (0.9854-scaled vs unscaled ZPE added to G4(MP2) AE(0 K)).
# b - bU = refU - ref is a per-molecule reference-convention offset; its difference across an edge is the differential
# change of the target s caused only by the reference convention.
m = pd.read_csv("../E0/data/qm9_molecules.csv", usecols=["b_PBE/SZ", "bU_PBE/SZ"])
off = (m["b_PBE/SZ"] - m["bU_PBE/SZ"]).values
dz = np.abs(off[E.i.values] - off[E.k.values])
out["reference_zpe_convention"] = dict(per_molecule_offset_median=float(np.median(np.abs(off))), per_molecule_offset_q95=float(np.quantile(np.abs(off), .95)),
                                       edge_differential_median=float(np.median(dz)), edge_differential_q95=float(np.quantile(dz, .95)),
                                       edge_differential_max=float(dz.max()))
json.dump(out, open("results/s1_posthoc.json", "w"), indent=1)
print(json.dumps(out, indent=1))
