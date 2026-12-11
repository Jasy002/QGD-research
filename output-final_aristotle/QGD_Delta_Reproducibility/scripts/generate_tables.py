"""Generate manuscript Tables 1-7 (Markdown + CSV) exclusively from package result files.

Prerequisites (run first): reproduce_main_result.py, reproduce_controls.py, reproduce_stage2.py,
reproduce_finite_shot.py, exact_signflip_check.py, trace_xtb_level_check.py.
usage (from QGD_Delta_Reproducibility/):  python scripts/generate_tables.py
output: tables/table{1..7}_*.md and .csv
"""
import os

import _bootstrap  # noqa: F401
import pandas as pd

from utilities import RESULTS, TABLES, load_json, repo_path

os.makedirs(TABLES, exist_ok=True)
J = lambda *p: load_json(os.path.join(RESULTS, *p))
MR = J("main_results", "main_results.json")
CT = J("controls", "controls.json")
S2 = J("stage2", "stage2_summary.json")
FA = J("finite_shot", "finite_shot_setupA.json")
FB = J("finite_shot", "finite_shot_setupB.json")
EX = J("statistics", "exact_signflip.json")
MT = J("statistics", "main_tests.json")["tests"]
XT = J("provenance", "xtb_level_check.json")
EXT = load_json(repo_path("analysis/QML/results/qml_external.json"))["sets"]
NAMES = {"B0": "B0 frozen certification graph (no Δ-model)", "Q1": "QGD-Δ (Q1)", "B5MF": "Mean-field control (B5-MF)",
         "B5WL": "Weisfeiler–Lehman kernel (B5-WL)", "B4": "Morgan-fingerprint Tanimoto kernel (B4)",
         "B3": "Gradient boosting (B3)", "CTRL_shuffled": "Shuffled-label control", "CTRL_randfeat": "Random-feature control"}


def fmt_p(p):
    return f"{p:.2g}" if p < 1e-3 else f"{p:.3f}"


def write(df, name, title, notes):
    df.to_csv(os.path.join(TABLES, name + ".csv"), index=False)
    with open(os.path.join(TABLES, name + ".md"), "w") as f:
        f.write(f"**{title}**\n\n{df.to_markdown(index=False)}\n\n{notes}\n")


# ---------------- Table 1
ds = MR["dataset"]
t1 = pd.DataFrame([
    ("Dataset", "QM9 (MultiXC-QM9 approximate energies; G4(MP2) reference)"),
    ("Reference energy", "electronic G4(MP2) atomisation energy (0 K G4(MP2) AE with the scaled B3LYP ZPE added back)"),
    ("Approximate (primary) level", "GFN2-xTB; secondary levels PBE/SZ, PBE/DZP, B3LYP/TZP"),
    ("Formula-level split (seed 20260928)", f"TRAIN {ds['TRAIN']['n_formulas']} formulas / {ds['TRAIN']['n_molecules']:,} molecules; "
                                            f"CAL {ds['CAL']['n_formulas']} / {ds['CAL']['n_molecules']:,}; TEST {ds['TEST']['n_formulas']} / {ds['TEST']['n_molecules']:,}"),
    ("Calibration graphs (CAL)", f"{ds['CAL']['n_p1_graphs']} formula graphs, {ds['CAL']['n_p1_edges']:,} pairs"),
    ("Test set (TEST)", f"{ds['TEST']['n_p1_graphs']} formula graphs, {ds['TEST']['n_p1_edges']:,} similarity-selected isomer pairs, {ds['TEST']['n_p1_molecules']:,} molecules"),
    ("TRAIN pairs (σ-model fit)", f"{ds['TRAIN']['n_p1_edges']:,} pairs in {ds['TRAIN']['n_p1_graphs']} graphs"),
    ("Pair rule", "≤ 10 anchors per formula (formulas with ≥ 5 molecules); each anchor paired with its most Tanimoto-similar isomer"),
    ("Δ-model training set", "8,000 TRAIN molecules (seed 20260929) for every kernel model; gradient boosting: all 34,610 TRAIN molecules"),
    ("Δ-learning target", "per-molecule GFN2-xTB − G4(MP2) atomisation-energy error after a TRAIN-fitted linear bond-count correction"),
    ("Kernel model", "kernel ridge regression; RBF γ = m / median sq. distance, m ∈ {0.25, 0.5, 1, 2, 4}; λ ∈ {10⁻³, 10⁻², 10⁻¹, 1}; 5-fold formula-grouped MSE-CV"),
    ("Certification", "graph-maximum split-conformal bound, α = 0.05, rank ⌈144 × 0.95⌉ = 137 of 143 CAL graphs"),
    ("QGD representation", "1 qubit per heavy atom (1–9 qubits on QM9); exact classical state-vector simulation; 144 features per molecule"),
    ("Statistical tests", "graph-level paired sign-flip test (exact enumeration; historical 10⁴-permutation Monte Carlo), graph-cluster bootstrap (10⁴), Holm over 5 comparators"),
], columns=["Item", "Setting"])
write(t1, "table1_dataset_configuration", "Table 1. Dataset and experimental configuration.",
      "Source: results/main_results/main_results.json (counts recomputed from the raw QM9 table), config/main_config.yaml.")

