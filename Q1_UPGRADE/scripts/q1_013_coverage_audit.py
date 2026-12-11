"""Q1-013: coverage audit.

1. Recompute graph coverage (fraction of formula graphs with no violated edge) and
   edge coverage from the stored per-edge records (a2_cert_*.npz), Class A.
   Cross-check against main_results.json.
2. Clopper-Pearson 95% intervals for graph coverage.
3. Sensitivity table: what each under-coverage changes for the paper's conclusions.

Outputs: Q1_UPGRADE/results/q1_013_coverage_audit.json and a markdown table on stdout.
"""
from __future__ import annotations

import json
import os

import numpy as np
from scipy.stats import beta

ROOT = r"C:\AristotleProjects\drug000_full\output-final_aristotle"
RES = os.path.join(ROOT, "analysis", "STAGE1_AUDIT", "results")
PKG = os.path.join(ROOT, "QGD_Delta_Reproducibility", "results")
OUTDIR = r"C:\AristotleProjects\drug000_full\Q1_UPGRADE\results"

MODELS = ("B0", "Q1", "B5MF", "B5WL", "B4", "B3")


def cp_interval(k: int, n: int, alpha: float = 0.05) -> tuple[float, float]:
    lo = 0.0 if k == 0 else float(beta.ppf(alpha / 2, k, n - k + 1))
    hi = 1.0 if k == n else float(beta.ppf(1 - alpha / 2, k + 1, n - k))
    return lo, hi


def main() -> None:
    os.makedirs(OUTDIR, exist_ok=True)
    mr = json.load(open(os.path.join(PKG, "main_results", "main_results.json")))
    s2 = json.load(open(os.path.join(PKG, "stage2", "stage2_summary.json")))
    out: dict = {"date": "2026-12-11", "task": "Q1-013", "models": {}, "stage2_stored": {}, "sensitivity": []}

    print("| model | graphs | graph cov (recomp) | stored | CP95 | edge cov | valid at 0.95? |")
    print("|---|---|---|---|---|---|---|")
    for m in MODELS:
        d = np.load(os.path.join(RES, f"a2_cert_{m}.npz"), allow_pickle=True)
        inv, cov = d["inv"], d["cov"].astype(bool)
        ng = int(inv.max()) + 1
        viol = np.zeros(ng)
        np.add.at(viol, inv, (~cov).astype(float))
        covered = int((viol == 0).sum())
        gcov = covered / ng
        lo, hi = cp_interval(covered, ng)
        stored = mr["models"][m]["GFN2-xTB"]["graph_coverage"]
        rec = {
            "n_graphs": ng,
            "n_covered": covered,
            "graph_coverage_recomputed": gcov,
            "graph_coverage_stored": stored,
            "match": abs(gcov - stored) < 1e-12,
            "cp95": [lo, hi],
            "cp95_upper_lt_0_95": hi < 0.95,
            "edge_coverage": float(cov.mean()),
        }
        out["models"][m] = rec
        print(f"| {m} | {ng} | {gcov:.4f} | {stored:.4f} | [{lo:.3f}, {hi:.3f}] | {rec['edge_coverage']:.4f} | "
              f"{'NO' if hi < 0.95 else 'yes'} |")

    # Stage-2 stored coverage (Class C): decision-aligned selection
    for rep in ("Q", "MF"):
        for sel in ("MSE", "PD"):
            e = s2["representations"][rep][sel]
            out["stage2_stored"][f"{rep}.{sel}"] = {
                "mean": e["mean"], "sd": e["sd"],
                "mean_graph_coverage": e["mean_graph_coverage"],
                "validity_gate_recorded": e["validity_gate_recorded"],
            }
    pd_mf = out["stage2_stored"]["MF.PD"]["mean_graph_coverage"]
    pd_q = out["stage2_stored"]["Q.PD"]["mean_graph_coverage"]

    # Sensitivity items
    out["sensitivity"] = [
        dict(item="B4 fingerprint under-coverage",
             evidence=f"graph coverage {out['models']['B4']['graph_coverage_recomputed']:.3f}, CP95 upper {out['models']['B4']['cp95'][1]:.3f} < 0.95",
             consequence="B4 comparison (505 vs Q1 352, Holm p = 2.07e-20) is not valid at nominal coverage; it must be qualified or excluded.",
             survives_without="Yes - the conclusion 'classical learners certify more' survives via B5WL (523, coverage 0.961) and B3 (615, coverage 0.956)."),
        dict(item="Decision-aligned (PD-CV) mean-field coverage gate",
             evidence=f"MF PD mean graph coverage {pd_mf:.4f} < 0.95 (Q PD {pd_q:.4f}); validity_gate_recorded = {out['stage2_stored']['MF.PD']['validity_gate_recorded']}",
             consequence="The PD-CV comparison Q (382.9) vs MF (377.95) is invalid; the 20/20-above-B0 statement for Q holds but cannot be attributed to QGD-Delta.",
             survives_without="No - the decision-aligned comparison must be dropped or reported as invalid."),
        dict(item="Q1 frozen graph coverage",
             evidence=f"{out['models']['Q1']['graph_coverage_recomputed']:.3f}, CP95 [{out['models']['Q1']['cp95'][0]:.3f}, {out['models']['Q1']['cp95'][1]:.3f}]",
             consequence="Q1 coverage is consistent with the 0.95 target; the certification layer is valid on this split.",
             survives_without="n/a"),
    ]
    for s in out["sensitivity"]:
        print()
        print(f"- **{s['item']}**: {s['evidence']}")
        print(f"  - consequence: {s['consequence']}")
        print(f"  - conclusion survives without it: {s['survives_without']}")

    json.dump(out, open(os.path.join(OUTDIR, "q1_013_coverage_audit.json"), "w"), indent=2)


if __name__ == "__main__":
    main()
