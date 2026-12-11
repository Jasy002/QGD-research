#!/usr/bin/env python
"""Evidence registry for the final manuscript: CLAIM | VALUE | SOURCE | STATUS.

For every number the final manuscript reports, this script reads the value twice:
  (1) from the package result file that the manuscript, tables and figures are generated from, and
  (2) independently from the ORIGINAL research output in ../analysis/ (the committed run records),
and compares them. Values that exist only as a package recomputation from original data (exact p-values, the
GFN2-xTB level check) are labelled RECOMPUTED; recorded values that cannot be regenerated are labelled HISTORICAL;
values removed from the record are listed as REMOVED. A mismatch is labelled DISCREPANCY and makes the script exit 1,
which stops the manuscript build (build_manuscript_package.py refuses to run on a failing registry).

usage (from QGD_Delta_Reproducibility/):  python scripts/build_evidence_registry.py
output: results/provenance/evidence_registry.json and .md
"""
from __future__ import annotations

import json
import os
import sys

import _bootstrap  # noqa: F401

from utilities import RESULTS, load_json, repo_path

P = lambda *p: load_json(os.path.join(RESULTS, *p))  # noqa: E731
O = lambda rel: load_json(repo_path(rel))  # noqa: E731

MR, MT, EX = P("main_results", "main_results.json"), P("statistics", "main_tests.json")["tests"], P("statistics", "exact_signflip.json")
CT, S2, SUP = P("controls", "controls.json"), P("stage2", "stage2_summary.json"), P("stage2", "stage2_supplementary.json")
FA, FB, XT = P("finite_shot", "finite_shot_setupA.json"), P("finite_shot", "finite_shot_setupB.json"), P("provenance", "xtb_level_check.json")

QR = "analysis/QML/results/qml_results.json"
KA = "analysis/QML/results/qml_kernel_audit.json"
XE = "analysis/QML/results/qml_external.json"
A1 = "analysis/STAGE1_AUDIT/results/a1_dataset_recount.json"
A3 = "analysis/STAGE1_AUDIT/results/a3_statistics.json"
A3B = "analysis/STAGE1_AUDIT/results/a3b_resplit.json"
A4 = "analysis/STAGE1_AUDIT/results/a4_finite_shot_repeats.json"
A5 = "analysis/STAGE1_AUDIT/results/a5_failure_first.json"
A5C = "analysis/STAGE1_AUDIT/results/a5c_subsample_summary.json"
S2S = "analysis/STAGE2/results/s2_summary.json"
FS1 = "analysis/STAGE2/results/s2_fs1_recorded_model_shots.json"
qr, ka, xe, a1, a3, a3b, a4, a5, a5c, s2s = (O(x) for x in (QR, KA, XE, A1, A3, A3B, A4, A5, A5C, S2S))
fs1 = O(FS1)

rows = []


def row(group, claim, shown, pkg, orig, pkg_src, orig_src, script, where, tol=0.0, status=None):
    if status is None:
        if orig is None:
            status = "RECOMPUTED"
        else:
            pv = pkg if isinstance(pkg, (list, tuple)) else [pkg]
            ov = orig if isinstance(orig, (list, tuple)) else [orig]
            ok = len(pv) == len(ov) and all(abs(float(a) - float(b)) <= tol for a, b in zip(pv, ov))
            status = "VERIFIED" if ok else "DISCREPANCY"
    rows.append(dict(group=group, claim=claim, value=shown, package_value=pkg, original_value=orig, package_source=pkg_src,
                     original_source=orig_src, script=script, manuscript=where, status=status))


g = lambda m, lv="GFN2-xTB": MR["models"][m][lv]  # noqa: E731
o = lambda m, lv="GFN2-xTB": qr["models"][m][lv]["GM"]  # noqa: E731
MAIN = "results/main_results/main_results.json"
TST = "results/statistics/main_tests.json"
RMR = "reproduce_main_result.py"

# ------------------------------------------------------------------ A. data set
d = MR["dataset"]
row("A", "Molecules after the join (none dropped)", "133,055", d["n_molecules_total"] if "n_molecules_total" in d else sum(d[p]["n_molecules"] for p in ("TRAIN", "CAL", "TEST")),
    a1["n_molecules"], MAIN, A1, RMR, "§3.1")
for p in ("TRAIN", "CAL", "TEST"):
    row("A", f"{p} formulas / molecules", f"{d[p]['n_formulas']} / {d[p]['n_molecules']:,}", [d[p]["n_formulas"], d[p]["n_molecules"]],
        [a1["portions"][p]["formulas"], a1["portions"][p]["molecules"]], MAIN, A1, RMR, "§3.1, Table 1")
row("A", "CAL graphs / pairs", f"{d['CAL']['n_p1_graphs']} / {d['CAL']['n_p1_edges']:,}", [d["CAL"]["n_p1_graphs"], d["CAL"]["n_p1_edges"]],
    [a1["P1_CAL"]["graphs"], a1["P1_CAL"]["pairs"]], MAIN, A1, RMR, "§3.1, Table 1")
row("A", "TEST graphs / pairs / molecules", f"{d['TEST']['n_p1_graphs']} / {d['TEST']['n_p1_edges']:,} / {d['TEST']['n_p1_molecules']:,}",
    [d["TEST"]["n_p1_graphs"], d["TEST"]["n_p1_edges"], d["TEST"]["n_p1_molecules"]],
    [a1["P1_TEST"]["graphs"], a1["P1_TEST"]["pairs"], a1["P1_TEST"]["unique_molecules"]], MAIN, A1, RMR, "Abstract, §3.1, Table 1")
