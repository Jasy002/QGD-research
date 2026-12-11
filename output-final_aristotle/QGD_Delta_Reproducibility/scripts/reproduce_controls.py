"""Matched classical controls and baseline caveats (Table 3, part of Table 6).

Reads the frozen-draw evaluation produced by reproduce_main_result.py (results/main_results/main_results.json) and the
recorded Stage-1 control / robustness files, and assembles every control quantity used in the manuscript, including
the two disclosed baseline caveats:
  * fingerprint kernel (B4) graph coverage 0.906 with Clopper-Pearson upper limit < 0.95 on this split (under-coverage);
  * gradient boosting (B3) trained on 34,610 TRAIN molecules vs 8,000 for every kernel model (≈4.3× more data).
No model is fitted here.

usage (from QGD_Delta_Reproducibility/):  python scripts/reproduce_main_result.py && python scripts/reproduce_controls.py
output: results/controls/controls.json
"""
import os

import _bootstrap  # noqa: F401

from utilities import RESULTS, check, dump_json, load_json, repo_path

MR = load_json(os.path.join(RESULTS, "main_results", "main_results.json"))
META = load_json(repo_path("analysis/QML/data/preds_meta.json"))
A5 = load_json(repo_path("analysis/STAGE1_AUDIT/results/a5_failure_first.json"))
A5C = load_json(repo_path("analysis/STAGE1_AUDIT/results/a5c_subsample_summary.json"))
A3B = load_json(repo_path("analysis/STAGE1_AUDIT/results/a3b_resplit.json"))
A3 = load_json(repo_path("analysis/STAGE1_AUDIT/results/a3_statistics.json"))
KA = load_json(repo_path("analysis/QML/results/qml_kernel_audit.json"))
T = load_json(os.path.join(RESULTS, "statistics", "main_tests.json"))["tests"]["GFN2-xTB"]
C = []
OUT = dict(frozen_draw={}, caveats={}, stage1_controls={}, robustness={})
for m in ("B0", "Q1", "B5MF", "B5WL", "B4", "B3", "CTRL_shuffled", "CTRL_randfeat"):
    s = MR["models"][m]["GFN2-xTB"]
    OUT["frozen_draw"][m] = {k: s[k] for k in ("n_cert", "n_wrong", "graph_coverage", "graph_coverage_cp", "median_bound_kcal",
                                               "reference_molecules_needed", "mae_pair_residual")}
    OUT["frozen_draw"][m]["n_train"] = 0 if m == "B0" else META.get(m, {}).get("n_train") or 8000
    if m in T:
        OUT["frozen_draw"][m]["Q1_minus_model"] = {k: T[m][k] for k in ("diff", "ci95", "p_holm_mc", "p_exact", "p_holm_exact", "graphs_better", "graphs_worse")}
b4 = OUT["frozen_draw"]["B4"]
OUT["caveats"]["B4_undercoverage"] = dict(graph_coverage=b4["graph_coverage"], cp95=b4["graph_coverage_cp"],
                                          below_nominal_0p95=b4["graph_coverage_cp"][1] < 0.95,
                                          mean_coverage_over_200_resplits=A3B["models"]["B4"]["graph_cov_mean"])
C.append(check("B4 graph coverage rounds to 0.906", round(b4["graph_coverage"], 3), 0.906))
C.append(check("B4 CP upper limit < 0.95", int(b4["graph_coverage_cp"][1] < 0.95), 1))
ratio = META["B3"]["n_train"] / META["Q1"]["n_train"]
OUT["caveats"]["B3_data_budget"] = dict(n_train_B3=META["B3"]["n_train"], n_train_kernel_models=META["Q1"]["n_train"], ratio=ratio)
C.append(check("B3/kernel training-set ratio rounds to 4.3", round(ratio, 1), 4.3))
for m, (c, w) in {"B5MF": (358, 0), "B5WL": (523, 0), "B4": (505, 1), "B3": (615, 0)}.items():
    C.append(check(f"{m} certificates", OUT["frozen_draw"][m]["n_cert"], c))
C.append(check("Q1 - MF = -6", T["B5MF"]["diff"], -6))
OUT["stage1_controls"] = dict(
    composition_bondcount_C11=dict(n_cert=A5["COMP_descriptor_rbf"]["n_cert"], n_wrong=A5["COMP_descriptor_rbf"]["n_wrong"],
                                   graph_coverage=A5["COMP_descriptor_rbf"]["graph_coverage"]),
    interaction_off_U0=dict(n_cert=A5["Q1_U0_noninteracting"]["n_cert"], n_wrong=A5["Q1_U0_noninteracting"]["n_wrong"],
                            graph_coverage=A5["Q1_U0_noninteracting"]["graph_coverage"], vs_Q1=A5["Q1_U0_noninteracting"]["vs_Q1_retuned"]),
    feature_blocks={k: dict(n_cert=A5[k]["n_cert"], n_wrong=A5[k]["n_wrong"]) for k in A5 if "only" in k},
    shuffled_labels=OUT["frozen_draw"]["CTRL_shuffled"], random_features=OUT["frozen_draw"]["CTRL_randfeat"],
    kernel_target_alignment=KA["alignment"], geometric_difference=KA["geometric_difference"],
    correlation_Q1_MF=MR["correlation_Q1_MF"], certificate_overlap_Q1_MF=A3["correlation"]["certificate_overlap_Q1_B5MF"])
C.append(check("C11 control 353", OUT["stage1_controls"]["composition_bondcount_C11"]["n_cert"], 353))
C.append(check("U0 (interaction off) 418", OUT["stage1_controls"]["interaction_off_U0"]["n_cert"], 418))
OUT["robustness"] = dict(
    training_subsample_redraws_frozen_grid=A5C["table"], subsample_summary=A5C["summary"],
    calibration_test_resplits_200={m: {k: v for k, v in A3B["models"][m].items() if k in ("cert_mean", "cert_sd", "graph_cov_mean", "frac_splits_any_wrong")}
                                   for m in A3B["models"]},
    calibration_bootstrap=A3["calibration_resampling"]["diffs"])
C.append(check("seven training subsamples Q1 list", [r["Q1_cert"] for r in A5C["table"]], [352, 335, 272, 233, 136, 257, 252]))
OUT["checks"] = C
OUT["all_checks_pass"] = all(c["match"] for c in C)
dump_json(OUT, "controls", "controls.json")
print({m: (v["n_cert"], v["n_wrong"], round(v["graph_coverage"], 3), v["n_train"]) for m, v in OUT["frozen_draw"].items()})
print("checks:", sum(c["match"] for c in C), "/", len(C), [c for c in C if not c["match"]])