# ---------------- Table 2
rows = []
for m in ("B0", "Q1"):
    s = MR["models"][m]["GFN2-xTB"]
    rows.append((NAMES[m], s["n_cert"], s["n_wrong"], f"{s['graph_coverage']:.3f} [{s['graph_coverage_cp'][0]:.3f}, {s['graph_coverage_cp'][1]:.3f}]",
                 f"{s['median_bound_kcal']:.2f}", s["reference_molecules_needed"], f"{s['mae_pair_residual']:.2f}"))
t2 = pd.DataFrame(rows, columns=["Model", "Certified pairs (of 1,534)", "Wrong certificates", "Graph coverage [95% CP]",
                                 "Median bound (kcal/mol)", "Test molecules still needing G4(MP2) (of 2,749)", "Pair-residual MAE (kcal/mol)"])
tb = MT["GFN2-xTB"]["B0"]
notes2 = (f"Paired difference QGD-Δ − B0: {tb['diff']:+.0f} certificates, 95% graph-cluster bootstrap CI [{tb['ci95'][0]:.0f}, {tb['ci95'][1]:.0f}]; "
          f"graphs better/worse {tb['graphs_better']}/{tb['graphs_worse']}. Exact two-sided sign-flip p = {tb['p_exact']:.2g} (raw), "
          f"Holm-adjusted over five comparators p = {tb['p_holm_exact']:.3g}. Historical value (10⁴ Monte-Carlo permutations, as reported in the "
          f"historical conference-abstract draft): Holm p = {tb['p_holm_mc']:.4f}, which is the Monte-Carlo resolution floor. Frozen evaluation only (one training "
          "subsample, one CAL/TEST split); see Tables 4 and 6 for robustness. Source: results/main_results/main_results.json, results/statistics/main_tests.json.")
write(t2, "table2_main_certification", "Table 2. Main certification results (frozen evaluation, GFN2-xTB → electronic G4(MP2)).", notes2)

# ---------------- Table 3
rows = []
for m in ("Q1", "B5MF", "B5WL", "B4", "B3", "CTRL_shuffled", "CTRL_randfeat"):
    s = CT["frozen_draw"][m]
    t = s.get("Q1_minus_model")
    rows.append((NAMES[m], f"{s['n_train']:,}", s["n_cert"], s["n_wrong"], f"{s['graph_coverage']:.3f} [{s['graph_coverage_cp'][0]:.3f}, {s['graph_coverage_cp'][1]:.3f}]",
                 f"{-t['diff']:+.0f}" if t else "—", f"[{-t['ci95'][1]:.0f}, {-t['ci95'][0]:.0f}]" if t else "—",
                 fmt_p(t["p_holm_exact"]) if t else "—"))
for key, label in (("composition_bondcount_C11", "Composition/bond-count descriptors (C11, Stage-1)"), ("interaction_off_U0", "QGD with interaction off (U = 0, Stage-1)")):
    s = CT["stage1_controls"][key]
    rows.append((label, "8,000", s["n_cert"], s["n_wrong"], f"{s['graph_coverage']:.3f}", "—", "—", "—"))
t3 = pd.DataFrame(rows, columns=["Model", "Training molecules", "Certified", "Wrong", "Graph coverage [95% CP]",
                                 "Model − QGD-Δ", "95% CI (model − QGD-Δ)", "Holm p (exact)"])