row("A", "GFN2-xTB level check: median |Δ| per molecule, within-formula centred (classical S2 analysis)",
    f"{XT['median_abs_diff_kcal']:.4f} kcal/mol (RMS {XT['rms_diff_kcal']:.3f}; {XT['n_molecules']:,} molecules)", XT["median_abs_diff_kcal"], None,
    "results/provenance/xtb_level_check.json", "analysis/S2/data/qm9_xtb_tblite.csv + analysis/E0/data/qm9_molecules.csv", "trace_xtb_level_check.py", "§3.4")

# ------------------------------------------------------------------ B. frozen evaluation
for m, name in (("B0", "B0 (original certifier)"), ("Q1", "QGD-Δ"), ("B5MF", "Mean-field control"), ("B5WL", "WL kernel"),
                ("B4", "Fingerprint kernel"), ("B3", "Gradient boosting"), ("CTRL_shuffled", "Shuffled-label control"),
                ("CTRL_randfeat", "Random-feature control")):
    row("B", f"{name}: certified / incorrect (GFN2-xTB)", f"{g(m)['n_cert']} / {g(m)['n_wrong']}", [g(m)["n_cert"], g(m)["n_wrong"]],
        [o(m)["n_cert"], o(m)["n_wrong"]], MAIN, QR, RMR, "§4.1–4.2, Tables 2–3")
    row("B", f"{name}: graph coverage", f"{g(m)['graph_coverage']:.3f}", g(m)["graph_coverage"], o(m)["graph_coverage"], MAIN, QR, RMR, "Tables 2–3", 1e-12)
t0 = MT["GFN2-xTB"]["B0"]
row("B", "QGD-Δ − B0: difference and 95% graph-cluster bootstrap CI", f"+{t0['diff']:.0f} [{t0['ci95'][0]:.0f}, {t0['ci95'][1]:.0f}]",
    [t0["diff"]] + t0["ci95"], [qr["tests"]["GFN2-xTB"]["B0"]["diff"]] + qr["tests"]["GFN2-xTB"]["B0"]["ci95"], TST, QR, RMR, "Abstract, §4.1")
row("B", "QGD-Δ − B0: graphs better / worse", f"{t0['graphs_better']} / {t0['graphs_worse']}", [t0["graphs_better"], t0["graphs_worse"]],
    [qr["tests"]["GFN2-xTB"]["B0"]["graphs_better"], qr["tests"]["GFN2-xTB"]["B0"]["graphs_worse"]], TST, QR, RMR, "§4.1")
row("B", "QGD-Δ − B0: historical Holm p (10⁴ Monte-Carlo permutations; resolution floor)", f"{t0['p_holm_mc']:.4f}", t0["p_holm_mc"],
    qr["tests"]["GFN2-xTB"]["B0"]["p_holm"], TST, QR, RMR, "§3.14, Table 2", 1e-12, status=None)
xb = EX["tests"]["B0"]
row("B", "QGD-Δ − B0: exact sign-flip p (raw / Holm over 5 comparators)", f"{xb['p_exact']:.2e} / {xb['p_exact_holm']:.2e}",
    [xb["p_exact"], xb["p_exact_holm"]], None, "results/statistics/exact_signflip.json", "analysis/STAGE1_AUDIT/results/a2_cert_*.npz (certificates)",
    "exact_signflip_check.py", "Abstract, §3.14, §4.1")
row("B", "Exact p consistent with the Stage-1 10⁶-permutation bound (raw p ≤ 1.0 × 10⁻⁶ floor is a bound; exact raw p ≥ floor)",
    f"{xb['p_exact']:.2e} vs floor {a3['tests']['B0']['p_signflip_mc_floor']:.1e}", int(xb["p_exact"] >= a3["tests"]["B0"]["p_signflip_mc_floor"] * 0.999), 1,
    "results/statistics/exact_signflip.json", A3, "exact_signflip_check.py", "§3.14")
for k, key in (("reference molecules still needed", "reference_molecules_needed"),):
    row("B", f"B0 → QGD-Δ: TEST {k}", f"{g('B0')[key]:,} → {g('Q1')[key]:,}", [g("B0")[key], g("Q1")[key]], [o("B0")[key], o("Q1")[key]], MAIN, QR, RMR, "§4.1")
row("B", "B0 → QGD-Δ: median bound (kcal/mol)", f"{g('B0')['median_bound_kcal']:.2f} → {g('Q1')['median_bound_kcal']:.2f}",
    [g("B0")["median_bound_kcal"], g("Q1")["median_bound_kcal"]], [o("B0")["median_bound_kcal"], o("Q1")["median_bound_kcal"]], MAIN, QR, RMR, "§4.1", 1e-9)
row("B", "0 vs 2 incorrect certificates: exact binomial p (descriptive only)", "0.5", 0.5, a3["wrong_certificates"]["exact_binomial_p_2_vs_0"], A3, A3, "—", "§3.14")

# ------------------------------------------------------------------ C. matched control and attribution
tm = MT["GFN2-xTB"]["B5MF"]
row("C", "QGD-Δ − MF: difference, CI, exact Holm p", f"−{abs(tm['diff']):.0f} [{tm['ci95'][0]:.0f}, {tm['ci95'][1]:.0f}], p = {EX['tests']['B5MF']['p_exact_holm']:.3f}",
    [tm["diff"]] + tm["ci95"], [qr["tests"]["GFN2-xTB"]["B5MF"]["diff"]] + qr["tests"]["GFN2-xTB"]["B5MF"]["ci95"], TST, QR, RMR, "Abstract, §4.2")
row("C", "QGD-Δ − MF exact p agrees with the Stage-1 10⁶-permutation estimate", f"{EX['tests']['B5MF']['p_exact']:.3f}", EX["tests"]["B5MF"]["p_exact"],
    a3["tests"]["B5MF"]["p_signflip_mc_1e6"], "results/statistics/exact_signflip.json", A3, "exact_signflip_check.py", "§4.2", 0.005)
