# QGD-Δ — Reproduction map

> Documentation / provenance audit only. Every value in this file was read from committed evidence files;
> no experiment, model fit, feature computation or statistical test was run, and no manuscript, code,
> configuration or result file was modified.

For every experiment whose numbers appear in the manuscript, this map gives
EXPERIMENT → ORIGINAL SCRIPT → RECORDED OUTPUT → PACKAGE COMMAND → PACKAGE OUTPUT → MANUSCRIPT SECTION →
TABLE/FIGURE → TRACED CLAIMS, plus the logs of the deeper re-executions already recorded in the package. Paths were
checked for existence; **no command was executed by this audit**.

> **Traceability repair (documentation only; see `../FINAL_TRACEABILITY_REPAIR_REPORT.md`).** The four pre-specified
> Stage-2 analyses that were missing from the registry are now entries E14–E17 of
> `QGD_Delta_Reproducibility/config/experiment_registry.yaml`, and the package README now cites final-manuscript section
> numbers and the correct Figure 5 generator. No command was executed and no result changed.

Source of the experiment list: `QGD_Delta_Reproducibility/config/experiment_registry.yaml` (17 entries since the repair:
E1–E13 plus E14–E17 for the four pre-specified Stage-2 analyses that were previously missing).

Status counts over 17 experiments (after the repair): VERIFIED: 13, PARTIALLY TRACEABLE: 4, NOT TRACEABLE: 0, CONFLICT: 0.
(PARTIALLY TRACEABLE: historical value, no package script that regenerates the values (stored-result provenance), or no
original recorded output to compare with (post-hoc).)

Run all commands from `QGD_Delta_Reproducibility/` after
`export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1` and `pip install -r requirements.txt`.
Step 1 (`reproduce_main_result.py`) must run before the other result scripts.

## 1. Experiment → command map