cv = CT["caveats"]
notes3 = (f"Caveats (disclosed): (i) the fingerprint kernel B4 under-covers on this split (graph coverage {cv['B4_undercoverage']['graph_coverage']:.3f}, "
          f"CP upper limit {cv['B4_undercoverage']['cp95'][1]:.3f} < 0.95; mean over 200 CAL/TEST re-splits {cv['B4_undercoverage']['mean_coverage_over_200_resplits']:.3f}); "
          f"(ii) gradient boosting B3 used {cv['B3_data_budget']['n_train_B3']:,} training molecules versus {cv['B3_data_budget']['n_train_kernel_models']:,} for every kernel model "
          f"(≈{cv['B3_data_budget']['ratio']:.1f}×). Molecule-level Pearson correlation of QGD-Δ and mean-field predictions "
          f"{MR['correlation_Q1_MF']['molecule_pearson']:.2f} (2,749 molecules); pair level {MR['correlation_Q1_MF']['pair_pearson']:.2f} (1,534 pairs). "
          "U = 0 and C11 rows are single-draw Stage-1 diagnostics (no paired test recorded in this table). Source: results/controls/controls.json.")
write(t3, "table3_matched_controls", "Table 3. Matched classical controls and classical baselines (frozen evaluation).", notes3)

# ---------------- Table 4
rows = []
LBL = {"Q": "QGD-Δ (Q)", "MF": "Mean-field (MF)", "U0": "QGD, interaction off (U0)", "ND24": "No-dynamics descriptors (ND24)",
       "C11": "Composition/bond counts (C11)", "C11+Q": "C11 ⊕ Q", "C11+MF": "C11 ⊕ MF", "C11+U0": "C11 ⊕ U0"}
for rep in ("Q", "MF", "U0", "ND24", "C11", "C11+Q", "C11+MF", "C11+U0"):
    for arm, an in (("MSE", "validation-loss (MSE-CV; primary)"), ("PD", "decision-aligned (PD-CV; secondary)")):
        s = S2["representations"][rep][arm]
        gate = "fails" if s["validity_gate_recorded"] is False else "passes"
        rows.append((LBL[rep], an, f"{s['mean']:.1f} ± {s['sd']:.1f}", f"{s['min']:.0f}–{s['max']:.0f}", f"{s['n_above_B0']}/20",
                     f"{s['mean_graph_coverage']:.3f}", gate))
t4 = pd.DataFrame(rows, columns=["Representation", "Selection criterion", "Certificates mean ± SD (20 draws)", "Range",
                                 "Draws above B0 (287)", "Mean graph coverage", "Coverage gate"])
notes4 = ("20 pre-specified training draws (seeds default_rng([20261001, 1, j])), frozen CAL/TEST split, common extended grid. "
          "The decision-aligned (PD-CV) criterion changes only model selection and is applied identically to every representation: "
          "it is a pipeline-selection result, NOT evidence of a quantum-specific improvement. Under PD-CV the QGD-Δ bandwidth sits on the lower "
          f"grid edge in {100 * S2['grid_edge_rate_Q']['PD']:.0f}% of draws. Rows marked 'fails' did not meet the pre-specified coverage gate and are "
          "diagnostic only. Recorded pre-specified status: " + S2["recorded_status"]["status"] + " (evidence insufficient for a quantum-specific contribution). "
          "Source: results/stage2/stage2_summary.json.")
write(t4, "table4_stage2_repeated_draws", "Table 4. Stage-2 repeated training-draw results.", notes4)

# ---------------- Table 5
b1, b10 = FB["by_shots"]["1000"], FB["by_shots"]["10000"]
t5 = pd.DataFrame([
    ("A", "trained AND deployed on shot features", 1000, FA["n_realisations"], f"{FA['mean']:.1f} ± {FA['sd']:.1f}", f"{FA['min']}–{FA['max']}",
     f"{FA['wrong_total']} ({100 * FA['wrong_rate']:.1f}%)", f"{FA['n_below_B0']}/{FA['n_realisations']}"),
    ("B", "trained on EXACT features, deployed on shot features", 1000, b1["n_realisations"], f"{b1['mean']:.2f} ± {b1['sd']:.1f}",
     f"{b1['min']}–{b1['max']}", f"{b1['wrong_total']} ({100 * b1['wrong_rate']:.1f}%)", f"{b1['n_realisations']}/{b1['n_realisations']}"),
    ("B", "trained on EXACT features, deployed on shot features", 10000, b10["n_realisations"], f"{b10['mean']:.1f} ± {b10['sd']:.1f}",
     f"{b10['min']}–{b10['max']}", f"{b10['wrong_total']} ({100 * b10['wrong_rate']:.1f}%)", f"{b10['n_realisations']}/{b10['n_realisations']}"),
], columns=["Setup", "Protocol", "Shots per time point", "Seeded realisations", "Certificates mean ± SD", "Range",
            "Wrong certificates (pooled rate)", "Realisations below B0 (287)"])