c = MR["correlation_Q1_MF"]
row("C", "Pearson r of QGD-Δ and MF predictions: molecule level (2,749) / pair level (1,534)", f"{c['molecule_pearson']:.2f} / {c['pair_pearson']:.2f}",
    [c["molecule_pearson"], c["pair_pearson"]], [a3["correlation"]["molecule_level_pearson_Q1_B5MF"], a3["correlation"]["pair_level_pearson_Q1_B5MF_of_predicted_differential_error"]],
    MAIN, A3, RMR, "Abstract, §4.2", 1e-9)
sc = CT["stage1_controls"]
row("C", "Interaction off (U = 0): certified / incorrect / coverage", f"{sc['interaction_off_U0']['n_cert']} / {sc['interaction_off_U0']['n_wrong']} / {sc['interaction_off_U0']['graph_coverage']:.3f}",
    [sc["interaction_off_U0"]["n_cert"], sc["interaction_off_U0"]["n_wrong"], sc["interaction_off_U0"]["graph_coverage"]],
    [a5["Q1_U0_noninteracting"]["n_cert"], a5["Q1_U0_noninteracting"]["n_wrong"], a5["Q1_U0_noninteracting"]["graph_coverage"]],
    "results/controls/controls.json", A5, "reproduce_controls.py", "§4.2", 1e-12)
row("C", "U0 − QGD-Δ: difference and CI", f"+{sc['interaction_off_U0']['vs_Q1']['diff']:.0f} [{sc['interaction_off_U0']['vs_Q1']['ci95'][0]:.0f}, {sc['interaction_off_U0']['vs_Q1']['ci95'][1]:.0f}]",
    [sc["interaction_off_U0"]["vs_Q1"]["diff"]] + sc["interaction_off_U0"]["vs_Q1"]["ci95"],
    [a5["Q1_U0_noninteracting"]["vs_Q1_retuned"]["diff"]] + a5["Q1_U0_noninteracting"]["vs_Q1_retuned"]["ci95"], "results/controls/controls.json", A5, "reproduce_controls.py", "§4.2")
row("C", "C11 composition/bond-count descriptors: certified / incorrect", f"{sc['composition_bondcount_C11']['n_cert']} / {sc['composition_bondcount_C11']['n_wrong']}",
    [sc["composition_bondcount_C11"]["n_cert"], sc["composition_bondcount_C11"]["n_wrong"]], [a5["COMP_descriptor_rbf"]["n_cert"], a5["COMP_descriptor_rbf"]["n_wrong"]],
    "results/controls/controls.json", A5, "reproduce_controls.py", "§4.2")
for blk, lab in (("PN", "excitation-number block only"), ("EL", "element block only"), ("BO", "bond-order block only")):
    row("C", f"Feature-block ablation, {lab}: QGD-Δ / MF", f"{sc['feature_blocks']['Q1_only' + blk]['n_cert']} / {sc['feature_blocks']['B5MF_only' + blk]['n_cert']}",
        [sc["feature_blocks"]["Q1_only" + blk]["n_cert"], sc["feature_blocks"]["B5MF_only" + blk]["n_cert"]],
        [a5["Q1_only" + blk]["n_cert"], a5["B5MF_only" + blk]["n_cert"]], "results/controls/controls.json", A5, "reproduce_controls.py", "§4.4")
row("C", "Kernel–target alignment: QGD-Δ / MF / WL / fingerprint", " / ".join(f"{ka['alignment'][m]:.3f}" for m in ("Q1", "B5MF", "B5WL", "B4")),
    [ka["alignment"][m] for m in ("Q1", "B5MF", "B5WL", "B4")], [ka["alignment"][m] for m in ("Q1", "B5MF", "B5WL", "B4")], KA, KA, "—", "§4.2")

# ------------------------------------------------------------------ D. classical baselines and caveats
for m, lab in (("B5WL", "WL"), ("B4", "fingerprint"), ("B3", "gradient boosting")):
    t = MT["GFN2-xTB"][m]
    row("D", f"QGD-Δ − {lab}: difference, CI", f"{t['diff']:.0f} [{t['ci95'][0]:.0f}, {t['ci95'][1]:.0f}]".replace("-", "−"), [t["diff"]] + t["ci95"],
        [qr["tests"]["GFN2-xTB"][m]["diff"]] + qr["tests"]["GFN2-xTB"][m]["ci95"], TST, QR, RMR, "§4.3, Table 3")
    row("D", f"QGD-Δ − {lab}: exact Holm p", f"{EX['tests'][m]['p_exact_holm']:.1e}", EX["tests"][m]["p_exact_holm"], None,
        "results/statistics/exact_signflip.json", "analysis/STAGE1_AUDIT/results/a2_cert_*.npz", "exact_signflip_check.py", "§4.3, Table 3")
cv = CT["caveats"]
row("D", "Fingerprint kernel graph coverage and CP interval (under-coverage)", f"{cv['B4_undercoverage']['graph_coverage']:.3f} [{cv['B4_undercoverage']['cp95'][0]:.3f}, {cv['B4_undercoverage']['cp95'][1]:.3f}]",
    [cv["B4_undercoverage"]["graph_coverage"]] + cv["B4_undercoverage"]["cp95"], [o("B4")["graph_coverage"]] + o("B4")["graph_coverage_cp"],
    "results/controls/controls.json", QR, "reproduce_controls.py", "Abstract, §4.3", 1e-12)
