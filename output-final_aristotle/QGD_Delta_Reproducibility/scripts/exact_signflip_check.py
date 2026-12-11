"""Exact graph-level sign-flip test, QGD-Δ (Q1) minus each comparator, with Holm adjustment over the five
pre-specified comparators (B0, B3, B4, B5-MF, B5-WL).  Input: the committed per-edge certificate vectors of the
independent Stage-1 decision layer (analysis/STAGE1_AUDIT/results/a2_cert_*.npz).  numpy only, < 1 s.

This is the package copy of analysis/QGD_FINAL_PAPER_BLUEPRINT/scripts/exact_signflip_check.py (same algorithm, via
src/statistics.py) and additionally reports the historical 10⁴-permutation resolution floor.

Historical note: the conference-abstract draft reported Holm-adjusted p = 0.0005.  With 10⁴ Monte-Carlo sign flips the smallest
attainable raw p is 1/10,001 and Q1-vs-B0 was the 4th-smallest of 5 p-values, but every one of the four smallest
raw p-values sat at the floor, so Holm's running maximum reported 5 × 1/10,001 = 0.0005 for all four.  The exact
enumeration gives raw p = 2.2 × 10⁻⁶ and Holm-adjusted p = 4.39 × 10⁻⁶ for Q1 vs B0.

usage (from QGD_Delta_Reproducibility/):  python scripts/exact_signflip_check.py
output: results/statistics/exact_signflip.json
"""
import os

import _bootstrap  # noqa: F401
import numpy as np

from utilities import check, dump_json, repo_path
import statistics as ST

RES = repo_path("stage1_results")
R = {m: dict(np.load(os.path.join(RES, f"a2_cert_{m}.npz"), allow_pickle=True)) for m in ("B0", "Q1", "B5MF", "B5WL", "B4", "B3")}
inv = R["Q1"]["inv"]; ng = int(inv.max() + 1)
out = dict(source="analysis/STAGE1_AUDIT/results/a2_cert_*.npz", n_graphs=ng, n_edges=int(len(inv)), tests={})
for comp in ("B0", "B3", "B4", "B5MF", "B5WL"):
    assert np.array_equal(R[comp]["i"], R["Q1"]["i"]) and np.array_equal(R[comp]["k"], R["Q1"]["k"])
    da = ST.graph_diff(inv, ng, R["Q1"]["cert"], R[comp]["cert"])
    out["tests"][comp] = ST.exact_signflip(da)
adj = ST.holm({k: v["p_exact"] for k, v in out["tests"].items()})
for k in adj:
    out["tests"][k]["p_exact_holm"] = adj[k]
out["historical_mc"] = dict(n_permutations=10000, raw_floor=1 / 10001, holm_floor_first_of_5=5 / 10001,
                            reported_in_abstract=0.0005)
C = [check("n graphs", ng, 181), check("n edges", len(inv), 1534),
     check("Q1-B0 diff", out["tests"]["B0"]["diff"], 65),
     check("Q1-B0 exact raw p ≈ 2.20e-6", out["tests"]["B0"]["p_exact"], 2.1954587318174498e-06, 1e-15),
     check("Q1-B0 exact Holm p ≈ 4.39e-6", out["tests"]["B0"]["p_exact_holm"], 4.3909174636348996e-06, 1e-15),
     check("Q1-MF diff", out["tests"]["B5MF"]["diff"], -6)]
out["checks"] = C
out["all_checks_pass"] = all(c["match"] for c in C)
dump_json(out, "statistics", "exact_signflip.json")
for k, v in out["tests"].items():
    print(f"Q1 - {k:5s}: diff {v['diff']:+5d}  graphs≠0 {v['graphs_nonzero']:3d}  exact p {v['p_exact']:.3g}  Holm {v['p_exact_holm']:.3g}")
print("checks:", sum(c["match"] for c in C), "/", len(C))
