"""Stage-2 repeated training-draw analysis (Table 4, Figure 4).

Default mode (seconds): re-derives every Stage-2 summary statistic used in the manuscript from the 160 per-draw
result files ``analysis/STAGE2/results/main/dNN_<rep>.json`` (20 pre-specified draws × 8 representations) and checks
them against the recorded summary ``analysis/STAGE2/results/s2_summary.json``.

Option
  --rerun-draw J [J ...]   re-run the QGD-Δ representation ("Q") for training draw J with the ORIGINAL Stage-2 runner
                           (``analysis/STAGE2/scripts/s2_run.py::run_one``; both selection arms) and compare the
                           certificate counts with the stored per-draw file (≈4 min per draw; requires the Stage-2
                           feature cache ``analysis/STAGE2/cache/features_s2.npz``).

IMPORTANT: the decision-aligned (PD-CV) selection arm is a change of the model-selection criterion of the pipeline.
It is applied identically to every representation and is NOT evidence of a quantum-specific improvement.

usage (from QGD_Delta_Reproducibility/):  python scripts/reproduce_stage2.py [--rerun-draw 0]
output: results/stage2/stage2_summary.json
"""
import argparse
import glob
import json
import os
import sys

import _bootstrap  # noqa: F401
import numpy as np

from utilities import check, dump_json, load_json, repo_path
import statistics as ST

ap = argparse.ArgumentParser()
ap.add_argument("--rerun-draw", type=int, nargs="*", default=[])
args = ap.parse_args()

MAIN = repo_path("analysis/STAGE2/results/main")
SUMM = load_json(repo_path("analysis/STAGE2/results/s2_summary.json"))
B0 = 287
REPS = ["Q", "MF", "U0", "ND24", "C11", "C11+Q", "C11+MF", "C11+U0"]
CHECKS = []
OUT = dict(source_dir="analysis/STAGE2/results/main", n_files=len(glob.glob(os.path.join(MAIN, "d??_*.json"))), representations={})
CHECKS.append(check("number of per-draw result files", OUT["n_files"], 160))
for rep in REPS:
    OUT["representations"][rep] = {}
    for arm in ("MSE", "PD"):
        per = []; wr = []; cov = []
        for j in range(20):
            a = load_json(os.path.join(MAIN, f"d{j:02d}_{rep}.json"))["arms"][arm]
            per.append(a["n_cert"]); wr.append(a["n_wrong"]); cov.append(a["graph_coverage"])
        per = np.array(per)
        s = ST.summarize(per)
        s.update(per_draw=per.tolist(), n_above_B0=int((per > B0).sum()), mean_graph_coverage=float(np.mean(cov)),
                 pooled_wrong_rate=float(np.sum(wr) / per.sum()), wrong_total=int(np.sum(wr)))
        rec = SUMM["representations"][rep][arm]
        s["validity_gate_recorded"] = rec.get("validity_gate")
        OUT["representations"][rep][arm] = s
        CHECKS.append(check(f"{rep} {arm} per-draw counts == recorded", per.tolist(), rec["per_draw"]))
        CHECKS.append(check(f"{rep} {arm} mean", s["mean"], rec["cert"]["mean"], 1e-9))
        CHECKS.append(check(f"{rep} {arm} sd", s["sd"], rec["cert"]["sd"], 1e-9))
q = OUT["representations"]["Q"]
CHECKS.append(check("Q MSE-CV mean 257.5", round(q["MSE"]["mean"], 1), 257.5))
CHECKS.append(check("Q MSE-CV sd 40.3", round(q["MSE"]["sd"], 1), 40.3))
CHECKS.append(check("Q PD-CV mean 382.9", round(q["PD"]["mean"], 1), 382.9))
CHECKS.append(check("Q PD-CV sd 25.8", round(q["PD"]["sd"], 1), 25.8))
CHECKS.append(check("Q MSE-CV draws above B0 (5/20)", q["MSE"]["n_above_B0"], 5))
CHECKS.append(check("Q PD-CV draws above B0 (20/20)", q["PD"]["n_above_B0"], 20))
OUT["Q_PD_minus_MSE"] = dict(per_draw=(np.array(q["PD"]["per_draw"]) - np.array(q["MSE"]["per_draw"])).tolist(),
                             mean=float(np.mean(np.array(q["PD"]["per_draw"]) - np.array(q["MSE"]["per_draw"]))))
OUT["recorded_contrasts"] = {arm: {k: {kk: v[kk] for kk in ("a", "b", "mean", "ci95_draw_boot", "decision") if kk in v}
                                   for k, v in SUMM["contrasts"][arm].items()} for arm in SUMM["contrasts"]}
OUT["recorded_status"] = SUMM["status"]
OUT["grid_edge_rate_Q"] = {arm: SUMM["representations"]["Q"][arm].get("m_edge_rate") for arm in ("MSE", "PD")}
OUT["selected_hp_Q"] = {arm: SUMM["representations"]["Q"][arm].get("hp") for arm in ("MSE", "PD")}
OUT["instability_Q"] = SUMM["instability"].get("Q")
OUT["coverage_gate_failures"] = {f"{rep} {arm}": OUT["representations"][rep][arm]["mean_graph_coverage"]
                                 for rep in REPS for arm in ("MSE", "PD") if OUT["representations"][rep][arm]["validity_gate_recorded"] is False}

if args.rerun_draw:
    sys.path.insert(0, repo_path("stage2_scripts"))
    import s2_common as S
    import s2_run as R
    OUT["reruns"] = []
    for j in args.rerun_draw:
        sub = S.draw_subsample(R.C["train_idx"], j)
        res, _ = R.run_one("Q", sub, lambda_profile=False, shots=None)
        stored = load_json(os.path.join(MAIN, f"d{j:02d}_Q.json"))["arms"]
        row = dict(draw=j, seconds=res["seconds_total"] if "seconds_total" in res else None)
        for arm in ("MSE", "PD"):
            row[arm] = dict(rerun=(res["arms"][arm]["n_cert"], res["arms"][arm]["n_wrong"], res["arms"][arm]["m"], res["arms"][arm]["lam"]),
                            stored=(stored[arm]["n_cert"], stored[arm]["n_wrong"], stored[arm]["m"], stored[arm]["lam"]))
            CHECKS.append(check(f"rerun draw {j} Q {arm} certificates", res["arms"][arm]["n_cert"], stored[arm]["n_cert"]))
            CHECKS.append(check(f"rerun draw {j} Q {arm} wrong", res["arms"][arm]["n_wrong"], stored[arm]["n_wrong"]))
        OUT["reruns"].append(row)
        print(row, flush=True)

OUT["checks"] = CHECKS
OUT["all_checks_pass"] = bool(all(c["match"] for c in CHECKS))
dump_json(OUT, "stage2", "stage2_summary.json")
print({rep: (round(OUT["representations"][rep]["MSE"]["mean"], 1), round(OUT["representations"][rep]["PD"]["mean"], 1)) for rep in REPS})
print("checks:", sum(c["match"] for c in CHECKS), "/", len(CHECKS), "ALL PASS" if OUT["all_checks_pass"] else [c for c in CHECKS if not c["match"]])