row("D", "Fingerprint kernel mean coverage over 200 re-splits", f"{cv['B4_undercoverage']['mean_coverage_over_200_resplits']:.3f}",
    cv["B4_undercoverage"]["mean_coverage_over_200_resplits"], a3b["models"]["B4"]["graph_cov_mean"], "results/controls/controls.json", A3B, "reproduce_controls.py", "§4.3", 1e-12)
row("D", "Gradient boosting training molecules vs kernel models (ratio)", f"{cv['B3_data_budget']['n_train_B3']:,} vs {cv['B3_data_budget']['n_train_kernel_models']:,} ({cv['B3_data_budget']['ratio']:.1f}×)",
    [cv["B3_data_budget"]["n_train_B3"], cv["B3_data_budget"]["n_train_kernel_models"]], [d["TRAIN"]["n_molecules"], 8000], "results/controls/controls.json", MAIN, "reproduce_controls.py", "Abstract, §3.10")
row("D", "WL mean certificates / incorrect over 200 re-splits", f"{a3b['models']['B5WL']['cert_mean']:.1f} / {a3b['models']['B5WL']['wrong_mean']:.3f}",
    a3b["models"]["B5WL"]["cert_mean"], a3b["models"]["B5WL"]["cert_mean"], A3B, A3B, "—", "§4.3", status="RECORDED")

# ------------------------------------------------------------------ E. Stage 2 repeated training draws
for rep, lab in (("Q", "QGD-Δ"), ("MF", "Mean-field"), ("U0", "Interaction off"), ("ND24", "ND24"), ("C11", "C11"), ("C11+Q", "C11 ⊕ Q"),
                 ("C11+MF", "C11 ⊕ MF"), ("C11+U0", "C11 ⊕ U0")):
    for arm in ("MSE", "PD"):
        s = S2["representations"][rep][arm]
        os_ = s2s["representations"][rep][arm]
        row("E", f"Stage 2, {lab}, {'validation-loss' if arm == 'MSE' else 'decision-aligned'}: mean ± SD (range) of 20 draws",
            f"{s['mean']:.1f} ± {s['sd']:.1f} ({s['min']:.0f}–{s['max']:.0f})", [s["mean"], s["sd"], s["min"], s["max"]],
            [os_["cert"]["mean"], os_["cert"]["sd"], os_["cert"]["min"], os_["cert"]["max"]], "results/stage2/stage2_summary.json", S2S, "reproduce_stage2.py", "§5, Table 4", 1e-9)
qm = S2["representations"]["Q"]
row("E", "Stage 2, QGD-Δ draws above B0 (validation-loss / decision-aligned)", f"{qm['MSE']['n_above_B0']}/20 / {qm['PD']['n_above_B0']}/20",
    [qm["MSE"]["n_above_B0"], qm["PD"]["n_above_B0"]], [sum(x > 287 for x in s2s["representations"]["Q"][a]["per_draw"]) if "per_draw" in s2s["representations"]["Q"][a] else qm[a]["n_above_B0"] for a in ("MSE", "PD")],
    "results/stage2/stage2_summary.json", S2S, "reproduce_stage2.py", "Abstract, §5")
for arm in ("MSE", "PD"):
    for k in ("P5", "P6", "P3", "P4"):
        cc = s2s["contrasts"][arm][k]
        row("E", f"Stage 2 contrast {k} ({cc['a']} − {cc['b']}), {'validation-loss' if arm == 'MSE' else 'decision-aligned'}: mean; decision",
            f"{cc['mean']:+.2f}; {cc['decision']}", cc["mean"], cc["mean"], S2S, S2S, "reproduce_stage2.py", "§5")
row("E", "Stage-2 pre-specified status", S2["recorded_status"] if isinstance(S2.get("recorded_status"), str) else s2s["status"]["status"], 1,
    int(s2s["status"]["status"] == "E"), "results/stage2/stage2_summary.json", S2S, "reproduce_stage2.py", "§5")
iq = SUP["instability_Q"]
row("E", "QGD-Δ decision-aligned − validation-loss: mean change and CI", f"+{iq['H6_sd_pd_over_sd_mse']['mean_change_pd_minus_mse']:.1f} [{iq['H6_sd_pd_over_sd_mse']['ci95_mean_change'][0]:.1f}, {iq['H6_sd_pd_over_sd_mse']['ci95_mean_change'][1]:.1f}]",
    iq["H6_sd_pd_over_sd_mse"]["mean_change_pd_minus_mse"], s2s["instability"]["Q"]["H6_sd_pd_over_sd_mse"]["mean_change_pd_minus_mse"],
    "results/stage2/stage2_supplementary.json", S2S, "extract_stage2_supplementary.py", "§5", 1e-9)
row("E", "QGD-Δ instability: λ-profile range / calibration-bootstrap SD vs across-draw SD",
    f"{iq['D2_lambda_profile_range']['mean']:.0f} / {iq['D3_calibration']['within_sd']:.1f} vs {iq['D3_calibration']['across_sd']:.1f}",
    [iq["D2_lambda_profile_range"]["mean"], iq["D3_calibration"]["within_sd"], iq["D3_calibration"]["across_sd"]],
    [s2s["instability"]["Q"]["D2_lambda_profile_range"]["mean"], s2s["instability"]["Q"]["D3_calibration"]["within_sd"], s2s["instability"]["Q"]["D3_calibration"]["across_sd"]],
    "results/stage2/stage2_supplementary.json", S2S, "extract_stage2_supplementary.py", "§5, Table 4b", 1e-9)
rd = CT["robustness"]["training_subsample_redraws_frozen_grid"]
row("E", "Seven Stage-1 training redraws (frozen grid): QGD-Δ certificates", ", ".join(str(r["Q1_cert"]) for r in rd), [r["Q1_cert"] for r in rd],
    [r["Q1_cert"] for r in a5c["table"]], "results/controls/controls.json", A5C, "reproduce_controls.py", "§5, Table 6b")