| Experiment | Registry status | Original script(s) | Recorded output | Package command | Package output | Manuscript sections | Tables/figures | Traced claims | Deeper re-execution evidence | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| E1_frozen_main | PRIMARY | `analysis/S1/scripts/s1_qm9.py`; `analysis/QML/scripts/qml_main.py`; `analysis/QML/scripts/qml_eval.py` | `analysis/QML/results/qml_results.json` | `python scripts/reproduce_main_result.py` | `results/main_results/main_results.json` | Abstract, §3.1, §3.11, §3.12, §3.13, §3.14, §4.1, §4.2, §4.3 | Figure 2a, Figure 3, Table 1, Table 2, Table 3 | D01, D02, D03TR, D03CA, D03TE, D04, D05, D06, D07, F01, F02, F03, F07, F08, F09, F10, F11, F13, M01, M03, M04, M05, K01, K02, K03, K05, K06, K07, K08, K10, F04, F05, F06, F12, M02, K04 | `--refit`: `results/provenance/reproduce_main_result_refit.log` (and `final_build_rerun_refit.log`); `--regen-features 200`: `main_results.json` → feature_regeneration | VERIFIED |
| E2_secondary_levels | PRIMARY (secondary endpoint) | `analysis/QML/scripts/qml_eval.py` | `analysis/QML/results/qml_results.json` | `python scripts/reproduce_main_result.py` | `results/statistics/main_tests.json` | Abstract, §7.1 | Table 6 | R01, R02, R03, R04, R05 | — | VERIFIED |
| E3_controls | PRIMARY (controls of the frozen evaluation) | — | `analysis/QML/results/qml_results.json`; `analysis/QML/results/qml_kernel_audit.json` | `python scripts/reproduce_controls.py` | `results/controls/controls.json` | §4.2 | Table 3 | M08, M09 | — | VERIFIED |
| E4_stage1_ablations | POST-HOC | `analysis/STAGE1_AUDIT/scripts/a5_failure_first.py` | `analysis/STAGE1_AUDIT/results/a5_failure_first.json` | `python scripts/reproduce_controls.py` | — | §4.2, §4.4 | Table 3, Table 6 | M06, M07, M10 | — | VERIFIED |
| E5_stage1_subsamples | POST-HOC | `analysis/STAGE1_AUDIT/scripts/a5b_subsample_seeds.py`; `analysis/STAGE1_AUDIT/scripts/a5c_subsample_summary.py` | `analysis/STAGE1_AUDIT/results/a5c_subsample_summary.json` | `python scripts/reproduce_controls.py` | — | §5 | Table 6 | S14 | — | VERIFIED |
| E6_resplits_and_cal_bootstrap | POST-HOC | `analysis/STAGE1_AUDIT/scripts/a3b_resplit.py`; `analysis/STAGE1_AUDIT/scripts/a3_statistics.py` | `analysis/STAGE1_AUDIT/results/a3b_resplit.json`; `analysis/STAGE1_AUDIT/results/a3_statistics.json` | `python scripts/reproduce_controls.py` | — | §4.3, §7.2 | Table 6 | K09, R06, R07 | — | VERIFIED |
| E7_stage2_20_draws | PRE-SPECIFIED | `analysis/STAGE2/scripts/s2_run.py` | `analysis/STAGE2/results/main`; `analysis/STAGE2/results/s2_summary.json` | `python scripts/reproduce_stage2.py` | `results/stage2/stage2_summary.json` | Abstract, §5 | Figure 4, Table 4, Table 4b | S13, S01, S02, S03, S04, S05, S06, S07, S08, S09, S10, S11, S12, S15 | `--rerun-draw 0`: `results/provenance/reproduce_stage2_rerun_draw0.log`, `final_build_rerun_s2.log` | VERIFIED |
| E8_finite_shot_setup_A | POST-HOC (seeded re-run of the recorded protocol) | `analysis/STAGE1_AUDIT/scripts/a4_finite_shot_repeats.py` | `analysis/STAGE1_AUDIT/results/a4_finite_shot_repeats.json` | `python scripts/reproduce_finite_shot.py` | `results/finite_shot/finite_shot_setupA.json` | Abstract, §6 | Figure 5, Figure 5a, Table 5, Tables 5, 5c | FS-A1, FS-ALL | `--rerun-a 0`: `results/provenance/reproduce_finite_shot_rerun.log`, `final_build_rerun_fs.log` | VERIFIED |
| E9_finite_shot_setup_B | PRE-SPECIFIED | `analysis/STAGE2/scripts/s2_shots_fs1.py` | `analysis/STAGE2/results/s2_fs1_recorded_model_shots.json` | `python scripts/reproduce_finite_shot.py` | `results/finite_shot/finite_shot_setupB.json` | Abstract, §6 | Figure 5, Figure 5b, Table 5, Tables 5, 5c | FS-ALL, FS-B1, FS-B2, FS-B3 | `--rerun-b 0`: `results/provenance/reproduce_finite_shot_rerun.log`, `final_build_rerun_fs.log` | VERIFIED |
| E10_finite_shot_historical | HISTORICAL (not regenerable: salted Python hash in the sampler seed) | — | `analysis/QML/results/qml_results.json` | — (no package script; recorded only) | — | §6 | Table 5 | FS-H | — | PARTIALLY TRACEABLE |
| E11_external | PRIMARY (secondary endpoint; underpowered / single graph) | — | `analysis/QML/results/qml_external.json` | `python scripts/generate_tables.py` | — | §7.2 | Table 6 | R08, R09 | — | PARTIALLY TRACEABLE (stored-result provenance documented in `DATA_PROVENANCE.md` §6; X1 heavy-atom range C-3) |
| E12_xtb_level_identity | DIAGNOSTIC (classical S2 stage; traced in the close-out audit) | — | — | `python scripts/trace_xtb_level_check.py` | `results/provenance/xtb_level_check.json` | §3.4 | Table 6 | D08 | — | PARTIALLY TRACEABLE |
| E13_exact_pvalues | POST-HOC (recomputation of a pre-specified test at full resolution) | — | — | `python scripts/exact_signflip_check.py` | `results/statistics/exact_signflip.json` | Abstract, §3.14, §4.1, §4.2, §4.3 | Figure 3, Table 2, Table 3 | F04, F05, F06, F12, M02, K04 | — | PARTIALLY TRACEABLE |
| E14_finite_shot_setup_C (FS2, setup C) | PRE-SPECIFIED (Stage-2 protocol §10); registered in the repair | `analysis/STAGE2/scripts/s2_main.py` | `analysis/STAGE2/results/main/d<NN>_Q.json`, `d<NN>_C11+Q.json` (NN = 00…19) | `python scripts/extract_stage2_supplementary.py` | `results/stage2/stage2_supplementary.json` → FS2 | §3.15, §6, Abstract | Table 5c, Figure 5c | FS-ALL, FS-C1, FS-C2, FS-C3, FS-C4 | — | VERIFIED |
| E15_stage2_instability_diagnostics | PRE-SPECIFIED (Stage-2 protocol §8); registered in the repair | `analysis/STAGE2/scripts/s2_fixhp.py`, `s2_analysis.py` | `analysis/STAGE2/results/s2_summary.json` | `python scripts/extract_stage2_supplementary.py` | `results/stage2/stage2_supplementary.json` → instability_Q | §5 | Table 4b | S13 | — | VERIFIED |
| E16_stage2_low_data | PRE-SPECIFIED (Stage-2 protocol §7.7); registered in the repair | `analysis/STAGE2/scripts/s2_lowdata.py` | `analysis/STAGE2/results/lowdata/` | `python scripts/extract_stage2_supplementary.py` | `results/stage2/stage2_supplementary.json` | §7.3 | Table 6c | R10, R11, R12 | — | VERIFIED |
| E17_stage2_molecular_strata | PRE-SPECIFIED (Stage-2 protocol §7.8); registered in the repair | `analysis/STAGE2/scripts/s2_analysis.py` | `analysis/STAGE2/results/main/d<NN>_<rep>.npz` | `python scripts/extract_stage2_supplementary.py` | `results/stage2/stage2_supplementary.json` | §7.3 | Table 6d | R13 | — | VERIFIED |

