"""Q1-011: nested draw x split sensitivity for QGD-Delta - B0.

Three parts:
1. EXACT sign-flip p-value recomputed from the stored per-edge certificate files
   (analysis/STAGE1_AUDIT/results/a2_cert_*.npz) by exact integer convolution over graphs.
2. RECONCILIATION of the two stored CAL/TEST sensitivity analyses:
   - a3_statistics.json  -> calibration resampling (CAL graphs bootstrapped WITH replacement, TEST fixed)
   - a3b_resplit.json    -> CAL/TEST repartition (324 non-TRAIN graphs split 143/181, 200 reps)
3. JOINT SENSITIVITY (approximation): combine the training-draw variability (stored per-draw
   counts) with the calibration-resampling distribution (stored moments only, normal approximation).
   This is explicitly an approximation: an exact joint resampling needs the full Stage-2 pipeline.

Outputs: Q1_UPGRADE/results/q1_011_joint_sensitivity.json and a markdown table on stdout.
"""
from __future__ import annotations

import json
import os
from collections import defaultdict
from math import erf, sqrt

import numpy as np

ROOT = r"C:\AristotleProjects\drug000_full\output-final_aristotle"
RES = os.path.join(ROOT, "analysis", "STAGE1_AUDIT", "results")
PKG = os.path.join(ROOT, "QGD_Delta_Reproducibility", "results")
OUTDIR = r"C:\AristotleProjects\drug000_full\Q1_UPGRADE\results"
B0_FROZEN = 287


def load_npz(model: str) -> dict:
    return dict(np.load(os.path.join(RES, f"a2_cert_{model}.npz"), allow_pickle=True))


def graph_diffs(a: dict, b: dict) -> np.ndarray:
    assert np.array_equal(a["i"], b["i"]) and np.array_equal(a["k"], b["k"])
    inv = a["inv"]
    ng = int(inv.max()) + 1
    da = np.bincount(inv, weights=a["cert"].astype(np.int64), minlength=ng)
    db = np.bincount(inv, weights=b["cert"].astype(np.int64), minlength=ng)
    return (da - db).astype(np.int64)


def exact_signflip_p(d: np.ndarray) -> tuple[int, int, float]:
    """Exact two-sided sign-flip p by integer convolution. Returns (far_count, total, p)."""
    d = d[d != 0]
    dist: dict[int, int] = {0: 1}
    for x in d:
        new: dict[int, int] = defaultdict(int)
        for s, c in dist.items():
            new[s + x] += c
            new[s - x] += c
        dist = new
    obs = abs(int(d.sum()))
    total = 1 << len(d)
    far = sum(c for s, c in dist.items() if abs(s) >= obs)
    return far, total, far / total


def normal_frac_le_0(mean: float, sd: float) -> float:
    return 0.5 * (1.0 + erf(-mean / (sd * sqrt(2.0))))