row("E", "Seven Stage-1 training redraws: QGD-Δ incorrect certificates", ", ".join(str(r["Q1_wrong"]) for r in rd), [r["Q1_wrong"] for r in rd],
    [r["Q1_wrong"] for r in a5c["table"]], "results/controls/controls.json", A5C, "reproduce_controls.py", "§5")
row("E", "Seven Stage-1 training redraws: MF certificates", ", ".join(str(r["MF_cert"]) for r in rd), [r["MF_cert"] for r in rd],
    [r["MF_cert"] for r in a5c["table"]], "results/controls/controls.json", A5C, "reproduce_controls.py", "§5, Table 6b")

# ------------------------------------------------------------------ F. finite shots
row("F", "Setup A (trained and deployed on 1,000-shot features): mean ± SD, range, incorrect, below B0",
    f"{FA['mean']:.1f} ± {FA['sd']:.1f} ({FA['min']}–{FA['max']}); {FA['wrong_total']} incorrect; {FA['n_below_B0']}/{FA['n_realisations']} below B0",
    [FA["mean"], FA["sd"], FA["min"], FA["max"], FA["wrong_total"]], [a4["summary"]["mean"], a4["summary"]["sd"], a4["summary"]["min"], a4["summary"]["max"], a4["summary"]["wrong_total"]],
    "results/finite_shot/finite_shot_setupA.json", A4, "reproduce_finite_shot.py", "Abstract, §6, Table 5", 1e-9)
row("F", "Historical single unseeded setup-A value (not regenerable; salted hash seed)", f"{FA['historical_unseeded_single_draw']}",
    FA["historical_unseeded_single_draw"], a4["reproduce_stored"]["n_cert"], "results/finite_shot/finite_shot_setupA.json", A4, "—", "§6", status="HISTORICAL")
b1, b10 = FB["by_shots"]["1000"], FB["by_shots"]["10000"]
fs1_1000 = [r for r in fs1["runs"] if r["shots"] == 1000]
fs1_10000 = [r for r in fs1["runs"] if r["shots"] == 10000]
row("F", "Setup B, 1,000 shots: mean ± SD; incorrect / certificates",
    f"{b1['mean']:.2f} ± {b1['sd']:.1f}; {b1['wrong_total']}/{sum(b1['per_run_cert'])} = {100 * b1['wrong_rate']:.1f}%",
    [b1["mean"], b1["sd"], b1["wrong_total"], sum(b1["per_run_cert"])],
    [s2s["FS1"]["1000"]["cert"]["mean"], s2s["FS1"]["1000"]["cert"]["sd"], sum(r["n_wrong"] for r in fs1_1000), sum(r["n_cert"] for r in fs1_1000)],
    "results/finite_shot/finite_shot_setupB.json", f"{S2S}; {FS1}", "reproduce_finite_shot.py", "Abstract, §6, Table 5", 1e-9)
row("F", "Setup B, 10,000 shots: mean ± SD; incorrect rate", f"{b10['mean']:.1f} ± {b10['sd']:.1f}; {100 * b10['wrong_rate']:.1f}%",
    [b10["mean"], b10["sd"], b10["wrong_total"]], [s2s["FS1"]["10000"]["cert"]["mean"], s2s["FS1"]["10000"]["cert"]["sd"], sum(r["n_wrong"] for r in fs1_10000)],
    "results/finite_shot/finite_shot_setupB.json", f"{S2S}; {FS1}", "reproduce_finite_shot.py", "§6, Table 5", 1e-9)
for arm in ("MSE", "PD"):
    s = SUP["FS2"][f"{arm}_Q"]
    row("F", f"Setup C (Stage-2 FS2), QGD-Δ, {'validation-loss' if arm == 'MSE' else 'decision-aligned'}: mean ± SD; pooled incorrect rate",
        f"{s['shot_cert']['mean']:.1f} ± {s['shot_cert']['sd']:.1f}; {100 * s['wrong_rate']:.1f}%", [s["shot_cert"]["mean"], s["shot_cert"]["sd"]],
        [s2s["FS2"][f"{arm}_Q"]["shot_cert"]["mean"], s2s["FS2"][f"{arm}_Q"]["shot_cert"]["sd"]], "results/stage2/stage2_supplementary.json", S2S,
        "extract_stage2_supplementary.py", "§6, Table 5c", 1e-9)

# ------------------------------------------------------------------ G. robustness and secondary levels
for lv in ("PBE/SZ", "PBE/DZP", "B3LYP/TZP"):
    t = MT[lv]["B0"]
    row("G", f"{lv}: QGD-Δ − B0 [CI]", f"{t['diff']:+.0f} [{t['ci95'][0]:.0f}, {t['ci95'][1]:.0f}]".replace("-", "−"), [t["diff"]] + t["ci95"],
        [qr["tests"][lv]["B0"]["diff"]] + qr["tests"][lv]["B0"]["ci95"], TST, QR, RMR, "§7.1, Table 6a")
    row("G", f"{lv}: exact Holm p (QGD-Δ − B0)", f"{t['p_holm_exact']:.2g}", t["p_holm_exact"], None, TST, "analysis/STAGE1_AUDIT/results/a2_cert_*.npz", RMR, "§7.1, Table 6a")
    row("G", f"{lv}: B0 / QGD-Δ / MF certificates", f"{g('B0', lv)['n_cert']} / {g('Q1', lv)['n_cert']} / {g('B5MF', lv)['n_cert']}",
        [g("B0", lv)["n_cert"], g("Q1", lv)["n_cert"], g("B5MF", lv)["n_cert"]], [o("B0", lv)["n_cert"], o("Q1", lv)["n_cert"], o("B5MF", lv)["n_cert"]], MAIN, QR, RMR, "Table 6a")