notes5 = (f"Setups A and B answer different questions and must not be pooled. Noiseless reference: 352 certificates (both code paths). "
          f"Mean graph coverage of setup B: {b1['mean_graph_coverage']:.3f} (1,000 shots) and {b10['mean_graph_coverage']:.3f} (10,000 shots); nominal 137/144 ≈ 0.951. "
          f"The historical conference-abstract draft's single unseeded setup-A value ({FA['historical_unseeded_single_draw']}) lies inside the setup-A range; it cannot be regenerated "
          "because the original sampler seed used Python's salted str hash. Source: results/finite_shot/finite_shot_setupA.json, finite_shot_setupB.json.")
write(t5, "table5_finite_shot", "Table 5. Finite-shot results (setups A and B; setup C in Table 5c).", notes5)

# ---------------- Table 6
rows = []
for lv in ("GFN2-xTB", "PBE/SZ", "PBE/DZP", "B3LYP/TZP"):
    t = MT[lv]["B0"]; tm = MT[lv]["B5MF"]
    rows.append((lv, MR["models"]["B0"][lv]["n_cert"], MR["models"]["Q1"][lv]["n_cert"], MR["models"]["B5MF"][lv]["n_cert"],
                 f"{t['diff']:+.0f} [{t['ci95'][0]:.0f}, {t['ci95'][1]:.0f}]", fmt_p(t["p_holm_exact"]), fmt_p(t["p_holm_mc"]),
                 f"{tm['diff']:+.0f} [{tm['ci95'][0]:.0f}, {tm['ci95'][1]:.0f}]"))
t6a = pd.DataFrame(rows, columns=["Approximate level", "B0", "QGD-Δ", "Mean-field", "QGD-Δ − B0 [95% CI]", "Holm p (exact)",
                                  "Holm p (10⁴ MC, historical procedure)", "QGD-Δ − MF [95% CI]"])