## 2. Execution order as documented in the package README

The 'Script exists' and 'Outputs exist' columns were checked by the audit. The 'Manuscript items' column is copied from
the README as corrected in the traceability repair; its section numbers now refer to the final manuscript (former gap
G-09, resolved; before/after comparison in `TRACEABILITY_CONFLICTS.md` §5.1).

| Step | Command | Script exists | Outputs (README) | Outputs exist | Manuscript items (README, final-manuscript numbering) |
|---|---|---|---|---|---|
| 0 | `python scripts/make_data_manifest.py --verify` | yes | console | n/a (pattern / console) | data integrity |
| 1 | `python scripts/reproduce_main_result.py` | yes | `results/main_results/main_results.json`, `test_edge_certificates.csv`, `results/statistics/main_tests.json` | yes | Tables 2, 3, 6a; Fig. 3; §4.1, §4.2, §4.3, §7.1 |
| 2 | `python scripts/reproduce_controls.py` | yes | `results/controls/controls.json` | yes | Tables 3, 6b; §4.2, §4.3, §4.4, §5 (Stage-1 redraws), §7.2 |
| 3 | `python scripts/reproduce_stage2.py` | yes | `results/stage2/stage2_summary.json` | yes | Table 4; Fig. 4; §5 |
| 4 | `python scripts/reproduce_finite_shot.py` | yes | `results/finite_shot/finite_shot_setupA.json`, `finite_shot_setupB.json` | yes | Table 5 (setups A and B); §3.15, §6 (Figure 5 of the final manuscript: step 13) |
| 5 | `python scripts/exact_signflip_check.py` | yes | `results/statistics/exact_signflip.json` | yes | p-value provenance (§3.14, §4.1) |
| 6 | `python scripts/trace_xtb_level_check.py` | yes | `results/provenance/xtb_level_check.json` | yes | §3.4 (0.0016 kcal/mol check) |
| 7 | `python scripts/generate_tables.py` | yes | `tables/table1…table7` (.md, .csv) | n/a (pattern / console) | Tables 1–7 |
| 8 | `python scripts/generate_figures.py` | yes | `figures/fig1…fig4`, `fig5_finite_shot` (.png, .pdf) | n/a (pattern / console) | Figures 1–4; `fig5_finite_shot` (two panels, setups A and B) is **not** used in the final manuscript, whose Figure 5 comes from step 13 |
| 9 | `python -m pytest -p no:cacheprovider tests` | yes | console (`results/provenance/pytest.log`) | yes | 42 tests |
| (opt.) | `python scripts/verify_references.py` | yes | `results/references/` | yes | reference check |
| 10 | `python scripts/build_final_documents.py` | yes | `../QGD_Delta_Final/01…11` (+ `.docx`) | n/a (pattern / console) | manuscript assembly (tables injected, references numbered from the verification file) |
| 11 | `python scripts/consistency_audit.py` | yes | `results/provenance/consistency_audit.json` | yes | final claim/number/wording audit (65 checks) |
| 12 | `python scripts/extract_stage2_supplementary.py` | yes | `results/stage2/stage2_supplementary.json` | yes | setup C, low-data, strata, instability (§5 and Table 4b; §6 and Table 5c; §7.3 and Tables 6c, 6d) |
| 13 | `python scripts/generate_manuscript_supplement.py` | yes | `tables/table4b…6d` (.md, .csv), `figures/fig5_finite_shot_three_setups` | yes | Tables 4b, 5c, 6c, 6d; Figure 5 (`fig5_finite_shot_three_setups`, setups A, B and C) |
| 14 | `python scripts/build_evidence_registry.py` | yes | `results/provenance/evidence_registry.{json,md}` | n/a (pattern / console) | CLAIM / VALUE / SOURCE / STATUS for every reported number; exits 1 on any discrepancy |
| 15 | `python scripts/build_manuscript_package.py` | yes | `../QGD_Delta_Manuscript/01…07` (+ `.docx`) | n/a (pattern / console) | **final manuscript package**; refuses to run on registry discrepancies |
| 16 | `python scripts/manuscript_consistency_audit.py` | yes | `results/provenance/manuscript_consistency_audit.{json,md}` | n/a (pattern / console) | final manuscript audit (numbers, tables, figures, setups, p-values, terminology, claim-discipline scan) |