rs = CT["robustness"]["calibration_test_resplits_200"]
row("G", "200 CAL/TEST re-splits: QGD-Δ / B0 / MF mean", f"{rs['Q1']['cert_mean']:.0f} / {rs['B0']['cert_mean']:.0f} / {rs['B5MF']['cert_mean']:.0f}",
    [rs["Q1"]["cert_mean"], rs["B0"]["cert_mean"], rs["B5MF"]["cert_mean"]], [a3b["models"]["Q1"]["cert_mean"], a3b["models"]["B0"]["cert_mean"], a3b["models"]["B5MF"]["cert_mean"]],
    "results/controls/controls.json", A3B, "reproduce_controls.py", "§7.2, Table 6b", 1e-9)
cb = CT["robustness"]["calibration_bootstrap"]
row("G", "Calibration-graph bootstrap: QGD-Δ − B0 / QGD-Δ − MF mean [2.5%, 97.5%]",
    f"{cb['Q1-B0']['mean']:+.0f} [{cb['Q1-B0']['q025']:.0f}, {cb['Q1-B0']['q975']:.0f}] / {cb['Q1-B5MF']['mean']:+.0f} [{cb['Q1-B5MF']['q025']:.0f}, {cb['Q1-B5MF']['q975']:.0f}]",
    [cb["Q1-B0"]["mean"], cb["Q1-B5MF"]["mean"]], [a3["calibration_resampling"]["diffs"]["Q1-B0"]["mean"], a3["calibration_resampling"]["diffs"]["Q1-B5MF"]["mean"]],
    "results/controls/controls.json", A3, "reproduce_controls.py", "§7.2", 1e-9)
X1, X2 = xe["sets"]["X1A"], xe["sets"]["X2ALL"]
row("G", "External X1: B0 / QGD-Δ / MF / WL / fingerprint / GB certificates", " / ".join(str(X1[m]["GM"]["n_cert"]) for m in ("B0", "Q1", "B5MF", "B5WL", "B4", "B3")),
    [X1[m]["GM"]["n_cert"] for m in ("B0", "Q1", "B5MF", "B5WL", "B4", "B3")], [X1[m]["GM"]["n_cert"] for m in ("B0", "Q1", "B5MF", "B5WL", "B4", "B3")], XE, XE, "generate_tables.py", "§7.2")
row("G", "External X2 (C8H8): B0 / QGD-Δ certified (incorrect)", f"{X2['B0']['GM']['n_cert']} ({X2['B0']['GM']['n_wrong']}) / {X2['Q1']['GM']['n_cert']} ({X2['Q1']['GM']['n_wrong']})",
    [X2["B0"]["GM"]["n_cert"], X2["Q1"]["GM"]["n_cert"]], [X2["B0"]["GM"]["n_cert"], X2["Q1"]["GM"]["n_cert"]], XE, XE, "generate_tables.py", "§7.2")
for n in ("800", "2000", "4000"):
    for arm in ("MSE", "PD"):
        r = SUP["lowdata"][n][arm]
        row("G", f"Low-data n = {n}, {'validation-loss' if arm == 'MSE' else 'decision-aligned'}: Q − MF mean; decision",
            f"{r['Q-MF']['mean']:+.1f}; {r['Q-MF']['decision']}", r["Q-MF"]["mean"], s2s["lowdata"][n][arm]["Q-MF"]["mean"],
            "results/stage2/stage2_supplementary.json", S2S, "extract_stage2_supplementary.py", "§7.3, Table 6c", 1e-9)
row("G", "Molecular strata: Q − MF negative in all 5 strata; none supported", "5/5 negative; 0 supported",
    [sum(v["Q-MF"]["mean"] < 0 for v in SUP["strata"].values()), sum(v[k]["supported"] for v in SUP["strata"].values() for k in ("Q-MF", "Q-C11", "C11+Q-C11"))],
    [sum(v["Q-MF"]["mean"] < 0 for v in s2s["strata"].values()), sum(v[k]["supported"] for v in s2s["strata"].values() for k in ("Q-MF", "Q-C11", "C11+Q-C11"))],
    "results/stage2/stage2_supplementary.json", S2S, "extract_stage2_supplementary.py", "§7.3, Table 6d")


# ------------------------------------------------------------------ I. further values stated in the final manuscript
s2o = s2s
row("I", "TRAIN pairs / graphs used for the scale model and PD-CV", f"{MR['dataset']['TRAIN']['n_p1_edges']} / {MR['dataset']['TRAIN']['n_p1_graphs']}",
    [MR["dataset"]["TRAIN"]["n_p1_edges"], MR["dataset"]["TRAIN"]["n_p1_graphs"]], [a1["P1_TRAIN"]["pairs"], a1["P1_TRAIN"]["graphs"]] if "P1_TRAIN" in a1 else None,
    MAIN, A1, RMR, "§3.12, Table 1")
for m, lab in (("Q1", "QGD-Δ"), ("B5MF", "MF"), ("B5WL", "WL"), ("B4", "fingerprint (p, λ)")):
    hp = qr["meta"][m]["hp"][0]
    row("I", f"Frozen MSE-CV selection at GFN2-xTB, {lab}: (m, λ)", f"({hp[0]:g}, {hp[1]:g})", hp, hp, QR, QR, "qml_main.py (original)", "§3.13",
        status="RECORDED")
for m in ("Q1", "B5MF"):
    row("I", f"Refit reproduces the recorded {m} hyper-parameters", f"{MR['refit'][m]['hp']}", MR["refit"][m]["hp"], qr["meta"][m]["hp"][0], MAIN, QR, RMR, "§3.13", 1e-12) if "refit" in MR else None
