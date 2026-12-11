# 04 — Final claim–evidence map

This map has three parts: (1) the scientific claims of the manuscript, grouped as required by the brief (A–G), with
their status and qualification; (2) the trace SOURCE → SCRIPT → RESULT FILE → TABLE/FIGURE for every reported block of
numbers; (3) discrepancies between narrative files and raw records found during the evidence check, and how they were
resolved; followed by (4) the complete evidence registry (CLAIM | VALUE | SOURCE | STATUS), generated from the result
files. Registry summary: **<!-- REG_ROWS --> rows, <!-- REG_DISC --> discrepancies** between the package result files
and the original run records.

## 1. Claims and their status

| Group | Claim (as stated in the manuscript) | Status | Evidence (values) | Qualification stated in the manuscript |
|---|---|---|---|---|
| A. Improvement over the original framework | QGD-Δ certified more pairs than the original certifier B0 in the frozen evaluation | **SUPPORTED (frozen draw only)** | 352/0 vs 287/2; +65 [39, 92]; exact Holm p = 4.39 × 10⁻⁶ (historical MC Holm p = 0.0005) | one training subsample and one split; §4.1 |
| A | The improvement holds across training draws | **NOT SUPPORTED** under the primary (validation-loss) selection | 257.5 ± 40.3, 5/20 above B0; 7 redraws 262.4 ± 71.1, 2/7 above B0 | decision-aligned 382.9 ± 25.8 (20/20) is a selection-rule result; §5 |
| A | The improvement holds at other low-cost levels | **QUALIFIED** | PBE/SZ +25, PBE/DZP +52; B3LYP/TZP −24 (reversal) | level dependent; §7.1 |
| B. Classical controls | QGD-Δ certifies more pairs than classical baselines | **NOT SUPPORTED** (opposite observed) | WL 523, fingerprint 505, gradient boosting 615 | fingerprint under-covers (0.906); gradient boosting 4.3× data, untuned; baselines not re-drawn; §4.3 |
| C. Quantum-specific contribution | The gain is attributable to the quantum (interacting) component | **NOT SUPPORTED** | QGD-Δ − MF −6 [−26, 14], p = 0.622; r = 0.85 / 0.73; MF ≥ QGD-Δ at all levels; Stage-2 status E; low-data and strata: Q − MF never supported | equivalence not established; small effect in either direction not excluded; §4.2, §5, §7.3 |
| C | Removing the interaction reduces certification | **NOT SUPPORTED** | U0 418 (+66 [43, 90]) on the frozen draw; Stage 2 Q − U0 −180.25 / −46.2 | U0 coverage 0.928 frozen; fails the Stage-2 gate; §4.2 |
| D. Training-draw variability | Certification varies strongly with the training draw and the selection rule | **SUPPORTED** | SD 40.3 (validation-loss), 25.8 (decision-aligned); calibration-bootstrap SD 53.4; fixed-hp SD ratio 0.91 | §5, Table 4b |
| E. Finite shots | QGD-Δ remains useful with 1,000 shots per time | **NOT SUPPORTED** | A 242.9 ± 26.0 (10/10 < B0); B 19.15 ± 7.8, 15.1% wrong; C 11.6 ± 5.0 (30.2%) and 19.6 ± 9.7 (12.2%) | three separate setups, never pooled; §6 |
| F. Reference-method dependence | Results are defined relative to the electronic G4(MP2) reference and depend on the low-cost level | **SUPPORTED (as a disclosure)** | reference definition §3.3; B3LYP/TZP reversal | dependence on the reference method itself not assessed; §7.1 |
| G. Scope | Advantage over classical computation, or on quantum hardware | **NOT CLAIMED** | no hardware experiment; exact classical simulation of ≤ 9 qubits (14 for X1) | §8, §9 |
| G | Preregistration | **NOT CLAIMED** | protocols state pre-run writing; single squashed commit | §3.14 |

## 2. Trace of every reported block of numbers