def main() -> None:
    os.makedirs(OUTDIR, exist_ok=True)
    out: dict = {"date": "2026-12-11", "task": "Q1-011"}

    # ---------- 1. exact p-values ----------
    q1 = load_npz("Q1")
    exact = {}
    for comp in ("B0", "B5MF"):
        d = graph_diffs(q1, load_npz(comp))
        far, total, p = exact_signflip_p(d)
        exact[f"Q1-{comp}"] = {
            "diff": int(d.sum()),
            "graphs_nonzero": int((d != 0).sum()),
            "far_count": far,
            "total": str(total),
            "p_exact": p,
        }
    stored = json.load(open(os.path.join(PKG, "statistics", "exact_signflip.json")))
    exact["Q1-B0"]["stored_p_exact"] = stored["tests"]["B0"]["p_exact"]
    exact["Q1-B0"]["stored_p_holm_exact"] = stored["tests"]["B0"]["p_exact_holm"]
    exact["Q1-B5MF"]["stored_p_exact"] = stored["tests"]["B5MF"]["p_exact"]
    exact["Q1-B0"]["match_stored"] = exact["Q1-B0"]["p_exact"] == stored["tests"]["B0"]["p_exact"]
    exact["Q1-B5MF"]["match_stored"] = exact["Q1-B5MF"]["p_exact"] == stored["tests"]["B5MF"]["p_exact"]
    out["exact_signflip"] = exact

    # ---------- 2. reconciliation of the two stored resplit analyses ----------
    a3 = json.load(open(os.path.join(RES, "a3_statistics.json")))
    a3b = json.load(open(os.path.join(RES, "a3b_resplit.json")))
    cal = a3["calibration_resampling"]["diffs"]["Q1-B0"]
    rep = a3b["diffs"]["Q1-B0"]
    out["resplit_reconciliation"] = {
        "calibration_resampling_with_replacement": {
            "script": "analysis/STAGE1_AUDIT/scripts/a3_statistics.py",
            "estimand": "CAL graphs bootstrapped with replacement, TEST set fixed, q recomputed per model",
            "n_reps": a3["calibration_resampling"]["n_boot"],
            "Q1-B0": cal,
        },
        "cal_test_repartition": {
            "script": "analysis/STAGE1_AUDIT/scripts/a3b_resplit.py",
            "estimand": "324 non-TRAIN graphs re-partitioned 143 CAL / 181 evaluation, 200 reps",
            "n_reps": a3b["n_rep"],
            "Q1-B0": rep,
        },
        "why_they_differ": (
            "Different estimands: the calibration bootstrap holds the TEST set fixed and resamples CAL graphs "
            "with replacement (measures calibration-sample uncertainty); the repartition redraws the CAL/TEST "
            "allocation entirely, so the evaluation set - and hence the counts being differenced - changes in "
            "every replicate (measures split-allocation variability). The repartition means are not comparable "
            "to the frozen 352-287 point estimate."
        ),
    }

    # ---------- 3. joint sensitivity (approximation) ----------
    s2 = json.load(open(os.path.join(PKG, "stage2", "stage2_summary.json")))
    a5c = json.load(open(os.path.join(RES, "a5c_subsample_summary.json")))
    draw_sets = {
        "7_subsample_redraws_frozen_grid": np.array([r["Q1_cert"] for r in a5c["table"]], dtype=float),
        "20_draws_MSE_CV": np.array(s2["representations"]["Q"]["MSE"]["per_draw"], dtype=float),
        "20_draws_PD_CV": np.array(s2["representations"]["Q"]["PD"]["per_draw"], dtype=float),
    }
    # calibration-resampling distribution of Q1-B0: stored moments only -> normal approximation
    cal_mean, cal_sd = cal["mean"], cal["sd"]
    rng = np.random.default_rng(20261211)
    n_mc = 200_000
    cal_mc = rng.normal(cal_mean, cal_sd, n_mc)
    joint = {}
    for name, draws in draw_sets.items():
        draw_dev = draws - 352.0  # deviation of the Q1 count from the frozen draw (B0 fixed at 287)
        tot = cal_mc + rng.choice(draw_dev, n_mc)
        joint[name] = {
            "draw_mean_diff": float(draws.mean() - B0_FROZEN),
            "draw_sd": float(draws.std(ddof=1)),
            "joint_mean": float(tot.mean()),
            "joint_sd": float(tot.std(ddof=1)),
            "joint_q025": float(np.quantile(tot, 0.025)),
            "joint_q975": float(np.quantile(tot, 0.975)),
            "joint_frac_le_0": float(np.mean(tot <= 0)),
            "normal_frac_le_0": normal_frac_le_0(float(tot.mean()), float(tot.std())),
        }
    joint["calibration_only_reference"] = {
        "draw_mean_diff": 0.0,
        "draw_sd": 0.0,
        "joint_mean": float(cal_mc.mean()),
        "joint_sd": float(cal_mc.std(ddof=1)),
        "joint_q025": float(np.quantile(cal_mc, 0.025)),
        "joint_q975": float(np.quantile(cal_mc, 0.975)),
        "joint_frac_le_0": float(np.mean(cal_mc <= 0)),
        "normal_frac_le_0": normal_frac_le_0(float(cal_mc.mean()), float(cal_mc.std())),
        "stored_empirical_frac_le_0": cal["frac_le_0"],
    }
    out["joint_sensitivity_approx"] = {
        "assumptions": [
            "draw and calibration-split effects are independent",
            "calibration-resampling distribution approximated as normal from its stored mean and sd",
            "draw deviation measured against the frozen Q1 count (352); B0 fixed at 287",
        ],
        "calibration_component": {"mean": cal_mean, "sd": cal_sd},
        "scenarios": joint,
    }

    with open(os.path.join(OUTDIR, "q1_011_joint_sensitivity.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=2)

    # ---------- print ----------
    print("## Exact sign-flip p (recomputed)")
    for k, v in exact.items():
        print(f"- {k}: diff {v['diff']}, nonzero graphs {v['graphs_nonzero']}, p = {v['p_exact']!r} "
              f"(stored {v['stored_p_exact']!r}, match={v['match_stored']})")
    print()
    print("## CAL/TEST sensitivity reconciliation")
    print(f"- calibration resampling (2000 reps, TEST fixed): mean {cal['mean']}, sd {cal['sd']}, "
          f"q025 {cal['q025']}, q975 {cal['q975']}, frac_le_0 {cal['frac_le_0']}")
    print(f"- CAL/TEST repartition (200 reps): mean {rep['mean']}, sd {rep['sd']}, "
          f"q025 {rep['q025']}, q975 {rep['q975']}, frac_negative {rep['frac_negative']}")
    print()
    print("## Joint sensitivity (approximation)")
    print("| scenario | draw mean diff | draw sd | joint mean | joint sd | joint 95% interval | frac <= 0 |")
    print("|---|---|---|---|---|---|---|")
    for k, v in joint.items():
        print(f"| {k} | {v['draw_mean_diff']:+.1f} | {v['draw_sd']:.1f} | {v['joint_mean']:+.1f} | "
              f"{v['joint_sd']:.1f} | [{v['joint_q025']:.1f}, {v['joint_q975']:.1f}] | {v['joint_frac_le_0']:.3f} |")


if __name__ == "__main__":
    main()