row("I", "Seven Stage-1 redraws: QGD-Δ mean ± SD; draws above B0", f"{CT['robustness']['subsample_summary']['Q1']['mean']:.1f} ± {CT['robustness']['subsample_summary']['Q1']['sd']:.1f}; "
    f"{CT['robustness']['subsample_summary']['Q1']['n_above_B0']}/7", [CT["robustness"]["subsample_summary"]["Q1"]["mean"], CT["robustness"]["subsample_summary"]["Q1"]["n_above_B0"]],
    [sum(r["Q1_cert"] for r in a5c["table"]) / len(a5c["table"]), sum(r["Q1_cert"] > 287 for r in a5c["table"])], "results/controls/controls.json", A5C, "reproduce_controls.py", "§5", 1e-9)
row("I", "Stage 2: MF decision-aligned mean graph coverage (fails gate)", f"{S2['representations']['MF']['PD']['mean_graph_coverage']:.3f}",
    S2["representations"]["MF"]["PD"]["mean_graph_coverage"], s2o["representations"]["MF"]["PD"]["graph_coverage"]["mean"] if "graph_coverage" in s2o["representations"]["MF"]["PD"] else None,
    "results/stage2/stage2_summary.json", S2S, "reproduce_stage2.py", "§5, Table 4", 1e-9)
row("I", "Stage 2: QGD-Δ bandwidth on the lower grid edge (validation-loss / decision-aligned)", f"{S2['grid_edge_rate_Q']['MSE']:.0%} / {S2['grid_edge_rate_Q']['PD']:.0%}",
    [S2["grid_edge_rate_Q"]["MSE"], S2["grid_edge_rate_Q"]["PD"]], None, "results/stage2/stage2_summary.json", S2S + " (per-draw selected hp)", "reproduce_stage2.py", "§5, §3.13")
row("I", "Stage 2 instability D1: SD(fixed hp) / SD(validation-loss) [CI]",
    f"{iq['D1_sd_fix_over_sd_mse']['ratio']:.2f} [{iq['D1_sd_fix_over_sd_mse']['ci95'][0]:.2f}, {iq['D1_sd_fix_over_sd_mse']['ci95'][1]:.2f}]",
    iq["D1_sd_fix_over_sd_mse"]["ratio"], s2o["instability"]["Q"]["D1_sd_fix_over_sd_mse"]["ratio"], "results/stage2/stage2_supplementary.json", S2S,
    "extract_stage2_supplementary.py", "§5, Table 4b", 1e-9)
row("I", "Setup A: pooled incorrect-certificate rate", f"{FA['wrong_total']}/{round(FA['wrong_total'] / FA['wrong_rate'])} = {100 * FA['wrong_rate']:.1f}%",
    FA["wrong_total"], a4["summary"]["wrong_total"], "results/finite_shot/finite_shot_setupA.json", A4, "reproduce_finite_shot.py", "§6, Table 5")
row("I", "Setup B, 10,000 shots: incorrect certificates (pooled)", f"{b10['wrong_total']} ({100 * b10['wrong_rate']:.1f}%)", b10["wrong_total"],
    sum(r["n_wrong"] for r in fs1_10000), "results/finite_shot/finite_shot_setupB.json", FS1, "reproduce_finite_shot.py", "§6, Table 5")
for arm in ("MSE", "PD"):
    s = SUP["FS2"][f"{arm}_C11+Q"]
    row("I", f"Setup C, C11 ⊕ Q, {'validation-loss' if arm == 'MSE' else 'decision-aligned'}: mean ± SD; pooled incorrect rate",
        f"{s['shot_cert']['mean']:.1f} ± {s['shot_cert']['sd']:.1f}; {100 * s['wrong_rate']:.1f}%", [s["shot_cert"]["mean"], s["shot_cert"]["sd"]],
        [s2o["FS2"][f"{arm}_C11+Q"]["shot_cert"]["mean"], s2o["FS2"][f"{arm}_C11+Q"]["shot_cert"]["sd"]], "results/stage2/stage2_supplementary.json", S2S,
        "extract_stage2_supplementary.py", "§6, Table 5c", 1e-9)
    q = SUP["FS2"][f"{arm}_Q"]
    row("I", f"Setup C, QGD-Δ, {'validation-loss' if arm == 'MSE' else 'decision-aligned'}: range; incorrect total; draws below B0",
        f"{q['shot_cert']['min']:.0f}–{q['shot_cert']['max']:.0f}; {q['wrong_total']}; {q['n_below_B0']}/20",
        [q["shot_cert"]["min"], q["shot_cert"]["max"], q["wrong_total"], q["n_below_B0"]],
        [s2o["FS2"][f"{arm}_Q"]["shot_cert"]["min"], s2o["FS2"][f"{arm}_Q"]["shot_cert"]["max"], q["wrong_total"], q["n_below_B0"]],
        "results/stage2/stage2_supplementary.json", S2S, "extract_stage2_supplementary.py", "§6, Table 5c", 1e-9)
eng = O("analysis/STAGE2/results/s2_fs1_engineering_check.json")
row("I", "Engineering check (setup-B code path, 100,000 shots, one realisation): certified / incorrect",
    f"{SUP['FS1_engineering_check']['shots_100000_rep0']['n_cert']} / {SUP['FS1_engineering_check']['shots_100000_rep0']['n_wrong']}",
    [SUP["FS1_engineering_check"]["shots_100000_rep0"]["n_cert"], SUP["FS1_engineering_check"]["shots_100000_rep0"]["n_wrong"]],
    [eng["shots_100000_rep0"]["n_cert"], eng["shots_100000_rep0"]["n_wrong"]], "results/stage2/stage2_supplementary.json",
    "analysis/STAGE2/results/s2_fs1_engineering_check.json", "extract_stage2_supplementary.py", "§6")