| Manuscript location | Source data (original record) | Script (package) | Result file (package) | Table / figure |
|---|---|---|---|---|
| §3.1, §3.12, Table 1 (data set, split) | `analysis/E0/data/qm9_molecules.csv`; `analysis/STAGE1_AUDIT/results/a1_dataset_recount.json` | `reproduce_main_result.py` | `results/main_results/main_results.json` | Table 1; Fig. 2 |
| §3.4 (xTB level check) | `analysis/S2/data/qm9_xtb_tblite.csv` | `trace_xtb_level_check.py` | `results/provenance/xtb_level_check.json` | Table 6 (panel B) |
| §3.13 (selected hyper-parameters) | `analysis/QML/results/qml_results.json → meta` | `reproduce_main_result.py --refit` (QGD-Δ, MF) | `results/main_results/main_results.json → refit` | — |
| §4.1 (primary) | `analysis/QML/results/qml_results.json`; `analysis/STAGE1_AUDIT/results/a2_cert_*.npz` | `reproduce_main_result.py`; `exact_signflip_check.py` | `results/main_results/main_results.json`; `results/statistics/main_tests.json`; `results/statistics/exact_signflip.json` | Table 2; Fig. 3 |
| §4.2–4.4 (controls, ablations, alignment) | `analysis/QML/results/qml_results.json`; `qml_kernel_audit.json`; `analysis/STAGE1_AUDIT/results/a5_failure_first.json` | `reproduce_controls.py` | `results/controls/controls.json` | Table 3; Table 6 (panel B); Fig. 3 |
| §4.3 (re-split baselines) | `analysis/STAGE1_AUDIT/results/a3b_resplit.json` | `reproduce_controls.py` | `results/controls/controls.json` | Table 6 (panel B) |
| §5 (training draws) | `analysis/STAGE1_AUDIT/results/a5c_subsample_summary.json`; `analysis/STAGE2/results/s2_summary.json`, `main/d*_*.json` | `reproduce_controls.py`; `reproduce_stage2.py`; `extract_stage2_supplementary.py` | `results/controls/controls.json`; `results/stage2/stage2_summary.json`; `results/stage2/stage2_supplementary.json` | Tables 4, 4b, 6 (panel B); Fig. 4 |
| §6 setup A | `analysis/STAGE1_AUDIT/results/a4_finite_shot_repeats.json` | `reproduce_finite_shot.py` | `results/finite_shot/finite_shot_setupA.json` | Table 5; Fig. 5a |
| §6 setup B | `analysis/STAGE2/results/s2_fs1_recorded_model_shots.json` | `reproduce_finite_shot.py` | `results/finite_shot/finite_shot_setupB.json` | Table 5; Fig. 5b |
| §6 setup C | `analysis/STAGE2/results/main/d*_Q.json`, `d*_C11+Q.json`; `s2_summary.json → FS2` | `extract_stage2_supplementary.py` | `results/stage2/stage2_supplementary.json → FS2` | Table 5c; Fig. 5c |
| §6 engineering check | `analysis/STAGE2/results/s2_fs1_engineering_check.json` | `extract_stage2_supplementary.py` | `results/stage2/stage2_supplementary.json → FS1_engineering_check` | — |
| §7.1 (secondary levels) | `analysis/QML/results/qml_results.json → tests` | `reproduce_main_result.py`; `exact_signflip_check.py` | `results/statistics/main_tests.json` | Table 6 (panel A) |
| §7.2 (re-splits, bootstrap, external) | `analysis/STAGE1_AUDIT/results/a3b_resplit.json`, `a3_statistics.json`; `analysis/QML/results/qml_external.json` | `reproduce_controls.py`; `generate_tables.py` | `results/controls/controls.json` | Table 6 (panel B) |
| §7.3 (low-data, strata) | `analysis/STAGE2/results/lowdata/`; `s2_summary.json → strata` | `extract_stage2_supplementary.py` | `results/stage2/stage2_supplementary.json` | Tables 6c, 6d |
| Abstract | all of the above | `build_manuscript_package.py` (checks abstract ⊂ registry values) | — | — |

Tables are generated by `scripts/generate_tables.py` (Tables 1–7) and `scripts/generate_manuscript_supplement.py`
(Tables 4b, 5c, 6c, 6d) and embedded verbatim; figures by `scripts/generate_figures.py` (Figs. 1–4) and
`scripts/generate_manuscript_supplement.py` (Fig. 5).

## 3. Discrepancies found during the evidence check

No discrepancy was found between a package result file and the original run record (<!-- REG_DISC --> registry
discrepancies). The following differences between **historical narrative files** and the **raw records** were found. In
each case the manuscript value is the one computed from the raw counts; the choice is arithmetic, not a selection
between two recorded results, and the narrative files were left unchanged.

| Narrative statement | Location | Raw record | Value used | Note |
|---|---|---|---|---|
| setup B, 1,000 shots: "19.1 ± 7.8" | `analysis/STAGE2/STAGE2_RESULTS.md` (E5 row; FS1 table) | 383 certificates over 20 realisations (`s2_fs1_recorded_model_shots.json`) | 19.15 ± 7.8 | 19.15 is exact; "19.1" is a round-half-to-even rendering of the same number |
| setup B, 1,000 shots: "15.2 %" incorrect | `analysis/STAGE2/STAGE2_RESULTS.md` (FS1 table) | 58 incorrect of 383 pooled certificates | 15.1% (58/383 = 15.14%) | the mean of per-realisation rates would be 14.2%; neither equals 15.2%, so 15.2% is treated as a rounding error in the narrative file. The difference is 0.1 percentage point and does not change any conclusion |
| "Table 7" setup-B entry "19.1" | earlier generated Table 7 | same | 19.15 | Table 7 is now computed from the result file (`generate_tables.py`) |
| "as reported in the submitted abstract" (Table 2/5 captions) | earlier generated tables | no submitted text is stored | "historical conference-abstract draft" | wording corrected; no number changed |

Values removed from the record earlier (392; the six-draw list; the 0.002 kcal/mol "pair-gap" check; 228/321/307) do
not appear in the manuscript; this is checked automatically (registry group H and `manuscript_consistency_audit.py`).

## 4. Evidence registry

<!-- EVIDENCE_REGISTRY -->