## 3. Seeds (from `config/seeds.yaml`, compared with the code constants in METHOD_TO_CODE_MAP.md)

| Use | Seed |
|---|---|
| Formula-level split | 20260928 |
| Δ-training subsample (8,000) | 20260929 |
| Monte-Carlo sign-flip test and bootstrap | 20261028 (QSEED + 99) |
| Stage-1 high-resolution tests | 12345 |
| Stage-1 calibration bootstrap | 777 |
| Stage-2 training draws | `default_rng([20261001, 1, j])`, j = 0…19 |
| Setup A | `default_rng([20260929, molecule_index, 7000 + rep, shots])`, rep = 0…9 |
| Setup B | `default_rng([20261001, 3, shots, rep, molecule_index])` |
| Setup C | `default_rng([20261001, 3, 1000, 1000 + j, molecule_index])` — recorded per draw as `shot_seed`; in `seeds.yaml` since the repair (finite_shot.setup_C_stage2_draw_models_deployed_on_shots) |
| Stage-2 low-data subsets | `default_rng([20261001, 2, j])` permutation, nested n = 800 / 2,000 / 4,000 (`seeds.yaml` → stage2_lowdata_subsets, added in the repair) |
| Stage-2 calibration bootstrap (D3) | `default_rng([20261001, 4, j])`, 500 resamples (`seeds.yaml` → stage2_calibration_bootstrap, added in the repair) |
| Historical 246 | salted `hash()` — not reproducible |

## 4. Claim → command (Part A statements)

Each Part-A statement is regenerated or re-derived by the script named in its chain (see `PAPER_TO_CODE_TRACEABILITY.md`):

| Script | Claims |
|---|---|
| `QGD_Delta_Reproducibility/scripts/exact_signflip_check.py` | F04, F05, M02, K04 |
| `QGD_Delta_Reproducibility/scripts/extract_stage2_supplementary.py` | S13, FS-B3, FS-C1, FS-C2, FS-C3, FS-C4, R10, R11, R12, R13 |
| `QGD_Delta_Reproducibility/scripts/generate_tables.py` | R08, R09 |
| `QGD_Delta_Reproducibility/scripts/reproduce_controls.py` | M06, M07, M09, M10, K05, K06, K07, S14, R06, R07 |
| `QGD_Delta_Reproducibility/scripts/reproduce_finite_shot.py` | FS-A1, FS-H, FS-B1, FS-B2, FS-ALL |
| `QGD_Delta_Reproducibility/scripts/reproduce_main_result.py` | D01, D03TR, D03CA, D03TE, D04, D05, D06, D07, F01, F02, F03, F06, F07, F08, F09, F10, F11, F13, M01, M03, M04, M05, M08, K01, K02, K03, K08, K10, R01, R02, R03, R04, R05 |
| `QGD_Delta_Reproducibility/scripts/reproduce_stage2.py` | S01, S02, S03, S04, S05, S06, S07, S08, S09, S10, S11, S12, S15 |
| `QGD_Delta_Reproducibility/scripts/trace_xtb_level_check.py` | D08 |
| `analysis/STAGE1_AUDIT/scripts/a1_dataset_recount.py` | D02 |
| `analysis/STAGE1_AUDIT/scripts/a3_statistics.py` | F12 |
| `analysis/STAGE1_AUDIT/scripts/a3b_resplit.py` | K09 |