rob = CT["robustness"]
rs = rob["calibration_test_resplits_200"]; ss = rob["subsample_summary"]
t6b = pd.DataFrame([
    ("7 training subsamples (frozen grid, MSE-CV; Stage 1)", f"QGD-Δ {', '.join(str(r['Q1_cert']) for r in rob['training_subsample_redraws_frozen_grid'])}",
     f"mean {ss['Q1']['mean']:.1f} ± {ss['Q1']['sd']:.1f}; above B0 in {sum(r['Q1_minus_B0'] > 0 for r in rob['training_subsample_redraws_frozen_grid'])} of 7"),
    ("Same 7 subsamples, mean-field", ", ".join(str(r["MF_cert"]) for r in rob["training_subsample_redraws_frozen_grid"]),
     f"above B0 in {sum(r['MF_minus_B0'] > 0 for r in rob['training_subsample_redraws_frozen_grid'])} of 7"),
    ("200 CAL/TEST re-splits, frozen models", f"QGD-Δ {rs['Q1']['cert_mean']:.0f} ± {rs['Q1']['cert_sd']:.0f}; B0 {rs['B0']['cert_mean']:.0f} ± {rs['B0']['cert_sd']:.0f}; "
                                              f"MF {rs['B5MF']['cert_mean']:.0f} ± {rs['B5MF']['cert_sd']:.0f}", "conditional on the frozen training subsample"),
    ("Calibration-graph bootstrap (2,000)", f"QGD-Δ − B0 mean {rob['calibration_bootstrap']['Q1-B0']['mean']:+.0f} [{rob['calibration_bootstrap']['Q1-B0']['q025']:.0f}, {rob['calibration_bootstrap']['Q1-B0']['q975']:.0f}]",
     f"QGD-Δ − MF mean {rob['calibration_bootstrap']['Q1-B5MF']['mean']:+.0f} [{rob['calibration_bootstrap']['Q1-B5MF']['q025']:.0f}, {rob['calibration_bootstrap']['Q1-B5MF']['q975']:.0f}]"),
    ("External X1 (40 graphs, 79 pairs, 10–14 heavy atoms)", ", ".join(f"{m} {EXT['X1A'][m]['GM']['n_cert']}" for m in ("B0", "Q1", "B5MF", "B5WL", "B4", "B3")),
     f"MF coverage {EXT['X1A']['B5MF']['GM']['graph_coverage']:.2f} with {EXT['X1A']['B5MF']['GM']['n_wrong']} wrong; underpowered"),
    ("External X2 (C8H8, single graph, W1-F12 reference)", ", ".join(f"{m} {EXT['X2ALL'][m]['GM']['n_cert']}/{EXT['X2ALL'][m]['GM']['n_wrong']}" for m in ("B0", "Q1", "B5MF", "B5WL", "B4", "B3")),
     "certified/wrong; single formula graph"),
    ("GFN2-xTB level identity (tblite vs MultiXC; classical S2 stage)", f"median |Δ| {XT['median_abs_diff_kcal']:.4f} kcal/mol, RMS {XT['rms_diff_kcal']:.3f}",
     f"{XT['n_molecules']:,} TRAIN-formula molecules; energies centred within formula (not a pair-gap statistic)"),
], columns=["Analysis", "Result", "Note"])
df6 = pd.concat([t6a.assign(Panel="A")], ignore_index=True)
t6a.to_csv(os.path.join(TABLES, "table6a_secondary_levels.csv"), index=False)
t6b.to_csv(os.path.join(TABLES, "table6b_robustness.csv"), index=False)
with open(os.path.join(TABLES, "table6_robustness_secondary.md"), "w") as f:
    f.write("**Table 6. Robustness and secondary energy-level analysis.**\n\n*Panel A — frozen evaluation at all four approximate levels "
            "(same Δ-models, same split).*\n\n" + t6a.to_markdown(index=False) +
            "\n\nAt B3LYP/TZP the direction reverses: QGD-Δ certifies fewer pairs than B0. The mean-field control certifies at least as many pairs "
            "as QGD-Δ at every level.\n\n*Panel B — robustness analyses.*\n\n" + t6b.to_markdown(index=False) +
            "\n\nSources: results/statistics/main_tests.json, results/main_results/main_results.json, results/controls/controls.json, "
            "results/provenance/xtb_level_check.json, analysis/QML/results/qml_external.json.\n")

# ---------------- Table 7
t7 = pd.DataFrame([
    ("QGD-Δ certified more pairs than the original certifier B0 in the frozen evaluation", "VERIFIED (frozen draw)", "352 vs 287, +65 [39, 92], exact Holm p 4.4×10⁻⁶", "single training subsample and split"),
    ("The improvement over B0 is robust to the training draw", "NOT SUPPORTED (validation-loss selection)", "257.5 ± 40.3; above B0 in 5/20 draws", "PD-CV: 382.9 ± 25.8, 20/20 — selection-rule effect, not quantum-specific"),
    ("The improvement over B0 holds at other approximate levels", "QUALIFIED", "PBE/SZ +25, PBE/DZP +52; B3LYP/TZP −24 (reversal)", "level dependent"),
    ("QGD-Δ outperforms classical baselines", "NOT SUPPORTED", "MF 358, WL 523, fingerprint 505, GB 615", "B4 under-covers; B3 has 4.3× data"),
    ("The gain is attributable to the quantum (interacting) component", "NOT SUPPORTED", "Q1 − MF = −6 (exact p 0.62); U0 418 > Q1 on the frozen draw; Stage-2 status E", "equivalence with MF not established"),
    ("QGD-Δ remains useful under finite shots", "NOT SUPPORTED",
     f"setup A {FA['mean']:.1f} ± {FA['sd']:.1f} (< 287 in {FA['n_below_B0']}/{FA['n_realisations']}); "
     f"setup B {b1['mean']:.2f} ± {b1['sd']:.1f} ({100 * b1['wrong_rate']:.1f}% wrong)", "separate setups, never pooled"),
    ("Performance benefit over classical computation, or on quantum hardware", "NOT CLAIMED", "no hardware experiment; exact classical simulation of ≤ 9 qubits (QM9)", "—"),
], columns=["Claim", "Status", "Evidence", "Qualification"])
write(t7, "table7_claim_evidence_summary", "Table 7. Claim–evidence and limitation summary.",
      "Full ledger: docs/CLAIM_EVIDENCE_MAP.md.")
print("tables written:", sorted(os.listdir(TABLES)))