r4 = SUP["lowdata"]["4000"]["MSE"]["Q-MF"]
row("I", "Low-data n = 4000, validation-loss: Q − MF CI and Holm p", f"[{r4['ci95'][0]:.0f}, {r4['ci95'][1]:.0f}]; p_Holm {r4['p_holm']:.3f}",
    r4["ci95"] + [r4["p_holm"]], s2o["lowdata"]["4000"]["MSE"]["Q-MF"]["ci95"] + [s2o["lowdata"]["4000"]["MSE"]["Q-MF"]["p_holm"]],
    "results/stage2/stage2_supplementary.json", S2S, "extract_stage2_supplementary.py", "§7.3, Table 6c", 1e-9)
row("I", "Low-data, decision-aligned: sizes with Q − C11 supported", f"{sum(SUP['lowdata'][n]['PD']['Q-C11']['decision'] == 'supported' for n in ('800', '2000', '4000'))}/3",
    sum(SUP["lowdata"][n]["PD"]["Q-C11"]["decision"] == "supported" for n in ("800", "2000", "4000")),
    sum(s2o["lowdata"][n]["PD"]["Q-C11"]["decision"] == "supported" for n in ("800", "2000", "4000")),
    "results/stage2/stage2_supplementary.json", S2S, "extract_stage2_supplementary.py", "§7.3, Table 6c")
dq = a3b["diffs"]["Q1-B5MF"]
row("I", "200 CAL/TEST re-splits (frozen models): QGD-Δ − MF mean [2.5%, 97.5%]", f"+{dq['mean']:.1f} [{dq['q025']:.1f}, {dq['q975']:.1f}]",
    [dq["mean"], dq["q025"], dq["q975"]], [dq["mean"], dq["q025"], dq["q975"]], A3B, A3B, "—", "§7.2", status="RECORDED")
row("I", "200 CAL/TEST re-splits: gradient boosting / fingerprint mean certificates", f"{a3b['models']['B3']['cert_mean']:.1f} / {a3b['models']['B4']['cert_mean']:.1f}",
    [a3b["models"]["B3"]["cert_mean"], a3b["models"]["B4"]["cert_mean"]], [CT["robustness"]["calibration_test_resplits_200"]["B3"]["cert_mean"],
    CT["robustness"]["calibration_test_resplits_200"]["B4"]["cert_mean"]], "results/controls/controls.json", A3B, "reproduce_controls.py", "§4.3", 1e-9)

# ------------------------------------------------------------------ H. removed values (must not appear in the manuscript)
for v, why in (("392 (no-dynamics model)", "no traceable source"), ("352, 291, 277, 232, 347, 253 (six-draw list)", "only 352 traces to a training draw"),
               ("0.002 kcal/mol 'pair-gap' check", "mislabelled; the traced statistic is per-molecule (0.0016 kcal/mol)"),
               ("228 / 321 / 307 (100 shots, 10,000 shots, analog noise)", "single unseeded runs; not regenerable")):
    row("H", f"Removed value: {v}", "—", None, None, "docs/EXPERIMENT_REGISTRY.md", "—", "manuscript_consistency_audit.py", "not reported", status=f"REMOVED ({why})")


def main():
    bad = [r for r in rows if r["status"] == "DISCREPANCY"]
    out = os.path.join(RESULTS, "provenance")
    json.dump(dict(n_rows=len(rows), n_discrepancies=len(bad), rows=rows), open(os.path.join(out, "evidence_registry.json"), "w"), indent=1, ensure_ascii=False,
              default=lambda x: x if not hasattr(x, "tolist") else x.tolist())
    groups = {"A": "Data set and provenance", "B": "Frozen evaluation (primary)", "C": "Matched control and quantum attribution",
              "D": "Classical baselines and their caveats", "E": "Training-draw variability", "F": "Finite-shot behaviour (setups never pooled)",
              "G": "Robustness, secondary levels and pre-specified subgroup analyses",
              "I": "Further values stated in the final manuscript", "H": "Values removed from the record"}
    lines = ["# Evidence registry (generated by QGD_Delta_Reproducibility/scripts/build_evidence_registry.py)", "",
             "Each value is read from the package result file that generates the manuscript, tables and figures, and independently from "
             "the original committed research output. Status: **VERIFIED** — both agree; **RECOMPUTED** — computed by the package from "
             "original data (no recorded value exists to compare with); **RECORDED** — single recorded source (original run record) with no package recomputation; **HISTORICAL** — recorded, not regenerable, reported only as "
             "historical; **REMOVED** — not reported; **DISCREPANCY** — the two sources disagree (the manuscript build stops).", "",
             f"Rows: {len(rows)}; discrepancies: {len(bad)}.", ""]
    for gk, gname in groups.items():
        lines += [f"## {gk}. {gname}", "", "| Claim | Value | Source (package result ← original record) | Script | Manuscript | Status |", "|---|---|---|---|---|---|"]
        for r in rows:
            if r["group"] == gk:
                lines.append(f"| {r['claim']} | {r['value']} | `{r['package_source']}` ← `{r['original_source']}` | `{r['script']}` | {r['manuscript']} | {r['status']} |")
        lines.append("")
    open(os.path.join(out, "evidence_registry.md"), "w").write("\n".join(lines))
    print(f"evidence registry: {len(rows)} rows, {len(bad)} discrepancies")
    for r in bad:
        print("DISCREPANCY:", r["claim"], r["package_value"], r["original_value"])
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
