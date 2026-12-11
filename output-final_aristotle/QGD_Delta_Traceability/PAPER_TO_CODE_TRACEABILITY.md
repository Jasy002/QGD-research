# QGD-Δ — Paper → code traceability map

> Documentation / provenance audit only. Every value in this file was read from committed evidence files;
> no experiment, model fit, feature computation or statistical test was run, and no manuscript, code,
> configuration or result file was modified.

Final manuscript: `QGD_Delta_Manuscript/01_FINAL_MANUSCRIPT.md`. Reproducibility package: `QGD_Delta_Reproducibility/`.

This map has two parts.

* **Part A** — 81 printed manuscript statements carrying a number or an experimentally specific result. For each
  one, the audit reads the printed string from the manuscript section, recomputes the same string from the package
  result file, from the original run record and (where possible) from committed per-item records (certificate rows,
  per-draw files, per-realisation records). It also resolves every cited script, function, configuration constant and
  experiment definition against the committed files. Status counts (after the second repair): VERIFIED: 75,
  PARTIALLY TRACEABLE: 6, NOT TRACEABLE: 0, CONFLICT: 0 (R08's heavy-atom range, C-3, was corrected).
* **Part B** — all 134 rows of the package evidence registry
  (`QGD_Delta_Reproducibility/results/provenance/evidence_registry.json`), re-checked independently. For each row the
  audit confirms that the source file exists, that the recorded value is present in that file, that the original value
  agrees, and that the script exists. Status counts: VERIFIED: 105, PARTIALLY TRACEABLE: 29, NOT TRACEABLE: 0, CONFLICT: 0.

Status rule: **VERIFIED** only if every link (manuscript → table/figure → result file → script → function → input →
configuration → experiment definition) resolves without guessing and every independent read-back gives the printed
value. **PARTIALLY TRACEABLE** means the value is correct but one link is weaker: a single recorded source, a
self-comparison, a post-hoc re-derivation, a historical value, or a cross-reference that points to the wrong
location. **CONFLICT** means some read-back disagrees with the printed value. **NOT TRACEABLE** means no evidence file
was found. In Part A no statement is NOT TRACEABLE. No statement is CONFLICT. R08 was CONFLICT after the first repair
(printed X1 heavy-atom range "8–14" vs 10–14 in the stored X1 molecule file; C-3); the second repair corrected the
manuscript, Table 6 and registry E11 to "10–14". The former
methods-text conflicts C-1 (isomer definition) and C-2 (finite-shot calibration features) were repaired in the
manuscript wording (`METHOD_TO_CODE_MAP.md`, `TRACEABILITY_CONFLICTS.md`).

> **Traceability repair (documentation only; see `../FINAL_TRACEABILITY_REPAIR_REPORT.md`).** Changes in this file:
> experiment-definition links of FS-C1…FS-C4, FS-ALL, S13 and R10…R13 now cite the new registry entries E14–E17; the
> configuration line numbers were updated for the inserted registry lines; R08 and R09 now document stored-result
> provenance (`DATA_PROVENANCE.md` §6); R08 was CONFLICT for the heavy-atom range only (C-3; corrected to "10–14" in the second repair); F12 and the K09 WL row are
> labelled stored-result provenance. No printed value and no Part-B registry value was changed.

Function locations are given as `file:line` and were resolved when this file was generated. Configuration and
experiment-definition links are listed per claim in the chain details below the tables.

## Part A — manuscript statements


### A. Data set and split

| ID | Manuscript Section | Claim | Value | Evidence Source | Script | Function | Input | Output | Table/Figure | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| D01 | §3.1 | Molecules after the MultiXC-QM9 / QM9-G4(MP2) inner join (none dropped) | 133,055 molecules | registry: "Molecules after the join (none dropped)" [VERIFIED]; original record: `analysis/STAGE1_AUDIT/results/a1_dataset_recount.json` → n_molecules | QGD_Delta_Reproducibility/scripts/reproduce_main_result.py | `QGD_Delta_Reproducibility/src/preprocessing.py:14`; `analysis/S1/scripts/s1_qm9.py:43`; `analysis/S1/scripts/s1_qm9.py:69`; `analysis/QML/scripts/qml_common.py:23`; `analysis/QML/scripts/frozen_b0.py:13`; `analysis/E0/scripts/prep_qm9.py:20` | analysis/E0/data/qm9_molecules.csv | `QGD_Delta_Reproducibility/results/main_results/main_results.json` → dataset.{TRAIN,CAL,TEST}.n_molecules (sum) | Table 1 | VERIFIED |
| D02 | §3.1 | Heavy-atom range of the QM9 molecules | 1–9 heavy atoms | no registry row; traced directly | analysis/STAGE1_AUDIT/scripts/a1_dataset_recount.py | `analysis/STAGE1_AUDIT/scripts/a1_dataset_recount.py` | analysis/E0/data/qm9_molecules.csv | `analysis/STAGE1_AUDIT/results/a1_dataset_recount.json` → heavy_atoms.{min,max} | Table 1 | VERIFIED |
| D03TR | §3.12 | TRAIN formulas / molecules of the seeded formula-level split (seed 20260928) | 127 formulas / 34,610 molecules (TRAIN) | registry: "TRAIN formulas / molecules" [VERIFIED]; original record: `analysis/STAGE1_AUDIT/results/a1_dataset_recount.json` → portions.TRAIN.{formulas,molecules} | QGD_Delta_Reproducibility/scripts/reproduce_main_result.py | `QGD_Delta_Reproducibility/src/preprocessing.py:14`; `analysis/S1/scripts/s1_qm9.py:43`; `analysis/S1/scripts/s1_qm9.py:69`; `analysis/QML/scripts/qml_common.py:23`; `analysis/QML/scripts/frozen_b0.py:13` | analysis/E0/data/qm9_molecules.csv | `QGD_Delta_Reproducibility/results/main_results/main_results.json` → dataset.TRAIN.n_formulas, n_molecules | Table 1; Figure 2a | VERIFIED |
| D03CA | §3.12 | CAL formulas / molecules of the seeded formula-level split (seed 20260928) | 219 / 52,532 (CAL) | registry: "CAL formulas / molecules" [VERIFIED]; original record: `analysis/STAGE1_AUDIT/results/a1_dataset_recount.json` → portions.CAL.{formulas,molecules} | QGD_Delta_Reproducibility/scripts/reproduce_main_result.py | `QGD_Delta_Reproducibility/src/preprocessing.py:14`; `analysis/S1/scripts/s1_qm9.py:43`; `analysis/S1/scripts/s1_qm9.py:69`; `analysis/QML/scripts/qml_common.py:23`; `analysis/QML/scripts/frozen_b0.py:13` | analysis/E0/data/qm9_molecules.csv | `QGD_Delta_Reproducibility/results/main_results/main_results.json` → dataset.CAL.n_formulas, n_molecules | Table 1; Figure 2a | VERIFIED |
| D03TE | §3.12 | TEST formulas / molecules of the seeded formula-level split (seed 20260928) | 271 / 45,913 (TEST) | registry: "TEST formulas / molecules" [VERIFIED]; original record: `analysis/STAGE1_AUDIT/results/a1_dataset_recount.json` → portions.TEST.{formulas,molecules} | QGD_Delta_Reproducibility/scripts/reproduce_main_result.py | `QGD_Delta_Reproducibility/src/preprocessing.py:14`; `analysis/S1/scripts/s1_qm9.py:43`; `analysis/S1/scripts/s1_qm9.py:69`; `analysis/QML/scripts/qml_common.py:23`; `analysis/QML/scripts/frozen_b0.py:13` | analysis/E0/data/qm9_molecules.csv | `QGD_Delta_Reproducibility/results/main_results/main_results.json` → dataset.TEST.n_formulas, n_molecules | Table 1; Figure 2a | VERIFIED |
| D04 | §3.12 | CAL certification graphs and pairs | 143 CAL graphs (1,197 pairs) | registry: "CAL graphs / pairs" [VERIFIED]; original record: `analysis/STAGE1_AUDIT/results/a1_dataset_recount.json` → P1_CAL.{graphs,pairs} | QGD_Delta_Reproducibility/scripts/reproduce_main_result.py | `QGD_Delta_Reproducibility/src/preprocessing.py:14`; `analysis/S1/scripts/s1_qm9.py:43`; `analysis/S1/scripts/s1_qm9.py:69`; `analysis/QML/scripts/qml_common.py:23`; `analysis/QML/scripts/frozen_b0.py:13` | analysis/E0/data/qm9_molecules.csv | `QGD_Delta_Reproducibility/results/main_results/main_results.json` → dataset.CAL.n_p1_graphs, n_p1_edges | Table 1; Figure 2a | VERIFIED |
| D05 | §3.12 | TEST graphs, pairs and distinct molecules | 181 TEST graphs (1,534 pairs over 2,749 distinct molecules) | registry: "TEST graphs / pairs / molecules" [VERIFIED]; original record: `analysis/STAGE1_AUDIT/results/a1_dataset_recount.json` → P1_TEST.{graphs,pairs,unique_molecules}; independent recount: recount of results/main_results/test_edge_certificates.csv (model Q1) | QGD_Delta_Reproducibility/scripts/reproduce_main_result.py | `QGD_Delta_Reproducibility/src/preprocessing.py:14`; `analysis/S1/scripts/s1_qm9.py:43`; `analysis/S1/scripts/s1_qm9.py:69`; `analysis/QML/scripts/qml_common.py:23`; `analysis/QML/scripts/frozen_b0.py:13` | analysis/E0/data/qm9_molecules.csv | `QGD_Delta_Reproducibility/results/main_results/main_results.json` → dataset.TEST.n_p1_graphs, n_p1_edges, n_p1_molecules | Table 1; Figure 2a | VERIFIED |
| D06 | Abstract | Abstract: size of the held-out test split | 181 formula groups and 1,534 isomer pairs | registry: "TEST graphs / pairs / molecules" [VERIFIED]; original record: `analysis/STAGE1_AUDIT/results/a1_dataset_recount.json` → P1_TEST | QGD_Delta_Reproducibility/scripts/reproduce_main_result.py | `QGD_Delta_Reproducibility/src/preprocessing.py:14`; `analysis/S1/scripts/s1_qm9.py:43`; `analysis/S1/scripts/s1_qm9.py:69`; `analysis/QML/scripts/qml_common.py:23`; `analysis/QML/scripts/frozen_b0.py:13` | analysis/E0/data/qm9_molecules.csv | `QGD_Delta_Reproducibility/results/main_results/main_results.json` → dataset.TEST.n_p1_graphs, n_p1_edges | Table 1 | VERIFIED |
| D07 | §3.12 | TRAIN pairs used only for the scale model and PD-CV | 742 TRAIN pairs in 88 graphs | registry: "TRAIN pairs / graphs used for the scale model and PD-CV" [RECOMPUTED] | QGD_Delta_Reproducibility/scripts/reproduce_main_result.py | `QGD_Delta_Reproducibility/src/preprocessing.py:14`; `analysis/S1/scripts/s1_qm9.py:43`; `analysis/S1/scripts/s1_qm9.py:69`; `analysis/QML/scripts/qml_common.py:23`; `analysis/QML/scripts/frozen_b0.py:13` | analysis/E0/data/qm9_molecules.csv | `QGD_Delta_Reproducibility/results/main_results/main_results.json` → dataset.TRAIN.n_p1_edges, n_p1_graphs | Table 1 | VERIFIED |
| D08 | §3.4 | GFN2-xTB level-identity check (tblite vs MultiXC, within-formula centred, per molecule) | 34,593 TRAIN-formula molecules. After centring the energies within each formula, the median absolute per-molecule difference is 0.0016 kcal/mol (RMS 0.021 kcal/mol) | registry: "GFN2-xTB level check: median \|Δ\| per molecule, within-formula centred (classical S2 analysis)" [RECOMPUTED] | QGD_Delta_Reproducibility/scripts/trace_xtb_level_check.py | `QGD_Delta_Reproducibility/scripts/trace_xtb_level_check.py:37`; `analysis/S2/scripts/s2_xtb_qm9.py:17` | analysis/E0/data/qm9_molecules.csv; analysis/S2/data/qm9_xtb_tblite.csv | `QGD_Delta_Reproducibility/results/provenance/xtb_level_check.json` → n_molecules; median_abs_diff_kcal; rms_diff_kcal | Table 6 (panel B) | PARTIALLY TRACEABLE |

### B. Primary frozen evaluation (B0 vs QGD-Δ)

| ID | Manuscript Section | Claim | Value | Evidence Source | Script | Function | Input | Output | Table/Figure | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| F01 | Abstract | B0 (original certification framework): certified / incorrect | B0 certified 287 pairs (2 incorrect) | registry: "B0 (original certifier): certified / incorrect (GFN2-xTB)" [VERIFIED]; original record: `analysis/QML/results/qml_results.json` → models.B0.GFN2-xTB.GM.{n_cert,n_wrong}; independent recount: recount of test_edge_certificates.csv (model B0) | QGD_Delta_Reproducibility/scripts/reproduce_main_result.py | `QGD_Delta_Reproducibility/src/certification.py:27`; `analysis/S1/scripts/s1_qm9.py:184`; `analysis/S1/scripts/s1_qm9.py:172`; `analysis/QML/scripts/qml_eval.py:34`; `QGD_Delta_Reproducibility/src/data_loading.py:33` | analysis/E0/data/qm9_molecules.csv; analysis/QML/data/preds_<model>.npz (stored per-molecule Δ-predictions); analysis/QML/data/features_ideal.npz (index U) | `QGD_Delta_Reproducibility/results/main_results/main_results.json` → models.B0.GFN2-xTB.{n_cert,n_wrong} | Table 2; Figure 3 | VERIFIED |
| F02 | Abstract | QGD-Δ: certified / incorrect | QGD-Δ 352 (0 incorrect) | registry: "QGD-Δ: certified / incorrect (GFN2-xTB)" [VERIFIED]; original record: `analysis/QML/results/qml_results.json` → models.Q1.GFN2-xTB.GM; independent recount: recount of test_edge_certificates.csv (model Q1) | QGD_Delta_Reproducibility/scripts/reproduce_main_result.py | `QGD_Delta_Reproducibility/src/certification.py:27`; `analysis/S1/scripts/s1_qm9.py:184`; `analysis/S1/scripts/s1_qm9.py:172`; `analysis/QML/scripts/qml_eval.py:34`; `QGD_Delta_Reproducibility/src/data_loading.py:33`; `analysis/QML/scripts/qml_main.py:33`; `analysis/QML/scripts/krr.py:54`; `analysis/QML/scripts/krr.py:41`; `analysis/QML/scripts/krr.py:10`; `analysis/QML/scripts/qgd.py:147` | analysis/E0/data/qm9_molecules.csv; analysis/QML/data/preds_<model>.npz (stored per-molecule Δ-predictions); analysis/QML/data/features_ideal.npz (index U) | `QGD_Delta_Reproducibility/results/main_results/main_results.json` → models.Q1.GFN2-xTB.{n_cert,n_wrong} | Table 2; Figure 3 | VERIFIED |
| F03 | Abstract | QGD-Δ − B0 certificate difference and graph-cluster bootstrap CI | +65 certificates (95% graph-cluster bootstrap CI [39, 92] | registry: "QGD-Δ − B0: difference and 95% graph-cluster bootstrap CI" [VERIFIED]; original record: `analysis/QML/results/qml_results.json` → tests.GFN2-xTB.B0.{diff,ci95}; independent recount: difference recounted from test_edge_certificates.csv (CI not recountable without resampling) | QGD_Delta_Reproducibility/scripts/reproduce_main_result.py | `QGD_Delta_Reproducibility/src/statistics.py:24`; `analysis/QML/scripts/qml_eval.py:61`; `QGD_Delta_Reproducibility/src/statistics.py:53` | per-edge certificate vectors from frozen_assess (Q1, B0) | `QGD_Delta_Reproducibility/results/statistics/main_tests.json` → tests.GFN2-xTB.B0.{diff,ci95} | Table 2; Figure 3 | VERIFIED |
| F04 | Abstract | QGD-Δ − B0 exact sign-flip test, Holm-adjusted p | Holm-adjusted p = 4.39 × 10⁻⁶ | registry: "QGD-Δ − B0: exact sign-flip p (raw / Holm over 5 comparators)" [RECOMPUTED]; original record: `QGD_Delta_Reproducibility/results/statistics/main_tests.json` → tests.GFN2-xTB.B0.p_holm_exact (second package derivation, frozen-layer certificates); independent recount: blueprint recomputation analysis/QGD_FINAL_PAPER_BLUEPRINT/results/exact_signflip_check.json | QGD_Delta_Reproducibility/scripts/exact_signflip_check.py | `QGD_Delta_Reproducibility/src/statistics.py:37`; `QGD_Delta_Reproducibility/src/statistics.py:53`; `QGD_Delta_Reproducibility/src/statistics.py:20`; `QGD_Delta_Reproducibility/scripts/exact_signflip_check.py` | analysis/STAGE1_AUDIT/results/a2_cert_<model>.npz | `QGD_Delta_Reproducibility/results/statistics/exact_signflip.json` → tests.B0.p_exact_holm | Table 2; Figure 3 | VERIFIED |
| F05 | §4.1 | QGD-Δ − B0 exact raw p and Holm-adjusted p | exact raw p = 2.2 × 10⁻⁶, Holm-adjusted p = 4.39 × 10⁻⁶ | registry: "QGD-Δ − B0: exact sign-flip p (raw / Holm over 5 comparators)" [RECOMPUTED]; original record: `QGD_Delta_Reproducibility/results/statistics/main_tests.json` → tests.GFN2-xTB.B0.{p_exact,p_holm_exact} | QGD_Delta_Reproducibility/scripts/exact_signflip_check.py | `QGD_Delta_Reproducibility/src/statistics.py:37`; `QGD_Delta_Reproducibility/src/statistics.py:53`; `QGD_Delta_Reproducibility/src/statistics.py:20` | analysis/STAGE1_AUDIT/results/a2_cert_<model>.npz | `QGD_Delta_Reproducibility/results/statistics/exact_signflip.json` → tests.B0.{p_exact,p_exact_holm} | Table 2 | VERIFIED |
| F06 | §4.1 | Historical Monte-Carlo Holm p (10⁴ permutations; resolution floor) | historical Monte-Carlo Holm p = 0.0005 | registry: "QGD-Δ − B0: historical Holm p (10⁴ Monte-Carlo permutations; resolution floor)" [VERIFIED]; original record: `analysis/QML/results/qml_results.json` → tests.GFN2-xTB.B0.p_holm | QGD_Delta_Reproducibility/scripts/reproduce_main_result.py | `QGD_Delta_Reproducibility/src/statistics.py:24`; `analysis/QML/scripts/qml_eval.py:61`; `QGD_Delta_Reproducibility/src/statistics.py:53` | per-edge certificate vectors (Q1, B0) | `QGD_Delta_Reproducibility/results/statistics/main_tests.json` → tests.GFN2-xTB.B0.p_holm_mc | Table 2 | VERIFIED |
| F07 | §4.1 | Formula graphs with more / fewer QGD-Δ certificates than B0 | more certificates in 67 graphs, fewer in 23 | registry: "QGD-Δ − B0: graphs better / worse" [VERIFIED]; original record: `analysis/QML/results/qml_results.json` → tests.GFN2-xTB.B0.{graphs_better,graphs_worse}; independent recount: recount of test_edge_certificates.csv | QGD_Delta_Reproducibility/scripts/reproduce_main_result.py | `QGD_Delta_Reproducibility/src/statistics.py:24`; `analysis/QML/scripts/qml_eval.py:61`; `QGD_Delta_Reproducibility/src/statistics.py:53` | per-edge certificate vectors (Q1, B0) | `QGD_Delta_Reproducibility/results/statistics/main_tests.json` → tests.GFN2-xTB.B0.{graphs_better,graphs_worse} | Table 2 | VERIFIED |
| F08 | §4.1 | Graph coverage, B0 and QGD-Δ | Graph coverage was 0.934 for B0 and 0.961 for QGD-Δ | registry: "B0 (original certifier): graph coverage" [VERIFIED]; original record: `analysis/QML/results/qml_results.json` → models.{B0,Q1}.GFN2-xTB.GM.graph_coverage; independent recount: recount of test_edge_certificates.csv | QGD_Delta_Reproducibility/scripts/reproduce_main_result.py | `QGD_Delta_Reproducibility/src/certification.py:27`; `analysis/S1/scripts/s1_qm9.py:184`; `analysis/S1/scripts/s1_qm9.py:172`; `analysis/QML/scripts/qml_eval.py:34`; `QGD_Delta_Reproducibility/src/data_loading.py:33` | analysis/E0/data/qm9_molecules.csv; analysis/QML/data/preds_<model>.npz (stored per-molecule Δ-predictions); analysis/QML/data/features_ideal.npz (index U) | `QGD_Delta_Reproducibility/results/main_results/main_results.json` → models.{B0,Q1}.GFN2-xTB.graph_coverage | Table 2 | VERIFIED |
| F09 | §4.1 | TEST molecules still requiring a reference calculation | fell from 2,256 to 2,155 of 2,749 | registry: "B0 → QGD-Δ: TEST reference molecules still needed" [VERIFIED]; original record: `analysis/QML/results/qml_results.json` → models.{B0,Q1}.GFN2-xTB.GM.reference_molecules_needed; independent recount: recount of test_edge_certificates.csv | QGD_Delta_Reproducibility/scripts/reproduce_main_result.py | `QGD_Delta_Reproducibility/src/certification.py:27`; `analysis/S1/scripts/s1_qm9.py:184`; `analysis/S1/scripts/s1_qm9.py:172`; `analysis/QML/scripts/qml_eval.py:34`; `QGD_Delta_Reproducibility/src/data_loading.py:33` | analysis/E0/data/qm9_molecules.csv; analysis/QML/data/preds_<model>.npz (stored per-molecule Δ-predictions); analysis/QML/data/features_ideal.npz (index U) | `QGD_Delta_Reproducibility/results/main_results/main_results.json` → models.{B0,Q1}.GFN2-xTB.reference_molecules_needed / _total | Table 2 | VERIFIED |
| F10 | §4.1 | Pair-residual MAE, B0 → QGD-Δ | pair-residual MAE from 3.39 to 2.72 kcal/mol | original record: `analysis/QML/results/qml_results.json` → models.{B0,Q1}.GFN2-xTB.pred.mae_pair_residual; independent recount: recount \|dhat − dref\| from test_edge_certificates.csv | QGD_Delta_Reproducibility/scripts/reproduce_main_result.py | `QGD_Delta_Reproducibility/src/certification.py:27`; `analysis/S1/scripts/s1_qm9.py:184`; `analysis/S1/scripts/s1_qm9.py:172`; `analysis/QML/scripts/qml_eval.py:34`; `QGD_Delta_Reproducibility/src/data_loading.py:33` | analysis/E0/data/qm9_molecules.csv; analysis/QML/data/preds_<model>.npz (stored per-molecule Δ-predictions); analysis/QML/data/features_ideal.npz (index U) | `QGD_Delta_Reproducibility/results/main_results/main_results.json` → models.{B0,Q1}.GFN2-xTB.mae_pair_residual | Table 2 | VERIFIED |
| F11 | §4.1 | Median calibrated bound, B0 → QGD-Δ | median bound rose from 10.56 to 11.49 kcal/mol | registry: "B0 → QGD-Δ: median bound (kcal/mol)" [VERIFIED]; original record: `analysis/QML/results/qml_results.json` → models.{B0,Q1}.GFN2-xTB.GM.median_bound_kcal; independent recount: recount of test_edge_certificates.csv | QGD_Delta_Reproducibility/scripts/reproduce_main_result.py | `QGD_Delta_Reproducibility/src/certification.py:27`; `analysis/S1/scripts/s1_qm9.py:184`; `analysis/S1/scripts/s1_qm9.py:172`; `analysis/QML/scripts/qml_eval.py:34`; `QGD_Delta_Reproducibility/src/data_loading.py:33` | analysis/E0/data/qm9_molecules.csv; analysis/QML/data/preds_<model>.npz (stored per-molecule Δ-predictions); analysis/QML/data/features_ideal.npz (index U) | `QGD_Delta_Reproducibility/results/main_results/main_results.json` → models.{B0,Q1}.GFN2-xTB.median_bound_kcal | Table 2 | VERIFIED |
| F12 | §3.14 | 0 vs 2 incorrect certificates: exact binomial p (descriptive) | exact binomial p = 0.5 | registry: "0 vs 2 incorrect certificates: exact binomial p (descriptive only)" [VERIFIED] | analysis/STAGE1_AUDIT/scripts/a3_statistics.py | `analysis/STAGE1_AUDIT/scripts/a3_statistics.py:100` | analysis/STAGE1_AUDIT/results/a2_cert_<model>.npz | `analysis/STAGE1_AUDIT/results/a3_statistics.json` → wrong_certificates.exact_binomial_p_2_vs_0 | — | PARTIALLY TRACEABLE (STORED-RESULT PROVENANCE) |
| F13 | §3.11 | Conformal rank and number of CAL graphs | 137th smallest score of the n = 143 CAL graphs | no registry row; traced directly | QGD_Delta_Reproducibility/scripts/reproduce_main_result.py | `QGD_Delta_Reproducibility/src/certification.py:27`; `analysis/S1/scripts/s1_qm9.py:184`; `analysis/S1/scripts/s1_qm9.py:172`; `analysis/QML/scripts/qml_eval.py:34`; `QGD_Delta_Reproducibility/src/data_loading.py:33`; `analysis/E1/scripts/e1_common.py:17`; `analysis/E1/scripts/e1_common.py:22` | analysis/E0/data/qm9_molecules.csv; analysis/QML/data/preds_<model>.npz (stored per-molecule Δ-predictions); analysis/QML/data/features_ideal.npz (index U) | `QGD_Delta_Reproducibility/results/main_results/main_results.json` → models.Q1.GFN2-xTB.{conformal_rank,n_cal_graphs} | Table 1 | VERIFIED |

### C. Matched mean-field and quantum-attribution controls

| ID | Manuscript Section | Claim | Value | Evidence Source | Script | Function | Input | Output | Table/Figure | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| M01 | Abstract | Mean-field control: certificates, QGD-Δ − MF difference, CI and exact Holm p | certified 358 pairs (QGD-Δ - mean-field -6, 95% CI [-26, 14], p = 0.622) | registry: "QGD-Δ − MF: difference, CI, exact Holm p" [VERIFIED]; original record: `analysis/QML/results/qml_results.json` → models.B5MF.GM.n_cert; tests.GFN2-xTB.B5MF.{diff,ci95}; (p: a3_statistics 10⁶-permutation estimate); independent recount: recount of test_edge_certificates.csv (counts and difference) | QGD_Delta_Reproducibility/scripts/reproduce_main_result.py; QGD_Delta_Reproducibility/scripts/exact_signflip_check.py | `QGD_Delta_Reproducibility/src/certification.py:27`; `analysis/S1/scripts/s1_qm9.py:184`; `analysis/S1/scripts/s1_qm9.py:172`; `analysis/QML/scripts/qml_eval.py:34`; `QGD_Delta_Reproducibility/src/data_loading.py:33`; `QGD_Delta_Reproducibility/src/statistics.py:24`; `analysis/QML/scripts/qml_eval.py:61`; `QGD_Delta_Reproducibility/src/statistics.py:53`; `QGD_Delta_Reproducibility/src/statistics.py:37`; `QGD_Delta_Reproducibility/src/statistics.py:53`; `QGD_Delta_Reproducibility/src/statistics.py:20`; `analysis/QML/scripts/qgd.py:123`; `analysis/QML/scripts/qgd.py:184` | analysis/E0/data/qm9_molecules.csv; analysis/QML/data/preds_<model>.npz (stored per-molecule Δ-predictions); analysis/QML/data/features_ideal.npz (index U) | `QGD_Delta_Reproducibility/results/main_results/main_results.json` → models.B5MF.GFN2-xTB.n_cert; statistics/main_tests.json tests.GFN2-xTB.B5MF.{diff,ci95}; statistics/exact_signflip.json tests.B5MF.p_exact_holm | Table 3; Figure 3 | VERIFIED |
| M02 | §4.2 | QGD-Δ − MF exact Holm p (frozen draw) | exact Holm p = 0.622 | registry: "QGD-Δ − MF exact p agrees with the Stage-1 10⁶-permutation estimate" [VERIFIED]; original record: `analysis/STAGE1_AUDIT/results/a3_statistics.json` → tests.B5MF.p_signflip_mc_1e6 (10⁶-permutation Monte-Carlo, raw) | QGD_Delta_Reproducibility/scripts/exact_signflip_check.py | `QGD_Delta_Reproducibility/src/statistics.py:37`; `QGD_Delta_Reproducibility/src/statistics.py:53`; `QGD_Delta_Reproducibility/src/statistics.py:20` | analysis/STAGE1_AUDIT/results/a2_cert_<model>.npz | `QGD_Delta_Reproducibility/results/statistics/exact_signflip.json` → tests.B5MF.p_exact_holm | Table 3 | VERIFIED |
| M03 | Abstract | Correlation of QGD-Δ and MF per-molecule predictions | correlated at r = 0.85 | registry: "Pearson r of QGD-Δ and MF predictions: molecule level (2,749) / pair level (1,534)" [VERIFIED]; original record: `analysis/STAGE1_AUDIT/results/a3_statistics.json` → correlation.molecule_level_pearson_Q1_B5MF | QGD_Delta_Reproducibility/scripts/reproduce_main_result.py | `QGD_Delta_Reproducibility/scripts/reproduce_main_result.py:113` | analysis/QML/data/preds_Q1.npz; analysis/QML/data/preds_B5MF.npz | `QGD_Delta_Reproducibility/results/main_results/main_results.json` → correlation_Q1_MF.molecule_pearson | Table 3 (notes) | VERIFIED |
| M04 | §4.2 | Molecule- and pair-level correlations of QGD-Δ and MF | r = 0.85 (molecule level, 2,749 molecules), and their pair differences at r = 0.73 (pair level, 1,534 pairs) | registry: "Pearson r of QGD-Δ and MF predictions: molecule level (2,749) / pair level (1,534)" [VERIFIED]; original record: `analysis/STAGE1_AUDIT/results/a3_statistics.json` → correlation.{molecule_level_pearson_Q1_B5MF, pair_level_pearson_Q1_B5MF_of_predicted_differential_error} | QGD_Delta_Reproducibility/scripts/reproduce_main_result.py | `QGD_Delta_Reproducibility/scripts/reproduce_main_result.py:113` | analysis/QML/data/preds_Q1.npz; analysis/QML/data/preds_B5MF.npz | `QGD_Delta_Reproducibility/results/main_results/main_results.json` → correlation_Q1_MF.{molecule_pearson,n_molecules,pair_pearson,n_pairs} | Table 3 (notes) | VERIFIED |
| M05 | §4.2 | Mean-field control: incorrect certificates and graph coverage | (0 incorrect; graph coverage 0.928) | registry: "Mean-field control: graph coverage" [VERIFIED]; original record: `analysis/QML/results/qml_results.json` → models.B5MF.GM; independent recount: recount of test_edge_certificates.csv | QGD_Delta_Reproducibility/scripts/reproduce_main_result.py | `QGD_Delta_Reproducibility/src/certification.py:27`; `analysis/S1/scripts/s1_qm9.py:184`; `analysis/S1/scripts/s1_qm9.py:172`; `analysis/QML/scripts/qml_eval.py:34`; `QGD_Delta_Reproducibility/src/data_loading.py:33` | analysis/E0/data/qm9_molecules.csv; analysis/QML/data/preds_<model>.npz (stored per-molecule Δ-predictions); analysis/QML/data/features_ideal.npz (index U) | `QGD_Delta_Reproducibility/results/main_results/main_results.json` → models.B5MF.GFN2-xTB.{n_wrong,graph_coverage} | Table 3 | VERIFIED |
| M06 | §4.2 | Interaction-off control (U = 0), frozen draw | certified 418 pairs (1 incorrect), 66 more than QGD-Δ (95% CI [43, 90]), with graph coverage 0.928 | registry: "Interaction off (U = 0): certified / incorrect / coverage" [VERIFIED]; original record: `analysis/STAGE1_AUDIT/results/a5_failure_first.json` → Q1_U0_noninteracting.{n_cert,n_wrong,vs_Q1_retuned,graph_coverage} | QGD_Delta_Reproducibility/scripts/reproduce_controls.py | `analysis/STAGE1_AUDIT/scripts/a5_failure_first.py:42`; `analysis/STAGE1_AUDIT/scripts/a5_failure_first.py:67`; `analysis/STAGE1_AUDIT/scripts/krr_runner.py:8`; `analysis/STAGE1_AUDIT/scripts/audit_common.py:40` | analysis/STAGE1_AUDIT/features_U0.npz; analysis/STAGE1_AUDIT/results/a5_failure_first.json | `QGD_Delta_Reproducibility/results/controls/controls.json` → stage1_controls.interaction_off_U0.{n_cert,n_wrong,vs_Q1,graph_coverage} | Table 3 | VERIFIED |
| M07 | §4.2 | Composition / bond-count descriptor model C11, frozen draw | C11 certified 353 (2 incorrect) | registry: "C11 composition/bond-count descriptors: certified / incorrect" [VERIFIED]; original record: `analysis/STAGE1_AUDIT/results/a5_failure_first.json` → COMP_descriptor_rbf.{n_cert,n_wrong} | QGD_Delta_Reproducibility/scripts/reproduce_controls.py | `analysis/STAGE1_AUDIT/scripts/a5_failure_first.py:42`; `analysis/STAGE1_AUDIT/scripts/krr_runner.py:8` | analysis/E0/data/qm9_molecules.csv (11 descriptor columns) | `QGD_Delta_Reproducibility/results/controls/controls.json` → stage1_controls.composition_bondcount_C11.{n_cert,n_wrong} | Table 3 | VERIFIED |
| M08 | §4.2 | Shuffled-label and random-feature controls | certified 200 (3 incorrect) and 208 (2 incorrect) | registry: "Shuffled-label control: certified / incorrect (GFN2-xTB)" [VERIFIED]; original record: `analysis/QML/results/qml_results.json` → models.{CTRL_shuffled,CTRL_randfeat}.GM | QGD_Delta_Reproducibility/scripts/reproduce_main_result.py | `QGD_Delta_Reproducibility/src/certification.py:27`; `analysis/S1/scripts/s1_qm9.py:184`; `analysis/S1/scripts/s1_qm9.py:172`; `analysis/QML/scripts/qml_eval.py:34`; `QGD_Delta_Reproducibility/src/data_loading.py:33`; `analysis/QML/scripts/qml_main.py:116`; `analysis/QML/scripts/qml_main.py:120` | analysis/E0/data/qm9_molecules.csv; analysis/QML/data/preds_<model>.npz (stored per-molecule Δ-predictions); analysis/QML/data/features_ideal.npz (index U) | `QGD_Delta_Reproducibility/results/main_results/main_results.json` → models.{CTRL_shuffled,CTRL_randfeat}.GFN2-xTB.{n_cert,n_wrong} | Table 3 | VERIFIED |
| M09 | §4.2 | Kernel–target alignment | 0.041 for QGD-Δ, 0.043 for MF, 0.044 for WL and 0.089 for the fingerprint kernel | registry: "Kernel–target alignment: QGD-Δ / MF / WL / fingerprint" [VERIFIED]; original record: `analysis/QML/results/qml_kernel_audit.json` → alignment.{Q1,B5MF,B5WL,B4} | QGD_Delta_Reproducibility/scripts/reproduce_controls.py | `analysis/QML/scripts/qml_kernel_audit.py:44` | analysis/QML/data/features_ideal.npz | `QGD_Delta_Reproducibility/results/controls/controls.json` → stage1_controls.kernel_target_alignment.{Q1,B5MF,B5WL,B4} | — | VERIFIED |
| M10 | §4.4 | Single-block feature ablations, QGD-Δ and MF | 76 pairs with the excitation-number block only, 349 with the element block only and 307 with the bond-order block only; the corresponding mean-field values were 230, 302 and 299 | registry: "Feature-block ablation, excitation-number block only: QGD-Δ / MF" [VERIFIED]; original record: `analysis/STAGE1_AUDIT/results/a5_failure_first.json` → {Q1,B5MF}_only{PN,EL,BO}.n_cert | QGD_Delta_Reproducibility/scripts/reproduce_controls.py | `analysis/STAGE1_AUDIT/scripts/a5_failure_first.py:42` | analysis/QML/data/features_ideal.npz (column blocks) | `QGD_Delta_Reproducibility/results/controls/controls.json` → stage1_controls.feature_blocks.{Q1,B5MF}_only{PN,EL,BO}.n_cert | Table 6 (panel B) — see note | PARTIALLY TRACEABLE |

### D. Classical controls

| ID | Manuscript Section | Claim | Value | Evidence Source | Script | Function | Input | Output | Table/Figure | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| K01 | Abstract | Classical learners: certificates | Weisfeiler–Lehman kernel 523, fingerprint kernel 505, gradient boosting 615 | registry: "WL kernel: certified / incorrect (GFN2-xTB)" [VERIFIED]; original record: `analysis/QML/results/qml_results.json` → models.{B5WL,B4,B3}.GM.n_cert; independent recount: recount of test_edge_certificates.csv | QGD_Delta_Reproducibility/scripts/reproduce_main_result.py | `QGD_Delta_Reproducibility/src/certification.py:27`; `analysis/S1/scripts/s1_qm9.py:184`; `analysis/S1/scripts/s1_qm9.py:172`; `analysis/QML/scripts/qml_eval.py:34`; `QGD_Delta_Reproducibility/src/data_loading.py:33`; `analysis/QML/scripts/qml_main.py:33`; `analysis/QML/scripts/krr.py:54`; `analysis/QML/scripts/krr.py:41`; `analysis/QML/scripts/krr.py:10`; `analysis/QML/scripts/qml_main.py:56` | analysis/E0/data/qm9_molecules.csv; analysis/QML/data/preds_<model>.npz (stored per-molecule Δ-predictions); analysis/QML/data/features_ideal.npz (index U) | `QGD_Delta_Reproducibility/results/main_results/main_results.json` → models.{B5WL,B4,B3}.GFN2-xTB.n_cert | Table 3; Figure 3 | VERIFIED |
| K02 | §4.3 | Classical baselines: certificates and incorrect certificates | WL 523 (0 incorrect), fingerprint kernel 505 (1 incorrect) and gradient boosting 615 (0 incorrect) | registry: "Fingerprint kernel: certified / incorrect (GFN2-xTB)" [VERIFIED]; original record: `analysis/QML/results/qml_results.json` → models.{B5WL,B4,B3}.GM; independent recount: recount of test_edge_certificates.csv | QGD_Delta_Reproducibility/scripts/reproduce_main_result.py | `QGD_Delta_Reproducibility/src/certification.py:27`; `analysis/S1/scripts/s1_qm9.py:184`; `analysis/S1/scripts/s1_qm9.py:172`; `analysis/QML/scripts/qml_eval.py:34`; `QGD_Delta_Reproducibility/src/data_loading.py:33` | analysis/E0/data/qm9_molecules.csv; analysis/QML/data/preds_<model>.npz (stored per-molecule Δ-predictions); analysis/QML/data/features_ideal.npz (index U) | `QGD_Delta_Reproducibility/results/main_results/main_results.json` → models.{B5WL,B4,B3}.GFN2-xTB.{n_cert,n_wrong} | Table 3; Figure 3 | VERIFIED |
| K03 | §4.3 | Baseline − QGD-Δ differences and CIs (WL, fingerprint, gradient boosting) | 171 [141, 201], 153 [124, 181] and 263 [229, 298] | registry: "QGD-Δ − WL: difference, CI" [VERIFIED]; original record: `analysis/QML/results/qml_results.json` → tests.GFN2-xTB.{B5WL,B4,B3} | QGD_Delta_Reproducibility/scripts/reproduce_main_result.py | `QGD_Delta_Reproducibility/src/statistics.py:24`; `analysis/QML/scripts/qml_eval.py:61`; `QGD_Delta_Reproducibility/src/statistics.py:53` | per-edge certificate vectors | `QGD_Delta_Reproducibility/results/statistics/main_tests.json` → tests.GFN2-xTB.{B5WL,B4,B3}.{diff,ci95} (sign reversed) | Table 3 | VERIFIED |
| K04 | §4.3 | Exact Holm p of the three baseline comparisons | exact Holm p < 10⁻¹⁹ in each case | registry: "QGD-Δ − WL: exact Holm p" [RECOMPUTED]; original record: `QGD_Delta_Reproducibility/results/statistics/main_tests.json` → tests.GFN2-xTB.{B5WL,B4,B3}.p_holm_exact | QGD_Delta_Reproducibility/scripts/exact_signflip_check.py | `QGD_Delta_Reproducibility/src/statistics.py:37`; `QGD_Delta_Reproducibility/src/statistics.py:53`; `QGD_Delta_Reproducibility/src/statistics.py:20` | analysis/STAGE1_AUDIT/results/a2_cert_<model>.npz | `QGD_Delta_Reproducibility/results/statistics/exact_signflip.json` → tests.{B5WL,B4,B3}.p_exact_holm (max) | Table 3 | VERIFIED |
| K05 | §4.3 | Fingerprint kernel under-coverage (graph coverage, CP interval, mean over 200 re-splits) | (graph coverage 0.906, Clopper–Pearson interval [0.854, 0.944], upper limit below 0.95; mean over 200 CAL/TEST re-splits 0.952) | registry: "Fingerprint kernel graph coverage and CP interval (under-coverage)" [VERIFIED]; original record: `analysis/QML/results/qml_results.json` → models.B4.GM.{graph_coverage,graph_coverage_cp}; a3b_resplit models.B4.graph_cov_mean | QGD_Delta_Reproducibility/scripts/reproduce_controls.py | `QGD_Delta_Reproducibility/scripts/reproduce_controls.py:37`; `analysis/E1/scripts/e1_common.py:28` | results/main_results/main_results.json; analysis/STAGE1_AUDIT/results/a3b_resplit.json | `QGD_Delta_Reproducibility/results/controls/controls.json` → caveats.B4_undercoverage.{graph_coverage,cp95,mean_coverage_over_200_resplits} | Table 3; Figure 3 | VERIFIED |
| K06 | §4.3 | Gradient-boosting training-set size vs kernel models | Gradient boosting was trained on 34,610 molecules, about 4.3 times the 8,000 of the kernel models | registry: "Gradient boosting training molecules vs kernel models (ratio)" [VERIFIED]; original record: `analysis/QML/data/preds_meta.json` → B3.n_train / Q1.n_train | QGD_Delta_Reproducibility/scripts/reproduce_controls.py | `analysis/QML/scripts/qml_main.py:56`; `analysis/QML/scripts/qml_common.py:13` | analysis/QML/data/preds_meta.json | `QGD_Delta_Reproducibility/results/controls/controls.json` → caveats.B3_data_budget.{n_train_B3,n_train_kernel_models,ratio} | Table 3; Figure 3 | VERIFIED |
| K07 | Abstract | Abstract: gradient-boosting data asymmetry | about 4.3 times more training data | registry: "Gradient boosting training molecules vs kernel models (ratio)" [VERIFIED]; original record: `analysis/QML/data/preds_meta.json` → B3.n_train / Q1.n_train | QGD_Delta_Reproducibility/scripts/reproduce_controls.py | `analysis/QML/scripts/qml_main.py:56` | analysis/QML/data/preds_meta.json | `QGD_Delta_Reproducibility/results/controls/controls.json` → caveats.B3_data_budget.ratio | Table 3 | VERIFIED |
| K08 | §4.3 | WL validity on this split | WL is data-matched and valid on this split (coverage 0.961) | registry: "WL kernel: graph coverage" [VERIFIED]; original record: `analysis/QML/results/qml_results.json` → models.B5WL.GM.graph_coverage; independent recount: recount of test_edge_certificates.csv | QGD_Delta_Reproducibility/scripts/reproduce_main_result.py | `QGD_Delta_Reproducibility/src/certification.py:27`; `analysis/S1/scripts/s1_qm9.py:184`; `analysis/S1/scripts/s1_qm9.py:172`; `analysis/QML/scripts/qml_eval.py:34`; `QGD_Delta_Reproducibility/src/data_loading.py:33` | analysis/E0/data/qm9_molecules.csv; analysis/QML/data/preds_<model>.npz (stored per-molecule Δ-predictions); analysis/QML/data/features_ideal.npz (index U) | `QGD_Delta_Reproducibility/results/main_results/main_results.json` → models.B5WL.GFN2-xTB.graph_coverage | Table 3 | VERIFIED |
| K09 | §4.3 | Baselines over 200 CAL/TEST re-splits (WL mean certificates / incorrect; GB and fingerprint means) | it certified 536.6 pairs on average with a mean of 0.005 incorrect certificates per split; gradient boosting and the fingerprint kernel certified 614.1 and 482.6 on average | registry: "WL mean certificates / incorrect over 200 re-splits" [RECORDED]; original record: `QGD_Delta_Reproducibility/results/controls/controls.json` → robustness.calibration_test_resplits_200.{B5WL,B3,B4}.cert_mean (copy) | analysis/STAGE1_AUDIT/scripts/a3b_resplit.py | `analysis/STAGE1_AUDIT/scripts/a3b_resplit.py:50` | analysis/QML/data/preds_<model>.npz; frozen certification graphs | `analysis/STAGE1_AUDIT/results/a3b_resplit.json` → models.B5WL.{cert_mean,wrong_mean}; models.{B3,B4}.cert_mean | Table 6 (panel B, partly) | PARTIALLY TRACEABLE (WL row: STORED-RESULT PROVENANCE) |
| K10 | §3.13 | Frozen MSE-CV hyper-parameter selections at GFN2-xTB | QGD-Δ selected (m, λ) = (0.25, 0.01), MF (0.25, 0.001), WL (0.25, 0.01) and the fingerprint kernel (p, λ) = (1, 0.001) | registry: "Frozen MSE-CV selection at GFN2-xTB, QGD-Δ: (m, λ)" [RECORDED]; original record: `analysis/QML/results/qml_results.json` → meta.<model>.hp[0]; independent recount: deeper re-execution record main_results.json → refit (QGD-Δ, MF only) | QGD_Delta_Reproducibility/scripts/reproduce_main_result.py | `analysis/QML/scripts/qml_main.py:33`; `analysis/QML/scripts/krr.py:54`; `analysis/QML/scripts/krr.py:41`; `analysis/QML/scripts/krr.py:10` | analysis/QML/data/preds_meta.json (copied into qml_results.json meta) | `QGD_Delta_Reproducibility/results/main_results/main_results.json` → selected_hyperparameters_GFN2.{Q1,B5MF,B5WL,B4} | — | VERIFIED |

### E. Stage 2 (repeated training draws)

| ID | Manuscript Section | Claim | Value | Evidence Source | Script | Function | Input | Output | Table/Figure | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| S01 | Abstract | Stage 2, QGD-Δ, validation-loss selection over 20 draws | 257.5 ± 40.3 pairs under validation-loss model selection (above B0 in 5 of 20) | registry: "Stage 2, QGD-Δ, validation-loss: mean ± SD (range) of 20 draws" [VERIFIED]; original record: `analysis/STAGE2/results/s2_summary.json` → representations.Q.MSE.cert.{mean,sd}; per_draw; independent recount: recount of the 20 per-draw files main/dNN_Q.json | QGD_Delta_Reproducibility/scripts/reproduce_stage2.py | `analysis/STAGE2/scripts/s2_main.py:21`; `analysis/STAGE2/scripts/s2_run.py:74`; `analysis/STAGE2/scripts/s2_krr.py:44`; `analysis/STAGE2/scripts/s2_krr.py:80`; `analysis/STAGE2/scripts/s2_common.py:29`; `analysis/STAGE2/scripts/s2_common.py:95` | analysis/STAGE2/results/main/dNN_<rep>.json (20 draws); analysis/STAGE2/results/s2_summary.json | `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` → representations.Q.MSE.{mean,sd,n_above_B0} | Table 4; Figure 4 | VERIFIED |
| S02 | Abstract | Stage 2, QGD-Δ, decision-aligned selection over 20 draws | 382.9 ± 25.8 under a decision-aligned selection rule | registry: "Stage 2, QGD-Δ, decision-aligned: mean ± SD (range) of 20 draws" [VERIFIED]; original record: `analysis/STAGE2/results/s2_summary.json` → representations.Q.PD.cert; independent recount: recount of main/dNN_Q.json | QGD_Delta_Reproducibility/scripts/reproduce_stage2.py | `analysis/STAGE2/scripts/s2_main.py:21`; `analysis/STAGE2/scripts/s2_run.py:74`; `analysis/STAGE2/scripts/s2_krr.py:44`; `analysis/STAGE2/scripts/s2_krr.py:80`; `analysis/STAGE2/scripts/s2_common.py:29`; `analysis/STAGE2/scripts/s2_common.py:95` | analysis/STAGE2/results/main/dNN_<rep>.json (20 draws); analysis/STAGE2/results/s2_summary.json | `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` → representations.Q.PD.{mean,sd} | Table 4; Figure 4 | VERIFIED |
| S03 | §5 | Stage 2 validation-loss: QGD-Δ mean ± SD, range, draws above B0 | QGD-Δ certified 257.5 ± 40.3 pairs (range 173–315) and exceeded B0 in only 5 of 20 draws | registry: "Stage 2, QGD-Δ, validation-loss: mean ± SD (range) of 20 draws" [VERIFIED]; independent recount: recount of main/dNN_Q.json | QGD_Delta_Reproducibility/scripts/reproduce_stage2.py | `analysis/STAGE2/scripts/s2_main.py:21`; `analysis/STAGE2/scripts/s2_run.py:74`; `analysis/STAGE2/scripts/s2_krr.py:44`; `analysis/STAGE2/scripts/s2_krr.py:80`; `analysis/STAGE2/scripts/s2_common.py:29`; `analysis/STAGE2/scripts/s2_common.py:95` | analysis/STAGE2/results/main/dNN_<rep>.json (20 draws); analysis/STAGE2/results/s2_summary.json | `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` → representations.Q.MSE.{mean,sd,min,max,n_above_B0} | Table 4; Figure 4 | VERIFIED |
| S04 | §5 | Stage 2 validation-loss: MF mean ± SD | MF certified 275.3 ± 75.4 | registry: "Stage 2, Mean-field, validation-loss: mean ± SD (range) of 20 draws" [VERIFIED]; original record: `analysis/STAGE2/results/s2_summary.json` → representations.MF.MSE.cert; independent recount: recount of main/dNN_MF.json | QGD_Delta_Reproducibility/scripts/reproduce_stage2.py | `analysis/STAGE2/scripts/s2_main.py:21`; `analysis/STAGE2/scripts/s2_run.py:74`; `analysis/STAGE2/scripts/s2_krr.py:44`; `analysis/STAGE2/scripts/s2_krr.py:80`; `analysis/STAGE2/scripts/s2_common.py:29`; `analysis/STAGE2/scripts/s2_common.py:95` | analysis/STAGE2/results/main/dNN_<rep>.json (20 draws); analysis/STAGE2/results/s2_summary.json | `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` → representations.MF.MSE.{mean,sd} | Table 4; Figure 4 | VERIFIED |
| S05 | §5 | Stage 2 decision-aligned: QGD-Δ mean ± SD, range, draws above B0, paired change vs validation-loss | QGD-Δ certified 382.9 ± 25.8 (range 329–423; above B0 in 20 of 20; paired change relative to validation-loss selection +125.4, 95% CI [103.9, 146.9]) | registry: "QGD-Δ decision-aligned − validation-loss: mean change and CI" [VERIFIED]; independent recount: recount of main/dNN_Q.json (paired change recounted; CI read from s2_summary.json) | QGD_Delta_Reproducibility/scripts/reproduce_stage2.py; QGD_Delta_Reproducibility/scripts/extract_stage2_supplementary.py | `analysis/STAGE2/scripts/s2_main.py:21`; `analysis/STAGE2/scripts/s2_run.py:74`; `analysis/STAGE2/scripts/s2_krr.py:44`; `analysis/STAGE2/scripts/s2_krr.py:80`; `analysis/STAGE2/scripts/s2_common.py:29`; `analysis/STAGE2/scripts/s2_common.py:95`; `analysis/STAGE2/scripts/s2_analysis.py:158` | analysis/STAGE2/results/main/dNN_<rep>.json (20 draws); analysis/STAGE2/results/s2_summary.json | `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` → representations.Q.PD.{mean,sd,min,max,n_above_B0}; stage2_supplementary.json instability_Q.H6_sd_pd_over_sd_mse | Table 4; Table 4b; Figure 4 | VERIFIED |
| S06 | §5 | Stage 2 decision-aligned MF: mean ± SD and failed coverage gate | 377.9 ± 58.6, which then failed the coverage gate (mean coverage 0.922) | registry: "Stage 2: MF decision-aligned mean graph coverage (fails gate)" [VERIFIED]; original record: `analysis/STAGE2/results/s2_summary.json` → representations.MF.PD.{cert,graph_coverage,validity_gate} | QGD_Delta_Reproducibility/scripts/reproduce_stage2.py | `analysis/STAGE2/scripts/s2_main.py:21`; `analysis/STAGE2/scripts/s2_run.py:74`; `analysis/STAGE2/scripts/s2_krr.py:44`; `analysis/STAGE2/scripts/s2_krr.py:80`; `analysis/STAGE2/scripts/s2_common.py:29`; `analysis/STAGE2/scripts/s2_common.py:95` | analysis/STAGE2/results/main/dNN_<rep>.json (20 draws); analysis/STAGE2/results/s2_summary.json | `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` → representations.MF.PD.{mean,sd,mean_graph_coverage,validity_gate_recorded} | Table 4; Figure 4 | VERIFIED |
| S07 | §5 | Stage 2 decision-aligned hybrids C11 ⊕ Q and C11 ⊕ MF | (403.4 ± 57.8 and 418.8 ± 59.2) | registry: "Stage 2, C11 ⊕ Q, decision-aligned: mean ± SD (range) of 20 draws" [VERIFIED]; independent recount: recount of main/dNN_C11+Q.json, dNN_C11+MF.json | QGD_Delta_Reproducibility/scripts/reproduce_stage2.py | `analysis/STAGE2/scripts/s2_main.py:21`; `analysis/STAGE2/scripts/s2_run.py:74`; `analysis/STAGE2/scripts/s2_krr.py:44`; `analysis/STAGE2/scripts/s2_krr.py:80`; `analysis/STAGE2/scripts/s2_common.py:29`; `analysis/STAGE2/scripts/s2_common.py:95` | analysis/STAGE2/results/main/dNN_<rep>.json (20 draws); analysis/STAGE2/results/s2_summary.json | `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` → representations.{C11+Q,C11+MF}.PD.{mean,sd} | Table 4 | VERIFIED |
| S08 | §5 | Stage 2 paired QGD-Δ − MF contrast (P5), both criteria | (-17.8 under validation-loss and +4.95 under decision-aligned selection) | registry: "Stage 2 contrast P5 (Q − MF), validation-loss: mean; decision" [VERIFIED]; original record: `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` → recorded_contrasts.{MSE,PD}.P5.mean (package copy); independent recount: recount: mean of per-draw Q − MF differences | QGD_Delta_Reproducibility/scripts/reproduce_stage2.py | `analysis/STAGE2/scripts/s2_analysis.py:81`; `analysis/STAGE2/scripts/s2_analysis.py:52`; `analysis/STAGE2/scripts/s2_analysis.py:30`; `analysis/STAGE2/scripts/s2_analysis.py:36`; `analysis/STAGE2/scripts/s2_analysis.py:23` | analysis/STAGE2/results/main/dNN_<rep>.json | `analysis/STAGE2/results/s2_summary.json` → contrasts.{MSE,PD}.P5.mean | — | VERIFIED |
| S09 | §5 | Stage 2 interaction-off contrasts (P6, P3), both criteria | (Q - U0: -180.25 and -46.2; C11 ⊕ Q - C11 ⊕ U0: -120.35 and -53.9) | registry: "Stage 2 contrast P6 (Q − U0), validation-loss: mean; decision" [VERIFIED]; registry: "Stage 2 contrast P6 (Q − U0), decision-aligned: mean; decision" [VERIFIED]; independent recount: recount: mean of per-draw differences | QGD_Delta_Reproducibility/scripts/reproduce_stage2.py | `analysis/STAGE2/scripts/s2_analysis.py:81`; `analysis/STAGE2/scripts/s2_analysis.py:52`; `analysis/STAGE2/scripts/s2_analysis.py:30`; `analysis/STAGE2/scripts/s2_analysis.py:36`; `analysis/STAGE2/scripts/s2_analysis.py:23` | analysis/STAGE2/results/main/dNN_<rep>.json | `analysis/STAGE2/results/s2_summary.json` → contrasts.{MSE,PD}.{P6,P3}.mean | — | VERIFIED |
| S10 | §5 | Stage 2 QGD-Δ − C11 contrast (P4), both criteria | QGD-Δ certified fewer pairs than C11 (-67.10); under decision-aligned selection it certified more (+54.75) | registry: "Stage 2 contrast P4 (Q − C11), validation-loss: mean; decision" [VERIFIED]; registry: "Stage 2 contrast P4 (Q − C11), decision-aligned: mean; decision" [VERIFIED]; independent recount: recount: mean of per-draw differences | QGD_Delta_Reproducibility/scripts/reproduce_stage2.py | `analysis/STAGE2/scripts/s2_analysis.py:81`; `analysis/STAGE2/scripts/s2_analysis.py:52`; `analysis/STAGE2/scripts/s2_analysis.py:30`; `analysis/STAGE2/scripts/s2_analysis.py:36`; `analysis/STAGE2/scripts/s2_analysis.py:23` | analysis/STAGE2/results/main/dNN_<rep>.json | `analysis/STAGE2/results/s2_summary.json` → contrasts.{MSE,PD}.P4.mean | — | VERIFIED |
| S11 | §5 | Pre-specified Stage-2 decision status | returned status E | registry: "Stage-2 pre-specified status" [VERIFIED]; original record: `analysis/STAGE2/results/s2_summary.json` → status.status | QGD_Delta_Reproducibility/scripts/reproduce_stage2.py | `analysis/STAGE2/scripts/s2_analysis.py:296` | analysis/STAGE2/results/s2_summary.json | `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` → recorded_status.status | Table 4 (notes) | VERIFIED |
| S12 | §5 | QGD-Δ bandwidth on the lower grid edge (decision-aligned / validation-loss) | 95% of draws (0% under validation-loss selection) | registry: "Stage 2: QGD-Δ bandwidth on the lower grid edge (validation-loss / decision-aligned)" [RECOMPUTED]; independent recount: recount of m_edge flags in main/dNN_Q.json | QGD_Delta_Reproducibility/scripts/reproduce_stage2.py | `analysis/STAGE2/scripts/s2_krr.py:80` | analysis/STAGE2/results/main/dNN_<rep>.json (20 draws); analysis/STAGE2/results/s2_summary.json | `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` → grid_edge_rate_Q.{PD,MSE} | Table 4 (notes) | VERIFIED |
| S13 | §5 | Instability diagnostics D1–D3 for QGD-Δ | (ratio 0.91 [0.73, 1.03]); the test certificate count varied by 359 on average across the six ridge values at the selected bandwidth (diagnostic only, never used for selection); and the within-draw standard deviation from resampling the 143 calibration graphs (53.4) was at least as large as the across-draw standard deviation (40.3) | registry: "QGD-Δ instability: λ-profile range / calibration-bootstrap SD vs across-draw SD" [VERIFIED]; original record: `analysis/STAGE2/results/s2_summary.json` → instability.Q | QGD_Delta_Reproducibility/scripts/extract_stage2_supplementary.py | `analysis/STAGE2/scripts/s2_analysis.py:153`; `analysis/STAGE2/scripts/s2_analysis.py:172`; `analysis/STAGE2/scripts/s2_fixhp.py` | analysis/STAGE2/results/s2_summary.json (instability.Q); analysis/STAGE2/results/s2_fixhp.json | `QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json` → instability_Q.{D1_sd_fix_over_sd_mse,D2_lambda_profile_range,D3_calibration} | Table 4b | VERIFIED |
| S14 | §5 | Seven post-hoc training redraws (frozen grid, MSE-CV), QGD-Δ and MF | QGD-Δ certified 352, 335, 272, 233, 136, 257 and 252 (mean 262.4 ± 71.1; above B0 in 2 of 7) with 0, 0, 5, 2, 1, 0 and 1 incorrect certificates; MF certified 358, 319, 316, 328, 376, 366 and 200 (above B0 in 6 of 7) | registry: "Seven Stage-1 training redraws (frozen grid): QGD-Δ certificates" [VERIFIED]; original record: `analysis/STAGE1_AUDIT/results/a5c_subsample_summary.json` → table[*] | QGD_Delta_Reproducibility/scripts/reproduce_controls.py | `analysis/STAGE1_AUDIT/scripts/a5b_subsample_seeds.py`; `analysis/STAGE1_AUDIT/scripts/a5c_subsample_summary.py` | analysis/STAGE1_AUDIT/results/a5b_subsample_seeds.json | `QGD_Delta_Reproducibility/results/controls/controls.json` → robustness.training_subsample_redraws_frozen_grid[*].{Q1_cert,Q1_wrong,MF_cert}; subsample_summary | Table 6 (panel B) | VERIFIED |
| S15 | §5 | Frozen QGD-Δ count relative to the Stage-2 validation-loss range | the frozen count of 352 lies above the whole Stage-2 range | no registry row; traced directly | QGD_Delta_Reproducibility/scripts/reproduce_stage2.py | `analysis/STAGE2/scripts/s2_main.py:21`; `analysis/STAGE2/scripts/s2_run.py:74`; `analysis/STAGE2/scripts/s2_krr.py:44`; `analysis/STAGE2/scripts/s2_krr.py:80`; `analysis/STAGE2/scripts/s2_common.py:29`; `analysis/STAGE2/scripts/s2_common.py:95` | analysis/STAGE2/results/main/dNN_<rep>.json (20 draws); analysis/STAGE2/results/s2_summary.json | `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` → representations.Q.MSE.max vs models.Q1.n_cert | Figure 4 | VERIFIED |

### F. Finite-shot setups (A, B, C and historical)

| ID | Manuscript Section | Claim | Value | Evidence Source | Script | Function | Input | Output | Table/Figure | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| FS-A1 | §6 | Setup A (trained and deployed on 1,000-shot features; 10 seeded realisations) | QGD-Δ certified 242.9 ± 26.0 pairs (range 196–281; 6 incorrect of 2,429 pooled certificates, 0.2%), below B0 in all 10 realisations | registry: "Setup A (trained and deployed on 1,000-shot features): mean ± SD, range, incorrect, below B0" [VERIFIED]; original record: `analysis/STAGE1_AUDIT/results/a4_finite_shot_repeats.json` → summary.{mean,sd,min,max,wrong_total}; independent recount: recount of a4_finite_shot_repeats.json → repeats[*] | QGD_Delta_Reproducibility/scripts/reproduce_finite_shot.py | `QGD_Delta_Reproducibility/src/finite_shot.py:28`; `analysis/STAGE1_AUDIT/scripts/a4_finite_shot_repeats.py:36`; `analysis/STAGE1_AUDIT/scripts/a4_finite_shot_repeats.py:30`; `analysis/QML/scripts/qgd.py:164`; `analysis/STAGE1_AUDIT/scripts/krr_runner.py:8`; `analysis/STAGE1_AUDIT/scripts/audit_common.py:40` | analysis/STAGE1_AUDIT/results/a4_finite_shot_repeats.json; analysis/QML/data/features_ideal.npz; analysis/QML/data/features_noise.npz (index) | `QGD_Delta_Reproducibility/results/finite_shot/finite_shot_setupA.json` → mean, sd, min, max, wrong_total, per_run_cert (sum), wrong_rate, n_below_B0, n_realisations | Table 5; Figure 5a | VERIFIED |
| FS-H | §6 | Historical single unseeded setup-A value (not regenerable; salted Python hash seed) | historical single value of 246 | registry: "Historical single unseeded setup-A value (not regenerable; salted hash seed)" [HISTORICAL]; original record: `analysis/QML/results/qml_results.json` → models.Q1_shots1000.GFN2-xTB.GM.n_cert; independent recount: a4_finite_shot_repeats.json → reproduce_stored.n_cert (stored features re-propagated) | QGD_Delta_Reproducibility/scripts/reproduce_finite_shot.py | `analysis/QML/scripts/compute_features.py:27`; `analysis/QML/scripts/qml_main.py:136`; `analysis/STAGE1_AUDIT/scripts/a4_finite_shot_repeats.py:49` | analysis/QML/data/features_noise.npz (stored historical draw); analysis/QML/data/preds_Q1_shots1000.npz | `QGD_Delta_Reproducibility/results/finite_shot/finite_shot_setupA.json` → historical_unseeded_single_draw | Table 5 (notes) | VERIFIED |
| FS-B1 | §6 | Setup B, 1,000 shots (frozen exact-feature model deployed on shot features; 20 realisations) | QGD-Δ certified 19.15 ± 7.8 pairs over 20 realisations (range 3–34) with 58 incorrect of 383 pooled certificates (15.1%) | registry: "Setup B, 1,000 shots: mean ± SD; incorrect / certificates" [VERIFIED]; original record: `analysis/STAGE2/results/s2_summary.json` → FS1.1000.cert.{mean,sd,min,max}, wrong_total; independent recount: recount of s2_fs1_recorded_model_shots.json → runs (shots = 1000) | QGD_Delta_Reproducibility/scripts/reproduce_finite_shot.py | `QGD_Delta_Reproducibility/src/finite_shot.py:40`; `analysis/STAGE2/scripts/s2_shots_fs1.py:25`; `analysis/STAGE2/scripts/s2_run.py:36`; `analysis/STAGE2/scripts/s2_common.py:40`; `analysis/QML/scripts/qgd.py:164` | analysis/STAGE2/results/s2_fs1_recorded_model_shots.json; analysis/STAGE2/cache/exactP_edge.npy | `QGD_Delta_Reproducibility/results/finite_shot/finite_shot_setupB.json` → by_shots.1000.{mean,sd,n_realisations,min,max,wrong_total,per_run_cert,wrong_rate} | Table 5; Figure 5b | VERIFIED |
| FS-B2 | §6 | Setup B, 10,000 shots (10 realisations) | 39.9 ± 15.4 over 10 realisations at 10,000 shots (24 incorrect, 6.0%) | registry: "Setup B, 10,000 shots: mean ± SD; incorrect rate" [VERIFIED]; independent recount: recount of s2_fs1_recorded_model_shots.json → runs (shots = 10000) | QGD_Delta_Reproducibility/scripts/reproduce_finite_shot.py | `QGD_Delta_Reproducibility/src/finite_shot.py:40`; `analysis/STAGE2/scripts/s2_shots_fs1.py:25` | analysis/STAGE2/results/s2_fs1_recorded_model_shots.json | `QGD_Delta_Reproducibility/results/finite_shot/finite_shot_setupB.json` → by_shots.10000.{mean,sd,n_realisations,wrong_total,wrong_rate} | Table 5; Figure 5b | VERIFIED |
| FS-B3 | §6 | Engineering check outside the protocol (setup-B code path, 100,000 shots, one realisation) | gave 131 certificates (1 incorrect) | registry: "Engineering check (setup-B code path, 100,000 shots, one realisation): certified / incorrect" [VERIFIED]; original record: `analysis/STAGE2/results/s2_fs1_engineering_check.json` → shots_100000_rep0.{n_cert,n_wrong} | QGD_Delta_Reproducibility/scripts/extract_stage2_supplementary.py | `analysis/STAGE2/scripts/s2_shots_check.py` | analysis/STAGE2/results/s2_fs1_engineering_check.json | `QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json` → FS1_engineering_check.shots_100000_rep0.{n_cert,n_wrong} | — | VERIFIED |
| FS-C1 | §6 | Setup C, QGD-Δ, validation-loss selection (20 draws, one 1,000-shot realisation each) | QGD-Δ certified 11.6 ± 5.0 pairs (range 3–21; 70 incorrect, 30.2% of pooled certificates) under validation-loss selection | registry: "Setup C (Stage-2 FS2), QGD-Δ, validation-loss: mean ± SD; pooled incorrect rate" [VERIFIED]; original record: `analysis/STAGE2/results/s2_summary.json` → FS2.MSE_Q.shot_cert; independent recount: recount of main/dNN_Q.json shots[0] | QGD_Delta_Reproducibility/scripts/extract_stage2_supplementary.py | `QGD_Delta_Reproducibility/scripts/extract_stage2_supplementary.py:51`; `analysis/STAGE2/scripts/s2_main.py:19`; `analysis/STAGE2/scripts/s2_run.py:36`; `analysis/STAGE2/scripts/s2_run.py:74`; `analysis/STAGE2/scripts/s2_common.py:40` | analysis/STAGE2/results/main/dNN_Q.json (arms.<arm>.shots[0]) | `QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json` → FS2.MSE_Q.{shot_cert,wrong_total,wrong_rate} | Table 5c; Figure 5c | VERIFIED |
| FS-C2 | §6 | Setup C, QGD-Δ, decision-aligned selection | 19.6 ± 9.7 (range 5–34; 48 incorrect, 12.2%) under decision-aligned selection | registry: "Setup C (Stage-2 FS2), QGD-Δ, decision-aligned: mean ± SD; pooled incorrect rate" [VERIFIED]; independent recount: recount of main/dNN_Q.json shots[0] | QGD_Delta_Reproducibility/scripts/extract_stage2_supplementary.py | `QGD_Delta_Reproducibility/scripts/extract_stage2_supplementary.py:51`; `analysis/STAGE2/scripts/s2_main.py:19` | analysis/STAGE2/results/main/dNN_Q.json | `QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json` → FS2.PD_Q.{shot_cert,wrong_total,wrong_rate} | Table 5c; Figure 5c | VERIFIED |
| FS-C3 | §6 | Setup C, C11 ⊕ Q, both criteria | C11 ⊕ Q certified 11.7 ± 6.1 (20.2% incorrect) and 16.8 ± 7.4 (14.6%) | registry: "Setup C, C11 ⊕ Q, validation-loss: mean ± SD; pooled incorrect rate" [VERIFIED]; independent recount: recount of main/dNN_C11+Q.json shots[0] | QGD_Delta_Reproducibility/scripts/extract_stage2_supplementary.py | `QGD_Delta_Reproducibility/scripts/extract_stage2_supplementary.py:51` | analysis/STAGE2/results/main/dNN_C11+Q.json | `QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json` → FS2.{MSE,PD}_C11+Q.{shot_cert,wrong_rate} | Table 5c | VERIFIED |
| FS-C4 | §6 | Setup C: all draws below B0 in every arm | All 20 draws fell below B0 in every arm | independent recount: recount of shots[0] in the 80 per-draw files | QGD_Delta_Reproducibility/scripts/extract_stage2_supplementary.py | `QGD_Delta_Reproducibility/scripts/extract_stage2_supplementary.py:51` | analysis/STAGE2/results/main/dNN_{Q,C11+Q}.json | `QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json` → FS2.{MSE,PD}_{Q,C11+Q}.n_below_B0 | Table 5c | VERIFIED |
| FS-ALL | Abstract | Abstract: all three finite-shot setups below B0 at 1,000 shots | certification fell below B0 in all three finite-shot setups | no registry row; traced directly | QGD_Delta_Reproducibility/scripts/reproduce_finite_shot.py; QGD_Delta_Reproducibility/scripts/extract_stage2_supplementary.py | `QGD_Delta_Reproducibility/src/finite_shot.py:28`; `QGD_Delta_Reproducibility/src/finite_shot.py:40`; `QGD_Delta_Reproducibility/scripts/extract_stage2_supplementary.py:51` | a4_finite_shot_repeats.json; s2_fs1_recorded_model_shots.json; main/dNN_Q.json | `QGD_Delta_Reproducibility/results/finite_shot/finite_shot_setupA.json` → FA.n_below_B0; FB.by_shots.1000.max; SUP.FS2.{MSE,PD}_Q.n_below_B0 | Tables 5, 5c; Figure 5 | VERIFIED |

### G. Robustness and secondary analyses

| ID | Manuscript Section | Claim | Value | Evidence Source | Script | Function | Input | Output | Table/Figure | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| R01 | §7.1 | PBE/SZ: QGD-Δ − B0 and exact Holm p | +25 [9, 42] at PBE/SZ (exact Holm p = 0.0093) | registry: "PBE/SZ: QGD-Δ − B0 [CI]" [VERIFIED]; original record: `analysis/QML/results/qml_results.json` → tests.PBE/SZ.B0.{diff,ci95} (p: exact only in package) | QGD_Delta_Reproducibility/scripts/reproduce_main_result.py | `QGD_Delta_Reproducibility/src/certification.py:27`; `analysis/S1/scripts/s1_qm9.py:184`; `analysis/S1/scripts/s1_qm9.py:172`; `analysis/QML/scripts/qml_eval.py:34`; `QGD_Delta_Reproducibility/src/data_loading.py:33`; `QGD_Delta_Reproducibility/src/statistics.py:24`; `analysis/QML/scripts/qml_eval.py:61`; `QGD_Delta_Reproducibility/src/statistics.py:53`; `QGD_Delta_Reproducibility/src/statistics.py:37`; `QGD_Delta_Reproducibility/src/statistics.py:53`; `QGD_Delta_Reproducibility/src/statistics.py:20` | analysis/E0/data/qm9_molecules.csv; analysis/QML/data/preds_<model>.npz (stored per-molecule Δ-predictions); analysis/QML/data/features_ideal.npz (index U) | `QGD_Delta_Reproducibility/results/statistics/main_tests.json` → tests.PBE/SZ.B0.{diff,ci95,p_holm_exact} | Table 6 (panel A) | VERIFIED |
| R02 | §7.1 | PBE/DZP: QGD-Δ − B0 and exact Holm p | +52 [30, 74] at PBE/DZP (p = 1.4 × 10⁻⁵) | registry: "PBE/DZP: QGD-Δ − B0 [CI]" [VERIFIED]; original record: `analysis/QML/results/qml_results.json` → tests.PBE/DZP.B0 | QGD_Delta_Reproducibility/scripts/reproduce_main_result.py | `QGD_Delta_Reproducibility/src/certification.py:27`; `analysis/S1/scripts/s1_qm9.py:184`; `analysis/S1/scripts/s1_qm9.py:172`; `analysis/QML/scripts/qml_eval.py:34`; `QGD_Delta_Reproducibility/src/data_loading.py:33`; `QGD_Delta_Reproducibility/src/statistics.py:24`; `analysis/QML/scripts/qml_eval.py:61`; `QGD_Delta_Reproducibility/src/statistics.py:53`; `QGD_Delta_Reproducibility/src/statistics.py:37`; `QGD_Delta_Reproducibility/src/statistics.py:53`; `QGD_Delta_Reproducibility/src/statistics.py:20` | analysis/E0/data/qm9_molecules.csv; analysis/QML/data/preds_<model>.npz (stored per-molecule Δ-predictions); analysis/QML/data/features_ideal.npz (index U) | `QGD_Delta_Reproducibility/results/statistics/main_tests.json` → tests.PBE/DZP.B0.{diff,ci95,p_holm_exact} | Table 6 (panel A) | VERIFIED |
| R03 | §7.1 | B3LYP/TZP: reversal of QGD-Δ − B0 | -24 [-45, -3] (p = 0.037), with QGD-Δ certifying 806 pairs against 830 for B0 | registry: "B3LYP/TZP: QGD-Δ − B0 [CI]" [VERIFIED]; original record: `analysis/QML/results/qml_results.json` → tests.B3LYP/TZP.B0; models.{Q1,B0}.B3LYP/TZP.GM.n_cert | QGD_Delta_Reproducibility/scripts/reproduce_main_result.py | `QGD_Delta_Reproducibility/src/certification.py:27`; `analysis/S1/scripts/s1_qm9.py:184`; `analysis/S1/scripts/s1_qm9.py:172`; `analysis/QML/scripts/qml_eval.py:34`; `QGD_Delta_Reproducibility/src/data_loading.py:33`; `QGD_Delta_Reproducibility/src/statistics.py:24`; `analysis/QML/scripts/qml_eval.py:61`; `QGD_Delta_Reproducibility/src/statistics.py:53`; `QGD_Delta_Reproducibility/src/statistics.py:37`; `QGD_Delta_Reproducibility/src/statistics.py:53`; `QGD_Delta_Reproducibility/src/statistics.py:20` | analysis/E0/data/qm9_molecules.csv; analysis/QML/data/preds_<model>.npz (stored per-molecule Δ-predictions); analysis/QML/data/features_ideal.npz (index U) | `QGD_Delta_Reproducibility/results/statistics/main_tests.json` → tests.B3LYP/TZP.B0.{diff,ci95,p_holm_exact}; main_results models.{Q1,B0}.B3LYP/TZP.n_cert | Table 6 (panel A) | VERIFIED |
| R04 | Abstract | Abstract: reversal at B3LYP/TZP | the gain over B0 reversed (-24) | registry: "B3LYP/TZP: QGD-Δ − B0 [CI]" [VERIFIED]; original record: `analysis/QML/results/qml_results.json` → tests.B3LYP/TZP.B0.diff | QGD_Delta_Reproducibility/scripts/reproduce_main_result.py | `QGD_Delta_Reproducibility/src/statistics.py:24`; `analysis/QML/scripts/qml_eval.py:61`; `QGD_Delta_Reproducibility/src/statistics.py:53` | analysis/E0/data/qm9_molecules.csv; analysis/QML/data/preds_<model>.npz (stored per-molecule Δ-predictions); analysis/QML/data/features_ideal.npz (index U) | `QGD_Delta_Reproducibility/results/statistics/main_tests.json` → tests.B3LYP/TZP.B0.diff | Table 6 (panel A) | VERIFIED |
| R05 | §7.1 | QGD-Δ − MF at the three secondary levels | (QGD-Δ - MF: -8, -19 and -45 at PBE/SZ, PBE/DZP and B3LYP/TZP) | original record: `analysis/QML/results/qml_results.json` → tests.<level>.B5MF.diff | QGD_Delta_Reproducibility/scripts/reproduce_main_result.py | `QGD_Delta_Reproducibility/src/statistics.py:24`; `analysis/QML/scripts/qml_eval.py:61`; `QGD_Delta_Reproducibility/src/statistics.py:53` | analysis/E0/data/qm9_molecules.csv; analysis/QML/data/preds_<model>.npz (stored per-molecule Δ-predictions); analysis/QML/data/features_ideal.npz (index U) | `QGD_Delta_Reproducibility/results/statistics/main_tests.json` → tests.{PBE/SZ,PBE/DZP,B3LYP/TZP}.B5MF.diff | Table 6 (panel A) | VERIFIED |
| R06 | §7.2 | 200 CAL/TEST re-splits with the frozen models | QGD-Δ certified 380 ± 37, B0 255 ± 53 and MF 338 ± 37 (QGD-Δ - MF mean +41.7, 2.5–97.5% range [-35.1, 110.1]) | registry: "200 CAL/TEST re-splits: QGD-Δ / B0 / MF mean" [VERIFIED]; original record: `analysis/STAGE1_AUDIT/results/a3b_resplit.json` → models.{Q1,B0,B5MF}.{cert_mean,cert_sd}; diffs.Q1-B5MF | QGD_Delta_Reproducibility/scripts/reproduce_controls.py | `analysis/STAGE1_AUDIT/scripts/a3b_resplit.py:50` | analysis/QML/data/preds_<model>.npz; frozen certification graphs | `QGD_Delta_Reproducibility/results/controls/controls.json` → robustness.calibration_test_resplits_200.{Q1,B0,B5MF}.{cert_mean,cert_sd}; a3b_resplit diffs.Q1-B5MF | Table 6 (panel B) | VERIFIED |
| R07 | §7.2 | Calibration-graph bootstrap (2,000 resamples) | QGD-Δ - B0 +93 [-25, 244] and QGD-Δ - MF -2 [-118, 115] | registry: "Calibration-graph bootstrap: QGD-Δ − B0 / QGD-Δ − MF mean [2.5%, 97.5%]" [VERIFIED]; original record: `analysis/STAGE1_AUDIT/results/a3_statistics.json` → calibration_resampling.diffs | QGD_Delta_Reproducibility/scripts/reproduce_controls.py | `analysis/STAGE1_AUDIT/scripts/a3_statistics.py:79` | analysis/STAGE1_AUDIT/results/a2_cert_<model>.npz | `QGD_Delta_Reproducibility/results/controls/controls.json` → robustness.calibration_bootstrap.{Q1-B0,Q1-B5MF}.{mean,q025,q975} | Table 6 (panel B) | VERIFIED |
| R08 | §7.2 | External set X1 (graphs, pairs, heavy atoms; certificates of all models) | (40 graphs, 79 pairs, 10–14 heavy atoms), QGD-Δ certified 3 pairs and B0 4 (MF 17 with 2 incorrect and coverage 0.75; WL 8; fingerprint 7; gradient boosting 11) | registry: "External X1: B0 / QGD-Δ / MF / WL / fingerprint / GB certificates" [VERIFIED] | QGD_Delta_Reproducibility/scripts/generate_tables.py (read-only) | `analysis/QML/scripts/qml_external.py:62`; `analysis/QML/scripts/qml_external.py:132`; `analysis/S2/scripts/s2_main.py:179` | analysis/S2/data/x1_molecules.csv | `analysis/QML/results/qml_external.json` → sets.X1A.<model>.GM.{n_cert,n_wrong,graph_coverage}; sets.X1A.<model>.{n_test_graphs,n_test_edges}; qubits_x.{min,max} (computed over X1 ∪ X2); X1 molecules: analysis/S2/data/x1_molecules.csv | Table 6 (panel B) | CONFLICT (heavy-atom range 8–14 vs stored X1 range 10–14; C-3); certificate counts, coverage, 40/79: STORED-RESULT PROVENANCE |
| R09 | §7.2 | External set X2 (C8H8, W1-F12 reference): certificates | QGD-Δ certified 211 (1 incorrect) and B0 180 (2 incorrect), with MF 403 (8 incorrect), WL 552, fingerprint 535 and gradient boosting 531 | registry: "External X2 (C8H8): B0 / QGD-Δ certified (incorrect)" [VERIFIED] | QGD_Delta_Reproducibility/scripts/generate_tables.py (read-only) | `analysis/QML/scripts/qml_external.py:62` | analysis/S2/data/x2_molecules.csv | `analysis/QML/results/qml_external.json` → sets.X2ALL.<model>.GM.{n_cert,n_wrong} | Table 6 (panel B) | PARTIALLY TRACEABLE (STORED-RESULT PROVENANCE; consistent with rest_run.log and the S2 B0 record) |
| R10 | §7.3 | Low-data n = 4,000, validation-loss: QGD-Δ − MF | (-59.8 [-97, -22], Holm p = 0.032) | registry: "Low-data n = 4000, validation-loss: Q − MF CI and Holm p" [VERIFIED]; original record: `analysis/STAGE2/results/s2_summary.json` → lowdata.4000.MSE.Q-MF | QGD_Delta_Reproducibility/scripts/extract_stage2_supplementary.py | `analysis/STAGE2/scripts/s2_lowdata.py`; `analysis/STAGE2/scripts/s2_common.py:34`; `analysis/STAGE2/scripts/s2_analysis.py:81`; `analysis/STAGE2/scripts/s2_analysis.py:52`; `analysis/STAGE2/scripts/s2_analysis.py:30`; `analysis/STAGE2/scripts/s2_analysis.py:36`; `analysis/STAGE2/scripts/s2_analysis.py:23` | analysis/STAGE2/results/lowdata/nN_dNN_<rep>.json | `QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json` → lowdata.4000.MSE.Q-MF.{mean,ci95,p_holm} | Table 6c | VERIFIED |
| R11 | §7.3 | Low-data: QGD-Δ − MF decisions over the six size × criterion combinations | inconclusive at five of the six size × criterion combinations and negative at n = 4,000 under validation-loss selection | registry: "Low-data n = 800, validation-loss: Q − MF mean; decision" [VERIFIED] | QGD_Delta_Reproducibility/scripts/extract_stage2_supplementary.py | `analysis/STAGE2/scripts/s2_analysis.py:81`; `analysis/STAGE2/scripts/s2_analysis.py:52`; `analysis/STAGE2/scripts/s2_analysis.py:30`; `analysis/STAGE2/scripts/s2_analysis.py:36`; `analysis/STAGE2/scripts/s2_analysis.py:23` | analysis/STAGE2/results/lowdata/ | `QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json` → lowdata.<n>.<arm>.Q-MF.decision | Table 6c | VERIFIED |
| R12 | §7.3 | Low-data: QGD-Δ − C11 supported at all sizes under decision-aligned selection | QGD-Δ - C11 was supported at all three sizes under decision-aligned selection | registry: "Low-data, decision-aligned: sizes with Q − C11 supported" [VERIFIED]; original record: `analysis/STAGE2/results/s2_summary.json` → lowdata.<n>.PD.Q-C11.decision | QGD_Delta_Reproducibility/scripts/extract_stage2_supplementary.py | `analysis/STAGE2/scripts/s2_analysis.py:81`; `analysis/STAGE2/scripts/s2_analysis.py:52`; `analysis/STAGE2/scripts/s2_analysis.py:30`; `analysis/STAGE2/scripts/s2_analysis.py:36`; `analysis/STAGE2/scripts/s2_analysis.py:23` | analysis/STAGE2/results/lowdata/ | `QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json` → lowdata.<n>.PD.Q-C11.decision | Table 6c | VERIFIED |
| R13 | §7.3 | Molecular strata: QGD-Δ − MF negative in every stratum; none supported | the QGD-Δ - MF point estimate was negative in every stratum and no stratum met the pre-specified support criterion | registry: "Molecular strata: Q − MF negative in all 5 strata; none supported" [VERIFIED]; original record: `analysis/STAGE2/results/s2_summary.json` → strata | QGD_Delta_Reproducibility/scripts/extract_stage2_supplementary.py | `analysis/STAGE2/scripts/s2_analysis.py:210` | analysis/STAGE2/results/main/dNN_<rep>.npz (per-edge certificates) | `QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json` → strata.<s>.{Q-MF.mean, *.supported} | Table 6d | VERIFIED |

## Part B — evidence-registry rows (independent re-check)

| ID | Manuscript Section | Claim | Value | Evidence Source | Script | Function | Input | Output | Table/Figure | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| REG-001 | §3.1 | [A] Molecules after the join (none dropped) | 133,055 | original: `analysis/STAGE1_AUDIT/results/a1_dataset_recount.json` (value 133055) | reproduce_main_result.py | see Part A D01 | analysis/STAGE1_AUDIT/results/a1_dataset_recount.json | `QGD_Delta_Reproducibility/results/main_results/main_results.json` | Table 1 | VERIFIED — derived: sum of dataset.{TRAIN,CAL,TEST}.n_molecules |
| REG-002 | §3.1, Table 1 | [A] TRAIN formulas / molecules | 127 / 34,610 | original: `analysis/STAGE1_AUDIT/results/a1_dataset_recount.json` (value [127, 34610]) | reproduce_main_result.py | see Part A D03TR | analysis/STAGE1_AUDIT/results/a1_dataset_recount.json | `QGD_Delta_Reproducibility/results/main_results/main_results.json` | Table 1; Figure 2a | VERIFIED |
| REG-003 | §3.1, Table 1 | [A] CAL formulas / molecules | 219 / 52,532 | original: `analysis/STAGE1_AUDIT/results/a1_dataset_recount.json` (value [219, 52532]) | reproduce_main_result.py | see Part A D03CA | analysis/STAGE1_AUDIT/results/a1_dataset_recount.json | `QGD_Delta_Reproducibility/results/main_results/main_results.json` | Table 1; Figure 2a | VERIFIED |
| REG-004 | §3.1, Table 1 | [A] TEST formulas / molecules | 271 / 45,913 | original: `analysis/STAGE1_AUDIT/results/a1_dataset_recount.json` (value [271, 45913]) | reproduce_main_result.py | see Part A D03TE | analysis/STAGE1_AUDIT/results/a1_dataset_recount.json | `QGD_Delta_Reproducibility/results/main_results/main_results.json` | Table 1; Figure 2a | VERIFIED |
| REG-005 | §3.1, Table 1 | [A] CAL graphs / pairs | 143 / 1,197 | original: `analysis/STAGE1_AUDIT/results/a1_dataset_recount.json` (value [143, 1197]) | reproduce_main_result.py | see Part A D04 | analysis/STAGE1_AUDIT/results/a1_dataset_recount.json | `QGD_Delta_Reproducibility/results/main_results/main_results.json` | Table 1; Figure 2a | VERIFIED |
| REG-006 | Abstract, §3.1, Table 1 | [A] TEST graphs / pairs / molecules | 181 / 1,534 / 2,749 | original: `analysis/STAGE1_AUDIT/results/a1_dataset_recount.json` (value [181, 1534, 2749]) | reproduce_main_result.py | see Part A D05, D06 | analysis/STAGE1_AUDIT/results/a1_dataset_recount.json | `QGD_Delta_Reproducibility/results/main_results/main_results.json` | Table 1; Table 1; Figure 2a | VERIFIED |
| REG-007 | §3.4 | [A] GFN2-xTB level check: median \|Δ\| per molecule, within-formula centred (classical S2 analysis) | 0.0016 kcal/mol (RMS 0.021; 34,593 molecules) | original: `analysis/S2/data/qm9_xtb_tblite.csv + analysis/E0/data/qm9_molecules.csv` | trace_xtb_level_check.py | see Part A D08 | analysis/S2/data/qm9_xtb_tblite.csv + analysis/E0/data/qm9_molecules.csv | `QGD_Delta_Reproducibility/results/provenance/xtb_level_check.json` | Table 6 (panel B) | PARTIALLY TRACEABLE — no original record (post-hoc derivation) |
| REG-008 | §4.1–4.2, Tables 2–3 | [B] B0 (original certifier): certified / incorrect (GFN2-xTB) | 287 / 2 | original: `analysis/QML/results/qml_results.json` (value [287, 2]) | reproduce_main_result.py | see Part A F01 | analysis/QML/results/qml_results.json | `QGD_Delta_Reproducibility/results/main_results/main_results.json` | Table 2; Figure 3 | VERIFIED |
| REG-009 | Tables 2–3 | [B] B0 (original certifier): graph coverage | 0.934 | original: `analysis/QML/results/qml_results.json` (value 0.9337016574585635) | reproduce_main_result.py | see Part A F08 | analysis/QML/results/qml_results.json | `QGD_Delta_Reproducibility/results/main_results/main_results.json` | Table 2 | VERIFIED |
| REG-010 | §4.1–4.2, Tables 2–3 | [B] QGD-Δ: certified / incorrect (GFN2-xTB) | 352 / 0 | original: `analysis/QML/results/qml_results.json` (value [352, 0]) | reproduce_main_result.py | see Part A F02 | analysis/QML/results/qml_results.json | `QGD_Delta_Reproducibility/results/main_results/main_results.json` | Table 2; Figure 3 | VERIFIED |
| REG-011 | Tables 2–3 | [B] QGD-Δ: graph coverage | 0.961 | original: `analysis/QML/results/qml_results.json` (value 0.9613259668508287) | reproduce_main_result.py | `QGD_Delta_Reproducibility/src/preprocessing.py:14`; `QGD_Delta_Reproducibility/src/certification.py:27`; `QGD_Delta_Reproducibility/src/statistics.py:24`; `QGD_Delta_Reproducibility/src/statistics.py:37`; `QGD_Delta_Reproducibility/src/statistics.py:53` | analysis/QML/results/qml_results.json | `QGD_Delta_Reproducibility/results/main_results/main_results.json` | — | VERIFIED |
| REG-012 | §4.1–4.2, Tables 2–3 | [B] Mean-field control: certified / incorrect (GFN2-xTB) | 358 / 0 | original: `analysis/QML/results/qml_results.json` (value [358, 0]) | reproduce_main_result.py | `QGD_Delta_Reproducibility/src/preprocessing.py:14`; `QGD_Delta_Reproducibility/src/certification.py:27`; `QGD_Delta_Reproducibility/src/statistics.py:24`; `QGD_Delta_Reproducibility/src/statistics.py:37`; `QGD_Delta_Reproducibility/src/statistics.py:53` | analysis/QML/results/qml_results.json | `QGD_Delta_Reproducibility/results/main_results/main_results.json` | — | VERIFIED |
| REG-013 | Tables 2–3 | [B] Mean-field control: graph coverage | 0.928 | original: `analysis/QML/results/qml_results.json` (value 0.9281767955801105) | reproduce_main_result.py | see Part A M05 | analysis/QML/results/qml_results.json | `QGD_Delta_Reproducibility/results/main_results/main_results.json` | Table 3 | VERIFIED |
| REG-014 | §4.1–4.2, Tables 2–3 | [B] WL kernel: certified / incorrect (GFN2-xTB) | 523 / 0 | original: `analysis/QML/results/qml_results.json` (value [523, 0]) | reproduce_main_result.py | see Part A K01 | analysis/QML/results/qml_results.json | `QGD_Delta_Reproducibility/results/main_results/main_results.json` | Table 3; Figure 3 | VERIFIED |
| REG-015 | Tables 2–3 | [B] WL kernel: graph coverage | 0.961 | original: `analysis/QML/results/qml_results.json` (value 0.9613259668508287) | reproduce_main_result.py | see Part A K08 | analysis/QML/results/qml_results.json | `QGD_Delta_Reproducibility/results/main_results/main_results.json` | Table 3 | VERIFIED |
| REG-016 | §4.1–4.2, Tables 2–3 | [B] Fingerprint kernel: certified / incorrect (GFN2-xTB) | 505 / 1 | original: `analysis/QML/results/qml_results.json` (value [505, 1]) | reproduce_main_result.py | see Part A K02 | analysis/QML/results/qml_results.json | `QGD_Delta_Reproducibility/results/main_results/main_results.json` | Table 3; Figure 3 | VERIFIED |
| REG-017 | Tables 2–3 | [B] Fingerprint kernel: graph coverage | 0.906 | original: `analysis/QML/results/qml_results.json` (value 0.9060773480662984) | reproduce_main_result.py | `QGD_Delta_Reproducibility/src/preprocessing.py:14`; `QGD_Delta_Reproducibility/src/certification.py:27`; `QGD_Delta_Reproducibility/src/statistics.py:24`; `QGD_Delta_Reproducibility/src/statistics.py:37`; `QGD_Delta_Reproducibility/src/statistics.py:53` | analysis/QML/results/qml_results.json | `QGD_Delta_Reproducibility/results/main_results/main_results.json` | — | VERIFIED |
| REG-018 | §4.1–4.2, Tables 2–3 | [B] Gradient boosting: certified / incorrect (GFN2-xTB) | 615 / 0 | original: `analysis/QML/results/qml_results.json` (value [615, 0]) | reproduce_main_result.py | `QGD_Delta_Reproducibility/src/preprocessing.py:14`; `QGD_Delta_Reproducibility/src/certification.py:27`; `QGD_Delta_Reproducibility/src/statistics.py:24`; `QGD_Delta_Reproducibility/src/statistics.py:37`; `QGD_Delta_Reproducibility/src/statistics.py:53` | analysis/QML/results/qml_results.json | `QGD_Delta_Reproducibility/results/main_results/main_results.json` | — | VERIFIED |
| REG-019 | Tables 2–3 | [B] Gradient boosting: graph coverage | 0.956 | original: `analysis/QML/results/qml_results.json` (value 0.9558011049723757) | reproduce_main_result.py | `QGD_Delta_Reproducibility/src/preprocessing.py:14`; `QGD_Delta_Reproducibility/src/certification.py:27`; `QGD_Delta_Reproducibility/src/statistics.py:24`; `QGD_Delta_Reproducibility/src/statistics.py:37`; `QGD_Delta_Reproducibility/src/statistics.py:53` | analysis/QML/results/qml_results.json | `QGD_Delta_Reproducibility/results/main_results/main_results.json` | — | VERIFIED |
| REG-020 | §4.1–4.2, Tables 2–3 | [B] Shuffled-label control: certified / incorrect (GFN2-xTB) | 200 / 3 | original: `analysis/QML/results/qml_results.json` (value [200, 3]) | reproduce_main_result.py | see Part A M08 | analysis/QML/results/qml_results.json | `QGD_Delta_Reproducibility/results/main_results/main_results.json` | Table 3 | VERIFIED |
| REG-021 | Tables 2–3 | [B] Shuffled-label control: graph coverage | 0.945 | original: `analysis/QML/results/qml_results.json` (value 0.9447513812154696) | reproduce_main_result.py | `QGD_Delta_Reproducibility/src/preprocessing.py:14`; `QGD_Delta_Reproducibility/src/certification.py:27`; `QGD_Delta_Reproducibility/src/statistics.py:24`; `QGD_Delta_Reproducibility/src/statistics.py:37`; `QGD_Delta_Reproducibility/src/statistics.py:53` | analysis/QML/results/qml_results.json | `QGD_Delta_Reproducibility/results/main_results/main_results.json` | — | VERIFIED |
| REG-022 | §4.1–4.2, Tables 2–3 | [B] Random-feature control: certified / incorrect (GFN2-xTB) | 208 / 2 | original: `analysis/QML/results/qml_results.json` (value [208, 2]) | reproduce_main_result.py | `QGD_Delta_Reproducibility/src/preprocessing.py:14`; `QGD_Delta_Reproducibility/src/certification.py:27`; `QGD_Delta_Reproducibility/src/statistics.py:24`; `QGD_Delta_Reproducibility/src/statistics.py:37`; `QGD_Delta_Reproducibility/src/statistics.py:53` | analysis/QML/results/qml_results.json | `QGD_Delta_Reproducibility/results/main_results/main_results.json` | — | VERIFIED |
| REG-023 | Tables 2–3 | [B] Random-feature control: graph coverage | 0.945 | original: `analysis/QML/results/qml_results.json` (value 0.9447513812154696) | reproduce_main_result.py | `QGD_Delta_Reproducibility/src/preprocessing.py:14`; `QGD_Delta_Reproducibility/src/certification.py:27`; `QGD_Delta_Reproducibility/src/statistics.py:24`; `QGD_Delta_Reproducibility/src/statistics.py:37`; `QGD_Delta_Reproducibility/src/statistics.py:53` | analysis/QML/results/qml_results.json | `QGD_Delta_Reproducibility/results/main_results/main_results.json` | — | VERIFIED |
| REG-024 | Abstract, §4.1 | [B] QGD-Δ − B0: difference and 95% graph-cluster bootstrap CI | +65 [39, 92] | original: `analysis/QML/results/qml_results.json` (value [65.0, 39.0, 92.0]) | reproduce_main_result.py | see Part A F03 | analysis/QML/results/qml_results.json | `QGD_Delta_Reproducibility/results/statistics/main_tests.json` | Table 2; Figure 3 | VERIFIED |
| REG-025 | §4.1 | [B] QGD-Δ − B0: graphs better / worse | 67 / 23 | original: `analysis/QML/results/qml_results.json` (value [67, 23]) | reproduce_main_result.py | see Part A F07 | analysis/QML/results/qml_results.json | `QGD_Delta_Reproducibility/results/statistics/main_tests.json` | Table 2 | VERIFIED |
| REG-026 | §3.14, Table 2 | [B] QGD-Δ − B0: historical Holm p (10⁴ Monte-Carlo permutations; resolution floor) | 0.0005 | original: `analysis/QML/results/qml_results.json` (value 0.0004999500049995) | reproduce_main_result.py | see Part A F06 | analysis/QML/results/qml_results.json | `QGD_Delta_Reproducibility/results/statistics/main_tests.json` | Table 2 | VERIFIED |
| REG-027 | Abstract, §3.14, §4.1 | [B] QGD-Δ − B0: exact sign-flip p (raw / Holm over 5 comparators) | 2.20e-06 / 4.39e-06 | original: `analysis/STAGE1_AUDIT/results/a2_cert_*.npz (certificates)` | exact_signflip_check.py | see Part A F04, F05 | analysis/STAGE1_AUDIT/results/a2_cert_*.npz (certificates) | `QGD_Delta_Reproducibility/results/statistics/exact_signflip.json` | Table 2; Table 2; Figure 3 | PARTIALLY TRACEABLE — value tokens not found verbatim in manuscript text: ['2.20e-06']; no original record (post-hoc derivation) |
| REG-028 | §3.14 | [B] Exact p consistent with the Stage-1 10⁶-permutation bound (raw p ≤ 1.0 × 10⁻⁶ floor is a bound; exact raw p ≥ floor) | 2.20e-06 vs floor 1.0e-06 | original: `analysis/STAGE1_AUDIT/results/a3_statistics.json` (value 1) | exact_signflip_check.py | `QGD_Delta_Reproducibility/src/statistics.py:20`; `QGD_Delta_Reproducibility/src/statistics.py:37`; `QGD_Delta_Reproducibility/src/statistics.py:53` | analysis/STAGE1_AUDIT/results/a3_statistics.json | `QGD_Delta_Reproducibility/results/statistics/exact_signflip.json` | — | VERIFIED — boolean / status flag encoded as 0/1 (flag checked by the registry builder); value tokens not found verbatim in manuscript text: ['2.20e-06', '1.0e-06'] |
| REG-029 | §4.1 | [B] B0 → QGD-Δ: TEST reference molecules still needed | 2,256 → 2,155 | original: `analysis/QML/results/qml_results.json` (value [2256, 2155]) | reproduce_main_result.py | see Part A F09 | analysis/QML/results/qml_results.json | `QGD_Delta_Reproducibility/results/main_results/main_results.json` | Table 2 | VERIFIED |
| REG-030 | §4.1 | [B] B0 → QGD-Δ: median bound (kcal/mol) | 10.56 → 11.49 | original: `analysis/QML/results/qml_results.json` (value [10.561504820730482, 11.488566397614674]) | reproduce_main_result.py | see Part A F11 | analysis/QML/results/qml_results.json | `QGD_Delta_Reproducibility/results/main_results/main_results.json` | Table 2 | VERIFIED |
| REG-031 | §3.14 | [B] 0 vs 2 incorrect certificates: exact binomial p (descriptive only) | 0.5 | original: `analysis/STAGE1_AUDIT/results/a3_statistics.json` (value 0.5) | — | see Part A F12 | analysis/STAGE1_AUDIT/results/a3_statistics.json | `analysis/STAGE1_AUDIT/results/a3_statistics.json` | — | PARTIALLY TRACEABLE — package and original source are the same file (self-comparison; single recorded source) |
| REG-032 | Abstract, §4.2 | [C] QGD-Δ − MF: difference, CI, exact Holm p | −6 [-26, 14], p = 0.622 | original: `analysis/QML/results/qml_results.json` (value [-6.0, -26.0, 14.0]) | reproduce_main_result.py | see Part A M01 | analysis/QML/results/qml_results.json | `QGD_Delta_Reproducibility/results/statistics/main_tests.json` | Table 3; Figure 3 | VERIFIED |
| REG-033 | §4.2 | [C] QGD-Δ − MF exact p agrees with the Stage-1 10⁶-permutation estimate | 0.622 | original: `analysis/STAGE1_AUDIT/results/a3_statistics.json` (value 0.6220843779156221) | exact_signflip_check.py | see Part A M02 | analysis/STAGE1_AUDIT/results/a3_statistics.json | `QGD_Delta_Reproducibility/results/statistics/exact_signflip.json` | Table 3 | VERIFIED — exact p 0.622411 vs Monte-Carlo estimate 0.622084 (10⁶ sign flips): difference 0.000326 ≤ 3 Monte-Carlo SE (0.001455); agreement within simulation error, not a conflict |
| REG-034 | Abstract, §4.2 | [C] Pearson r of QGD-Δ and MF predictions: molecule level (2,749) / pair level (1,534) | 0.85 / 0.73 | original: `analysis/STAGE1_AUDIT/results/a3_statistics.json` (value [0.8546410216603233, 0.7257238576198053]) | reproduce_main_result.py | see Part A M03, M04 | analysis/STAGE1_AUDIT/results/a3_statistics.json | `QGD_Delta_Reproducibility/results/main_results/main_results.json` | Table 3 (notes) | VERIFIED |
| REG-035 | §4.2 | [C] Interaction off (U = 0): certified / incorrect / coverage | 418 / 1 / 0.928 | original: `analysis/STAGE1_AUDIT/results/a5_failure_first.json` (value [418, 1, 0.9281767955801105]) | reproduce_controls.py | see Part A M06 | analysis/STAGE1_AUDIT/results/a5_failure_first.json | `QGD_Delta_Reproducibility/results/controls/controls.json` | Table 3 | VERIFIED |
| REG-036 | §4.2 | [C] U0 − QGD-Δ: difference and CI | +66 [43, 90] | original: `analysis/STAGE1_AUDIT/results/a5_failure_first.json` (value [66.0, 43.0, 90.0]) | reproduce_controls.py | `QGD_Delta_Reproducibility/scripts/reproduce_controls.py` | analysis/STAGE1_AUDIT/results/a5_failure_first.json | `QGD_Delta_Reproducibility/results/controls/controls.json` | — | VERIFIED |
| REG-037 | §4.2 | [C] C11 composition/bond-count descriptors: certified / incorrect | 353 / 2 | original: `analysis/STAGE1_AUDIT/results/a5_failure_first.json` (value [353, 2]) | reproduce_controls.py | see Part A M07 | analysis/STAGE1_AUDIT/results/a5_failure_first.json | `QGD_Delta_Reproducibility/results/controls/controls.json` | Table 3 | VERIFIED |
| REG-038 | §4.4 | [C] Feature-block ablation, excitation-number block only: QGD-Δ / MF | 76 / 230 | original: `analysis/STAGE1_AUDIT/results/a5_failure_first.json` (value [76, 230]) | reproduce_controls.py | see Part A M10 | analysis/STAGE1_AUDIT/results/a5_failure_first.json | `QGD_Delta_Reproducibility/results/controls/controls.json` | Table 6 (panel B) — see note | VERIFIED |
| REG-039 | §4.4 | [C] Feature-block ablation, element block only: QGD-Δ / MF | 349 / 302 | original: `analysis/STAGE1_AUDIT/results/a5_failure_first.json` (value [349, 302]) | reproduce_controls.py | `QGD_Delta_Reproducibility/scripts/reproduce_controls.py` | analysis/STAGE1_AUDIT/results/a5_failure_first.json | `QGD_Delta_Reproducibility/results/controls/controls.json` | — | VERIFIED |
| REG-040 | §4.4 | [C] Feature-block ablation, bond-order block only: QGD-Δ / MF | 307 / 299 | original: `analysis/STAGE1_AUDIT/results/a5_failure_first.json` (value [307, 299]) | reproduce_controls.py | `QGD_Delta_Reproducibility/scripts/reproduce_controls.py` | analysis/STAGE1_AUDIT/results/a5_failure_first.json | `QGD_Delta_Reproducibility/results/controls/controls.json` | — | VERIFIED |
| REG-041 | §4.2 | [C] Kernel–target alignment: QGD-Δ / MF / WL / fingerprint | 0.041 / 0.043 / 0.044 / 0.089 | original: `analysis/QML/results/qml_kernel_audit.json` (value [0.04118796907768165, 0.04268059277142447, 0.043678430220477696, 0.08910132532274224]) | — | see Part A M09 | analysis/QML/results/qml_kernel_audit.json | `analysis/QML/results/qml_kernel_audit.json` | — | PARTIALLY TRACEABLE — package and original source are the same file (self-comparison; single recorded source) |
| REG-042 | §4.3, Table 3 | [D] QGD-Δ − WL: difference, CI | −171 [−201, −141] | original: `analysis/QML/results/qml_results.json` (value [-171.0, -201.0, -141.0]) | reproduce_main_result.py | see Part A K03 | analysis/QML/results/qml_results.json | `QGD_Delta_Reproducibility/results/statistics/main_tests.json` | Table 3 | VERIFIED — value tokens not found verbatim in manuscript text: ['-171', '-201', '-141'] |
| REG-043 | §4.3, Table 3 | [D] QGD-Δ − WL: exact Holm p | 1.3e-23 | original: `analysis/STAGE1_AUDIT/results/a2_cert_*.npz` | exact_signflip_check.py | see Part A K04 | analysis/STAGE1_AUDIT/results/a2_cert_*.npz | `QGD_Delta_Reproducibility/results/statistics/exact_signflip.json` | Table 3 | PARTIALLY TRACEABLE — no original record (post-hoc derivation) |
| REG-044 | §4.3, Table 3 | [D] QGD-Δ − fingerprint: difference, CI | −153 [−181, −124] | original: `analysis/QML/results/qml_results.json` (value [-153.0, -181.0, -124.0]) | reproduce_main_result.py | `QGD_Delta_Reproducibility/src/preprocessing.py:14`; `QGD_Delta_Reproducibility/src/certification.py:27`; `QGD_Delta_Reproducibility/src/statistics.py:24`; `QGD_Delta_Reproducibility/src/statistics.py:37`; `QGD_Delta_Reproducibility/src/statistics.py:53` | analysis/QML/results/qml_results.json | `QGD_Delta_Reproducibility/results/statistics/main_tests.json` | — | VERIFIED — value tokens not found verbatim in manuscript text: ['-153', '-181', '-124'] |
| REG-045 | §4.3, Table 3 | [D] QGD-Δ − fingerprint: exact Holm p | 2.1e-20 | original: `analysis/STAGE1_AUDIT/results/a2_cert_*.npz` | exact_signflip_check.py | `QGD_Delta_Reproducibility/src/statistics.py:20`; `QGD_Delta_Reproducibility/src/statistics.py:37`; `QGD_Delta_Reproducibility/src/statistics.py:53` | analysis/STAGE1_AUDIT/results/a2_cert_*.npz | `QGD_Delta_Reproducibility/results/statistics/exact_signflip.json` | — | PARTIALLY TRACEABLE — no original record (post-hoc derivation) |
| REG-046 | §4.3, Table 3 | [D] QGD-Δ − gradient boosting: difference, CI | −263 [−298, −229] | original: `analysis/QML/results/qml_results.json` (value [-263.0, -298.0, -229.0]) | reproduce_main_result.py | `QGD_Delta_Reproducibility/src/preprocessing.py:14`; `QGD_Delta_Reproducibility/src/certification.py:27`; `QGD_Delta_Reproducibility/src/statistics.py:24`; `QGD_Delta_Reproducibility/src/statistics.py:37`; `QGD_Delta_Reproducibility/src/statistics.py:53` | analysis/QML/results/qml_results.json | `QGD_Delta_Reproducibility/results/statistics/main_tests.json` | — | VERIFIED — value tokens not found verbatim in manuscript text: ['-263', '-298', '-229'] |
| REG-047 | §4.3, Table 3 | [D] QGD-Δ − gradient boosting: exact Holm p | 3.0e-35 | original: `analysis/STAGE1_AUDIT/results/a2_cert_*.npz` | exact_signflip_check.py | `QGD_Delta_Reproducibility/src/statistics.py:20`; `QGD_Delta_Reproducibility/src/statistics.py:37`; `QGD_Delta_Reproducibility/src/statistics.py:53` | analysis/STAGE1_AUDIT/results/a2_cert_*.npz | `QGD_Delta_Reproducibility/results/statistics/exact_signflip.json` | — | PARTIALLY TRACEABLE — value tokens not found verbatim in manuscript text: ['3.0e-35']; no original record (post-hoc derivation) |
| REG-048 | Abstract, §4.3 | [D] Fingerprint kernel graph coverage and CP interval (under-coverage) | 0.906 [0.854, 0.944] | original: `analysis/QML/results/qml_results.json` (value [0.9060773480662984, 0.8538812208645716, 0.9443304443523369]) | reproduce_controls.py | see Part A K05 | analysis/QML/results/qml_results.json | `QGD_Delta_Reproducibility/results/controls/controls.json` | Table 3; Figure 3 | VERIFIED |
| REG-049 | §4.3 | [D] Fingerprint kernel mean coverage over 200 re-splits | 0.952 | original: `analysis/STAGE1_AUDIT/results/a3b_resplit.json` (value 0.952403314917127) | reproduce_controls.py | `QGD_Delta_Reproducibility/scripts/reproduce_controls.py` | analysis/STAGE1_AUDIT/results/a3b_resplit.json | `QGD_Delta_Reproducibility/results/controls/controls.json` | — | VERIFIED |
| REG-050 | Abstract, §3.10 | [D] Gradient boosting training molecules vs kernel models (ratio) | 34,610 vs 8,000 (4.3×) | original: `results/main_results/main_results.json` (value [34610, 8000]) | reproduce_controls.py | see Part A K06, K07 | results/main_results/main_results.json | `QGD_Delta_Reproducibility/results/controls/controls.json` | Table 3; Table 3; Figure 3 | VERIFIED |
| REG-051 | §4.3 | [D] WL mean certificates / incorrect over 200 re-splits | 536.6 / 0.005 | original: `analysis/STAGE1_AUDIT/results/a3b_resplit.json` (value 536.565) | — | see Part A K09 | analysis/STAGE1_AUDIT/results/a3b_resplit.json | `analysis/STAGE1_AUDIT/results/a3b_resplit.json` | Table 6 (panel B, partly) | PARTIALLY TRACEABLE — package and original source are the same file (self-comparison; single recorded source); registry status RECORDED (single recorded source, no package re-derivation) |
| REG-052 | §5, Table 4 | [E] Stage 2, QGD-Δ, validation-loss: mean ± SD (range) of 20 draws | 257.5 ± 40.3 (173–315) | original: `analysis/STAGE2/results/s2_summary.json` (value [257.5, 40.311288741492746, 173.0, 315.0]) | reproduce_stage2.py | see Part A S01, S03 | analysis/STAGE2/results/s2_summary.json | `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` | Table 4; Figure 4 | VERIFIED |
| REG-053 | §5, Table 4 | [E] Stage 2, QGD-Δ, decision-aligned: mean ± SD (range) of 20 draws | 382.9 ± 25.8 (329–423) | original: `analysis/STAGE2/results/s2_summary.json` (value [382.9, 25.79657259976094, 329.0, 423.0]) | reproduce_stage2.py | see Part A S02 | analysis/STAGE2/results/s2_summary.json | `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` | Table 4; Figure 4 | VERIFIED |
| REG-054 | §5, Table 4 | [E] Stage 2, Mean-field, validation-loss: mean ± SD (range) of 20 draws | 275.3 ± 75.4 (159–408) | original: `analysis/STAGE2/results/s2_summary.json` (value [275.3, 75.39167900476747, 159.0, 408.0]) | reproduce_stage2.py | see Part A S04 | analysis/STAGE2/results/s2_summary.json | `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` | Table 4; Figure 4 | VERIFIED |
| REG-055 | §5, Table 4 | [E] Stage 2, Mean-field, decision-aligned: mean ± SD (range) of 20 draws | 377.9 ± 58.6 (244–450) | original: `analysis/STAGE2/results/s2_summary.json` (value [377.95, 58.64745249548804, 244.0, 450.0]) | reproduce_stage2.py | `QGD_Delta_Reproducibility/scripts/reproduce_stage2.py`; `analysis/STAGE2/scripts/s2_analysis.py:81`; `analysis/STAGE2/scripts/s2_analysis.py:296` | analysis/STAGE2/results/s2_summary.json | `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` | — | VERIFIED |
| REG-056 | §5, Table 4 | [E] Stage 2, Interaction off, validation-loss: mean ± SD (range) of 20 draws | 437.8 ± 21.5 (395–471) | original: `analysis/STAGE2/results/s2_summary.json` (value [437.75, 21.48898126458008, 395.0, 471.0]) | reproduce_stage2.py | `QGD_Delta_Reproducibility/scripts/reproduce_stage2.py`; `analysis/STAGE2/scripts/s2_analysis.py:81`; `analysis/STAGE2/scripts/s2_analysis.py:296` | analysis/STAGE2/results/s2_summary.json | `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` | — | VERIFIED |
| REG-057 | §5, Table 4 | [E] Stage 2, Interaction off, decision-aligned: mean ± SD (range) of 20 draws | 429.1 ± 24.4 (382–470) | original: `analysis/STAGE2/results/s2_summary.json` (value [429.1, 24.3913271903204, 382.0, 470.0]) | reproduce_stage2.py | `QGD_Delta_Reproducibility/scripts/reproduce_stage2.py`; `analysis/STAGE2/scripts/s2_analysis.py:81`; `analysis/STAGE2/scripts/s2_analysis.py:296` | analysis/STAGE2/results/s2_summary.json | `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` | — | VERIFIED |
| REG-058 | §5, Table 4 | [E] Stage 2, ND24, validation-loss: mean ± SD (range) of 20 draws | 494.6 ± 46.2 (328–537) | original: `analysis/STAGE2/results/s2_summary.json` (value [494.65, 46.167059343443704, 328.0, 537.0]) | reproduce_stage2.py | `QGD_Delta_Reproducibility/scripts/reproduce_stage2.py`; `analysis/STAGE2/scripts/s2_analysis.py:81`; `analysis/STAGE2/scripts/s2_analysis.py:296` | analysis/STAGE2/results/s2_summary.json | `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` | — | VERIFIED |
| REG-059 | §5, Table 4 | [E] Stage 2, ND24, decision-aligned: mean ± SD (range) of 20 draws | 480.4 ± 30.5 (429–523) | original: `analysis/STAGE2/results/s2_summary.json` (value [480.35, 30.463567541711544, 429.0, 523.0]) | reproduce_stage2.py | `QGD_Delta_Reproducibility/scripts/reproduce_stage2.py`; `analysis/STAGE2/scripts/s2_analysis.py:81`; `analysis/STAGE2/scripts/s2_analysis.py:296` | analysis/STAGE2/results/s2_summary.json | `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` | — | VERIFIED |
| REG-060 | §5, Table 4 | [E] Stage 2, C11, validation-loss: mean ± SD (range) of 20 draws | 324.6 ± 23.9 (257–352) | original: `analysis/STAGE2/results/s2_summary.json` (value [324.6, 23.893183348526748, 257.0, 352.0]) | reproduce_stage2.py | `QGD_Delta_Reproducibility/scripts/reproduce_stage2.py`; `analysis/STAGE2/scripts/s2_analysis.py:81`; `analysis/STAGE2/scripts/s2_analysis.py:296` | analysis/STAGE2/results/s2_summary.json | `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` | — | VERIFIED |
| REG-061 | §5, Table 4 | [E] Stage 2, C11, decision-aligned: mean ± SD (range) of 20 draws | 328.1 ± 17.1 (293–352) | original: `analysis/STAGE2/results/s2_summary.json` (value [328.15, 17.082693612326825, 293.0, 352.0]) | reproduce_stage2.py | `QGD_Delta_Reproducibility/scripts/reproduce_stage2.py`; `analysis/STAGE2/scripts/s2_analysis.py:81`; `analysis/STAGE2/scripts/s2_analysis.py:296` | analysis/STAGE2/results/s2_summary.json | `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` | — | VERIFIED |
| REG-062 | §5, Table 4 | [E] Stage 2, C11 ⊕ Q, validation-loss: mean ± SD (range) of 20 draws | 344.9 ± 81.9 (94–479) | original: `analysis/STAGE2/results/s2_summary.json` (value [344.95, 81.94380295120104, 94.0, 479.0]) | reproduce_stage2.py | `QGD_Delta_Reproducibility/scripts/reproduce_stage2.py`; `analysis/STAGE2/scripts/s2_analysis.py:81`; `analysis/STAGE2/scripts/s2_analysis.py:296` | analysis/STAGE2/results/s2_summary.json | `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` | — | VERIFIED |
| REG-063 | §5, Table 4 | [E] Stage 2, C11 ⊕ Q, decision-aligned: mean ± SD (range) of 20 draws | 403.4 ± 57.8 (296–506) | original: `analysis/STAGE2/results/s2_summary.json` (value [403.45, 57.84141204507737, 296.0, 506.0]) | reproduce_stage2.py | see Part A S07 | analysis/STAGE2/results/s2_summary.json | `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` | Table 4 | VERIFIED |
| REG-064 | §5, Table 4 | [E] Stage 2, C11 ⊕ MF, validation-loss: mean ± SD (range) of 20 draws | 400.9 ± 91.2 (219–517) | original: `analysis/STAGE2/results/s2_summary.json` (value [400.95, 91.20853780442405, 219.0, 517.0]) | reproduce_stage2.py | `QGD_Delta_Reproducibility/scripts/reproduce_stage2.py`; `analysis/STAGE2/scripts/s2_analysis.py:81`; `analysis/STAGE2/scripts/s2_analysis.py:296` | analysis/STAGE2/results/s2_summary.json | `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` | — | VERIFIED |
| REG-065 | §5, Table 4 | [E] Stage 2, C11 ⊕ MF, decision-aligned: mean ± SD (range) of 20 draws | 418.8 ± 59.2 (294–517) | original: `analysis/STAGE2/results/s2_summary.json` (value [418.8, 59.16666913763276, 294.0, 517.0]) | reproduce_stage2.py | `QGD_Delta_Reproducibility/scripts/reproduce_stage2.py`; `analysis/STAGE2/scripts/s2_analysis.py:81`; `analysis/STAGE2/scripts/s2_analysis.py:296` | analysis/STAGE2/results/s2_summary.json | `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` | — | VERIFIED |
| REG-066 | §5, Table 4 | [E] Stage 2, C11 ⊕ U0, validation-loss: mean ± SD (range) of 20 draws | 465.3 ± 37.2 (370–523) | original: `analysis/STAGE2/results/s2_summary.json` (value [465.3, 37.22916231015398, 370.0, 523.0]) | reproduce_stage2.py | `QGD_Delta_Reproducibility/scripts/reproduce_stage2.py`; `analysis/STAGE2/scripts/s2_analysis.py:81`; `analysis/STAGE2/scripts/s2_analysis.py:296` | analysis/STAGE2/results/s2_summary.json | `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` | — | VERIFIED |
| REG-067 | §5, Table 4 | [E] Stage 2, C11 ⊕ U0, decision-aligned: mean ± SD (range) of 20 draws | 457.4 ± 40.5 (364–520) | original: `analysis/STAGE2/results/s2_summary.json` (value [457.35, 40.540136057726144, 364.0, 520.0]) | reproduce_stage2.py | `QGD_Delta_Reproducibility/scripts/reproduce_stage2.py`; `analysis/STAGE2/scripts/s2_analysis.py:81`; `analysis/STAGE2/scripts/s2_analysis.py:296` | analysis/STAGE2/results/s2_summary.json | `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` | — | VERIFIED |
| REG-068 | Abstract, §5 | [E] Stage 2, QGD-Δ draws above B0 (validation-loss / decision-aligned) | 5/20 / 20/20 | original: `analysis/STAGE2/results/s2_summary.json` (value [5, 20]) | reproduce_stage2.py | `QGD_Delta_Reproducibility/scripts/reproduce_stage2.py`; `analysis/STAGE2/scripts/s2_analysis.py:81`; `analysis/STAGE2/scripts/s2_analysis.py:296` | analysis/STAGE2/results/s2_summary.json | `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` | — | VERIFIED |
| REG-069 | §5 | [E] Stage 2 contrast P5 (Q − MF), validation-loss: mean; decision | -17.80; inconclusive | original: `analysis/STAGE2/results/s2_summary.json` (value -17.8) | reproduce_stage2.py | see Part A S08 | analysis/STAGE2/results/s2_summary.json | `analysis/STAGE2/results/s2_summary.json` | — | PARTIALLY TRACEABLE — value tokens not found verbatim in manuscript text: ['-17.80']; package and original source are the same file (self-comparison; single recorded source) |
| REG-070 | §5 | [E] Stage 2 contrast P6 (Q − U0), validation-loss: mean; decision | -180.25; negative | original: `analysis/STAGE2/results/s2_summary.json` (value -180.25) | reproduce_stage2.py | see Part A S09 | analysis/STAGE2/results/s2_summary.json | `analysis/STAGE2/results/s2_summary.json` | — | PARTIALLY TRACEABLE — package and original source are the same file (self-comparison; single recorded source) |
| REG-071 | §5 | [E] Stage 2 contrast P3 (C11+Q − C11+U0), validation-loss: mean; decision | -120.35; negative | original: `analysis/STAGE2/results/s2_summary.json` (value -120.35) | reproduce_stage2.py | `QGD_Delta_Reproducibility/scripts/reproduce_stage2.py`; `analysis/STAGE2/scripts/s2_analysis.py:81`; `analysis/STAGE2/scripts/s2_analysis.py:296` | analysis/STAGE2/results/s2_summary.json | `analysis/STAGE2/results/s2_summary.json` | — | PARTIALLY TRACEABLE — package and original source are the same file (self-comparison; single recorded source) |
| REG-072 | §5 | [E] Stage 2 contrast P4 (Q − C11), validation-loss: mean; decision | -67.10; negative | original: `analysis/STAGE2/results/s2_summary.json` (value -67.1) | reproduce_stage2.py | see Part A S10 | analysis/STAGE2/results/s2_summary.json | `analysis/STAGE2/results/s2_summary.json` | — | PARTIALLY TRACEABLE — package and original source are the same file (self-comparison; single recorded source) |
| REG-073 | §5 | [E] Stage 2 contrast P5 (Q − MF), decision-aligned: mean; decision | +4.95; inconclusive | original: `analysis/STAGE2/results/s2_summary.json` (value 4.95) | reproduce_stage2.py | `QGD_Delta_Reproducibility/scripts/reproduce_stage2.py`; `analysis/STAGE2/scripts/s2_analysis.py:81`; `analysis/STAGE2/scripts/s2_analysis.py:296` | analysis/STAGE2/results/s2_summary.json | `analysis/STAGE2/results/s2_summary.json` | — | PARTIALLY TRACEABLE — package and original source are the same file (self-comparison; single recorded source) |
| REG-074 | §5 | [E] Stage 2 contrast P6 (Q − U0), decision-aligned: mean; decision | -46.20; negative | original: `analysis/STAGE2/results/s2_summary.json` (value -46.2) | reproduce_stage2.py | see Part A S09 | analysis/STAGE2/results/s2_summary.json | `analysis/STAGE2/results/s2_summary.json` | — | PARTIALLY TRACEABLE — value tokens not found verbatim in manuscript text: ['-46.20']; package and original source are the same file (self-comparison; single recorded source) |
| REG-075 | §5 | [E] Stage 2 contrast P3 (C11+Q − C11+U0), decision-aligned: mean; decision | -53.90; negative | original: `analysis/STAGE2/results/s2_summary.json` (value -53.9) | reproduce_stage2.py | `QGD_Delta_Reproducibility/scripts/reproduce_stage2.py`; `analysis/STAGE2/scripts/s2_analysis.py:81`; `analysis/STAGE2/scripts/s2_analysis.py:296` | analysis/STAGE2/results/s2_summary.json | `analysis/STAGE2/results/s2_summary.json` | — | PARTIALLY TRACEABLE — value tokens not found verbatim in manuscript text: ['-53.90']; package and original source are the same file (self-comparison; single recorded source) |
| REG-076 | §5 | [E] Stage 2 contrast P4 (Q − C11), decision-aligned: mean; decision | +54.75; supported | original: `analysis/STAGE2/results/s2_summary.json` (value 54.75) | reproduce_stage2.py | see Part A S10 | analysis/STAGE2/results/s2_summary.json | `analysis/STAGE2/results/s2_summary.json` | — | PARTIALLY TRACEABLE — package and original source are the same file (self-comparison; single recorded source) |
| REG-077 | §5 | [E] Stage-2 pre-specified status | E | original: `analysis/STAGE2/results/s2_summary.json` (value 1) | reproduce_stage2.py | see Part A S11 | analysis/STAGE2/results/s2_summary.json | `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` | Table 4 (notes) | VERIFIED — boolean / status flag encoded as 0/1 (flag checked by the registry builder) |
| REG-078 | §5 | [E] QGD-Δ decision-aligned − validation-loss: mean change and CI | +125.4 [103.9, 146.9] | original: `analysis/STAGE2/results/s2_summary.json` (value 125.4) | extract_stage2_supplementary.py | see Part A S05 | analysis/STAGE2/results/s2_summary.json | `QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json` | Table 4; Table 4b; Figure 4 | VERIFIED |
| REG-079 | §5, Table 4b | [E] QGD-Δ instability: λ-profile range / calibration-bootstrap SD vs across-draw SD | 359 / 53.4 vs 40.3 | original: `analysis/STAGE2/results/s2_summary.json` (value [358.75, 53.36094890212758, 40.311288741492746]) | extract_stage2_supplementary.py | see Part A S13 | analysis/STAGE2/results/s2_summary.json | `QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json` | Table 4b | VERIFIED |
| REG-080 | §5, Table 6b | [E] Seven Stage-1 training redraws (frozen grid): QGD-Δ certificates | 352, 335, 272, 233, 136, 257, 252 | original: `analysis/STAGE1_AUDIT/results/a5c_subsample_summary.json` (value [352, 335, 272, 233, 136, 257, 252]) | reproduce_controls.py | see Part A S14 | analysis/STAGE1_AUDIT/results/a5c_subsample_summary.json | `QGD_Delta_Reproducibility/results/controls/controls.json` | Table 6 (panel B) | VERIFIED |
| REG-081 | §5 | [E] Seven Stage-1 training redraws: QGD-Δ incorrect certificates | 0, 0, 5, 2, 1, 0, 1 | original: `analysis/STAGE1_AUDIT/results/a5c_subsample_summary.json` (value [0, 0, 5, 2, 1, 0, 1]) | reproduce_controls.py | `QGD_Delta_Reproducibility/scripts/reproduce_controls.py` | analysis/STAGE1_AUDIT/results/a5c_subsample_summary.json | `QGD_Delta_Reproducibility/results/controls/controls.json` | — | VERIFIED |
| REG-082 | §5, Table 6b | [E] Seven Stage-1 training redraws: MF certificates | 358, 319, 316, 328, 376, 366, 200 | original: `analysis/STAGE1_AUDIT/results/a5c_subsample_summary.json` (value [358, 319, 316, 328, 376, 366, 200]) | reproduce_controls.py | `QGD_Delta_Reproducibility/scripts/reproduce_controls.py` | analysis/STAGE1_AUDIT/results/a5c_subsample_summary.json | `QGD_Delta_Reproducibility/results/controls/controls.json` | — | VERIFIED |
| REG-083 | Abstract, §6, Table 5 | [F] Setup A (trained and deployed on 1,000-shot features): mean ± SD, range, incorrect, below B0 | 242.9 ± 26.0 (196–281); 6 incorrect; 10/10 below B0 | original: `analysis/STAGE1_AUDIT/results/a4_finite_shot_repeats.json` (value [242.9, 25.963435828102565, 196, 281, 6]) | reproduce_finite_shot.py | see Part A FS-A1 | analysis/STAGE1_AUDIT/results/a4_finite_shot_repeats.json | `QGD_Delta_Reproducibility/results/finite_shot/finite_shot_setupA.json` | Table 5; Figure 5a | VERIFIED |
| REG-084 | §6 | [F] Historical single unseeded setup-A value (not regenerable; salted hash seed) | 246 | original: `analysis/STAGE1_AUDIT/results/a4_finite_shot_repeats.json` (value 246) | — | see Part A FS-H | analysis/STAGE1_AUDIT/results/a4_finite_shot_repeats.json | `QGD_Delta_Reproducibility/results/finite_shot/finite_shot_setupA.json` | Table 5 (notes) | PARTIALLY TRACEABLE — historical value, not regenerable |
| REG-085 | Abstract, §6, Table 5 | [F] Setup B, 1,000 shots: mean ± SD; incorrect / certificates | 19.15 ± 7.8; 58/383 = 15.1% | original: `analysis/STAGE2/results/s2_summary.json; analysis/STAGE2/results/s2_fs1_recorded_model_shots.json` (value [19.15, 7.8087333024936685, 58, 383]) | reproduce_finite_shot.py | see Part A FS-B1 | analysis/STAGE2/results/s2_summary.json; analysis/STAGE2/results/s2_fs1_recorded_model_shots.json | `QGD_Delta_Reproducibility/results/finite_shot/finite_shot_setupB.json` | Table 5; Figure 5b | VERIFIED — derived: certificates = sum(by_shots.1000.per_run_cert) |
| REG-086 | §6, Table 5 | [F] Setup B, 10,000 shots: mean ± SD; incorrect rate | 39.9 ± 15.4; 6.0% | original: `analysis/STAGE2/results/s2_summary.json; analysis/STAGE2/results/s2_fs1_recorded_model_shots.json` (value [39.9, 15.423286866870427, 24]) | reproduce_finite_shot.py | see Part A FS-B2 | analysis/STAGE2/results/s2_summary.json; analysis/STAGE2/results/s2_fs1_recorded_model_shots.json | `QGD_Delta_Reproducibility/results/finite_shot/finite_shot_setupB.json` | Table 5; Figure 5b | VERIFIED |
| REG-087 | §6, Table 5c | [F] Setup C (Stage-2 FS2), QGD-Δ, validation-loss: mean ± SD; pooled incorrect rate | 11.6 ± 5.0; 30.2% | original: `analysis/STAGE2/results/s2_summary.json` (value [11.6, 4.967261238401532]) | extract_stage2_supplementary.py | see Part A FS-C1 | analysis/STAGE2/results/s2_summary.json | `QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json` | Table 5c; Figure 5c | VERIFIED |
| REG-088 | §6, Table 5c | [F] Setup C (Stage-2 FS2), QGD-Δ, decision-aligned: mean ± SD; pooled incorrect rate | 19.6 ± 9.7; 12.2% | original: `analysis/STAGE2/results/s2_summary.json` (value [19.6, 9.692102047815178]) | extract_stage2_supplementary.py | see Part A FS-C2 | analysis/STAGE2/results/s2_summary.json | `QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json` | Table 5c; Figure 5c | VERIFIED |
| REG-089 | §7.1, Table 6a | [G] PBE/SZ: QGD-Δ − B0 [CI] | +25 [9, 42] | original: `analysis/QML/results/qml_results.json` (value [25.0, 9.0, 42.0]) | reproduce_main_result.py | see Part A R01 | analysis/QML/results/qml_results.json | `QGD_Delta_Reproducibility/results/statistics/main_tests.json` | Table 6 (panel A) | VERIFIED |
| REG-090 | §7.1, Table 6a | [G] PBE/SZ: exact Holm p (QGD-Δ − B0) | 0.0093 | original: `analysis/STAGE1_AUDIT/results/a2_cert_*.npz` | reproduce_main_result.py | `QGD_Delta_Reproducibility/src/preprocessing.py:14`; `QGD_Delta_Reproducibility/src/certification.py:27`; `QGD_Delta_Reproducibility/src/statistics.py:24`; `QGD_Delta_Reproducibility/src/statistics.py:37`; `QGD_Delta_Reproducibility/src/statistics.py:53` | analysis/STAGE1_AUDIT/results/a2_cert_*.npz | `QGD_Delta_Reproducibility/results/statistics/main_tests.json` | — | PARTIALLY TRACEABLE — no original record (post-hoc derivation) |
| REG-091 | Table 6a | [G] PBE/SZ: B0 / QGD-Δ / MF certificates | 41 / 66 / 74 | original: `analysis/QML/results/qml_results.json` (value [41, 66, 74]) | reproduce_main_result.py | `QGD_Delta_Reproducibility/src/preprocessing.py:14`; `QGD_Delta_Reproducibility/src/certification.py:27`; `QGD_Delta_Reproducibility/src/statistics.py:24`; `QGD_Delta_Reproducibility/src/statistics.py:37`; `QGD_Delta_Reproducibility/src/statistics.py:53` | analysis/QML/results/qml_results.json | `QGD_Delta_Reproducibility/results/main_results/main_results.json` | — | VERIFIED |
| REG-092 | §7.1, Table 6a | [G] PBE/DZP: QGD-Δ − B0 [CI] | +52 [30, 74] | original: `analysis/QML/results/qml_results.json` (value [52.0, 30.0, 74.0]) | reproduce_main_result.py | see Part A R02 | analysis/QML/results/qml_results.json | `QGD_Delta_Reproducibility/results/statistics/main_tests.json` | Table 6 (panel A) | VERIFIED |
| REG-093 | §7.1, Table 6a | [G] PBE/DZP: exact Holm p (QGD-Δ − B0) | 1.4e-05 | original: `analysis/STAGE1_AUDIT/results/a2_cert_*.npz` | reproduce_main_result.py | `QGD_Delta_Reproducibility/src/preprocessing.py:14`; `QGD_Delta_Reproducibility/src/certification.py:27`; `QGD_Delta_Reproducibility/src/statistics.py:24`; `QGD_Delta_Reproducibility/src/statistics.py:37`; `QGD_Delta_Reproducibility/src/statistics.py:53` | analysis/STAGE1_AUDIT/results/a2_cert_*.npz | `QGD_Delta_Reproducibility/results/statistics/main_tests.json` | — | PARTIALLY TRACEABLE — no original record (post-hoc derivation) |
| REG-094 | Table 6a | [G] PBE/DZP: B0 / QGD-Δ / MF certificates | 679 / 731 / 750 | original: `analysis/QML/results/qml_results.json` (value [679, 731, 750]) | reproduce_main_result.py | `QGD_Delta_Reproducibility/src/preprocessing.py:14`; `QGD_Delta_Reproducibility/src/certification.py:27`; `QGD_Delta_Reproducibility/src/statistics.py:24`; `QGD_Delta_Reproducibility/src/statistics.py:37`; `QGD_Delta_Reproducibility/src/statistics.py:53` | analysis/QML/results/qml_results.json | `QGD_Delta_Reproducibility/results/main_results/main_results.json` | — | VERIFIED |
| REG-095 | §7.1, Table 6a | [G] B3LYP/TZP: QGD-Δ − B0 [CI] | −24 [−45, −3] | original: `analysis/QML/results/qml_results.json` (value [-24.0, -45.0, -3.0]) | reproduce_main_result.py | see Part A R03, R04 | analysis/QML/results/qml_results.json | `QGD_Delta_Reproducibility/results/statistics/main_tests.json` | Table 6 (panel A) | VERIFIED |
| REG-096 | §7.1, Table 6a | [G] B3LYP/TZP: exact Holm p (QGD-Δ − B0) | 0.037 | original: `analysis/STAGE1_AUDIT/results/a2_cert_*.npz` | reproduce_main_result.py | `QGD_Delta_Reproducibility/src/preprocessing.py:14`; `QGD_Delta_Reproducibility/src/certification.py:27`; `QGD_Delta_Reproducibility/src/statistics.py:24`; `QGD_Delta_Reproducibility/src/statistics.py:37`; `QGD_Delta_Reproducibility/src/statistics.py:53` | analysis/STAGE1_AUDIT/results/a2_cert_*.npz | `QGD_Delta_Reproducibility/results/statistics/main_tests.json` | — | PARTIALLY TRACEABLE — no original record (post-hoc derivation) |
| REG-097 | Table 6a | [G] B3LYP/TZP: B0 / QGD-Δ / MF certificates | 830 / 806 / 851 | original: `analysis/QML/results/qml_results.json` (value [830, 806, 851]) | reproduce_main_result.py | `QGD_Delta_Reproducibility/src/preprocessing.py:14`; `QGD_Delta_Reproducibility/src/certification.py:27`; `QGD_Delta_Reproducibility/src/statistics.py:24`; `QGD_Delta_Reproducibility/src/statistics.py:37`; `QGD_Delta_Reproducibility/src/statistics.py:53` | analysis/QML/results/qml_results.json | `QGD_Delta_Reproducibility/results/main_results/main_results.json` | — | VERIFIED |
| REG-098 | §7.2, Table 6b | [G] 200 CAL/TEST re-splits: QGD-Δ / B0 / MF mean | 380 / 255 / 338 | original: `analysis/STAGE1_AUDIT/results/a3b_resplit.json` (value [380.095, 254.895, 338.385]) | reproduce_controls.py | see Part A R06 | analysis/STAGE1_AUDIT/results/a3b_resplit.json | `QGD_Delta_Reproducibility/results/controls/controls.json` | Table 6 (panel B) | VERIFIED |
| REG-099 | §7.2 | [G] Calibration-graph bootstrap: QGD-Δ − B0 / QGD-Δ − MF mean [2.5%, 97.5%] | +93 [-25, 244] / -2 [-118, 115] | original: `analysis/STAGE1_AUDIT/results/a3_statistics.json` (value [92.8965, -2.473]) | reproduce_controls.py | see Part A R07 | analysis/STAGE1_AUDIT/results/a3_statistics.json | `QGD_Delta_Reproducibility/results/controls/controls.json` | Table 6 (panel B) | VERIFIED |
| REG-100 | §7.2 | [G] External X1: B0 / QGD-Δ / MF / WL / fingerprint / GB certificates | 4 / 3 / 17 / 8 / 7 / 11 | original: `analysis/QML/results/qml_external.json` (value [4, 3, 17, 8, 7, 11]) | generate_tables.py | see Part A R08 | analysis/QML/results/qml_external.json | `analysis/QML/results/qml_external.json` | Table 6 (panel B) | PARTIALLY TRACEABLE — package and original source are the same file (self-comparison; single recorded source) |
| REG-101 | §7.2 | [G] External X2 (C8H8): B0 / QGD-Δ certified (incorrect) | 180 (2) / 211 (1) | original: `analysis/QML/results/qml_external.json` (value [180, 211]) | generate_tables.py | see Part A R09 | analysis/QML/results/qml_external.json | `analysis/QML/results/qml_external.json` | Table 6 (panel B) | PARTIALLY TRACEABLE — package and original source are the same file (self-comparison; single recorded source) |
| REG-102 | §7.3, Table 6c | [G] Low-data n = 800, validation-loss: Q − MF mean; decision | -59.2; inconclusive | original: `analysis/STAGE2/results/s2_summary.json` (value -59.25) | extract_stage2_supplementary.py | see Part A R11 | analysis/STAGE2/results/s2_summary.json | `QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json` | Table 6c | VERIFIED |
| REG-103 | §7.3, Table 6c | [G] Low-data n = 800, decision-aligned: Q − MF mean; decision | +4.5; inconclusive | original: `analysis/STAGE2/results/s2_summary.json` (value 4.45) | extract_stage2_supplementary.py | `QGD_Delta_Reproducibility/scripts/extract_stage2_supplementary.py:51` | analysis/STAGE2/results/s2_summary.json | `QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json` | — | VERIFIED |
| REG-104 | §7.3, Table 6c | [G] Low-data n = 2000, validation-loss: Q − MF mean; decision | -21.6; inconclusive | original: `analysis/STAGE2/results/s2_summary.json` (value -21.65) | extract_stage2_supplementary.py | `QGD_Delta_Reproducibility/scripts/extract_stage2_supplementary.py:51` | analysis/STAGE2/results/s2_summary.json | `QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json` | — | VERIFIED |
| REG-105 | §7.3, Table 6c | [G] Low-data n = 2000, decision-aligned: Q − MF mean; decision | +4.2; inconclusive | original: `analysis/STAGE2/results/s2_summary.json` (value 4.25) | extract_stage2_supplementary.py | `QGD_Delta_Reproducibility/scripts/extract_stage2_supplementary.py:51` | analysis/STAGE2/results/s2_summary.json | `QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json` | — | VERIFIED |
| REG-106 | §7.3, Table 6c | [G] Low-data n = 4000, validation-loss: Q − MF mean; decision | -59.8; negative | original: `analysis/STAGE2/results/s2_summary.json` (value -59.75) | extract_stage2_supplementary.py | `QGD_Delta_Reproducibility/scripts/extract_stage2_supplementary.py:51` | analysis/STAGE2/results/s2_summary.json | `QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json` | — | VERIFIED |
| REG-107 | §7.3, Table 6c | [G] Low-data n = 4000, decision-aligned: Q − MF mean; decision | -4.8; inconclusive | original: `analysis/STAGE2/results/s2_summary.json` (value -4.75) | extract_stage2_supplementary.py | `QGD_Delta_Reproducibility/scripts/extract_stage2_supplementary.py:51` | analysis/STAGE2/results/s2_summary.json | `QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json` | — | VERIFIED |
| REG-108 | §7.3, Table 6d | [G] Molecular strata: Q − MF negative in all 5 strata; none supported | 5/5 negative; 0 supported | original: `analysis/STAGE2/results/s2_summary.json` (value [5, 0]) | extract_stage2_supplementary.py | see Part A R13 | analysis/STAGE2/results/s2_summary.json | `QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json` | Table 6d | VERIFIED |
| REG-109 | §3.12, Table 1 | [I] TRAIN pairs / graphs used for the scale model and PD-CV | 742 / 88 | original: `analysis/STAGE1_AUDIT/results/a1_dataset_recount.json` | reproduce_main_result.py | see Part A D07 | analysis/STAGE1_AUDIT/results/a1_dataset_recount.json | `QGD_Delta_Reproducibility/results/main_results/main_results.json` | Table 1 | PARTIALLY TRACEABLE — no original record (post-hoc derivation) |
| REG-110 | §3.13 | [I] Frozen MSE-CV selection at GFN2-xTB, QGD-Δ: (m, λ) | (0.25, 0.01) | original: `analysis/QML/results/qml_results.json` (value [0.25, 0.01]) | qml_main.py (original) | see Part A K10 | analysis/QML/results/qml_results.json | `analysis/QML/results/qml_results.json` | — | PARTIALLY TRACEABLE — package and original source are the same file (self-comparison; single recorded source); registry status RECORDED (single recorded source, no package re-derivation) |
| REG-111 | §3.13 | [I] Frozen MSE-CV selection at GFN2-xTB, MF: (m, λ) | (0.25, 0.001) | original: `analysis/QML/results/qml_results.json` (value [0.25, 0.001]) | qml_main.py (original) | `analysis/QML/scripts/qml_main.py:33`; `analysis/QML/scripts/krr.py:54` | analysis/QML/results/qml_results.json | `analysis/QML/results/qml_results.json` | — | PARTIALLY TRACEABLE — package and original source are the same file (self-comparison; single recorded source); registry status RECORDED (single recorded source, no package re-derivation) |
| REG-112 | §3.13 | [I] Frozen MSE-CV selection at GFN2-xTB, WL: (m, λ) | (0.25, 0.01) | original: `analysis/QML/results/qml_results.json` (value [0.25, 0.01]) | qml_main.py (original) | `analysis/QML/scripts/qml_main.py:33`; `analysis/QML/scripts/krr.py:54` | analysis/QML/results/qml_results.json | `analysis/QML/results/qml_results.json` | — | PARTIALLY TRACEABLE — package and original source are the same file (self-comparison; single recorded source); registry status RECORDED (single recorded source, no package re-derivation) |
| REG-113 | §3.13 | [I] Frozen MSE-CV selection at GFN2-xTB, fingerprint (p, λ): (m, λ) | (1, 0.001) | original: `analysis/QML/results/qml_results.json` (value [1.0, 0.001]) | qml_main.py (original) | `analysis/QML/scripts/qml_main.py:33`; `analysis/QML/scripts/krr.py:54` | analysis/QML/results/qml_results.json | `analysis/QML/results/qml_results.json` | — | PARTIALLY TRACEABLE — package and original source are the same file (self-comparison; single recorded source); registry status RECORDED (single recorded source, no package re-derivation) |
| REG-114 | §3.13 | [I] Refit reproduces the recorded Q1 hyper-parameters | [0.25, 0.01] | original: `analysis/QML/results/qml_results.json` (value [0.25, 0.01]) | reproduce_main_result.py | `QGD_Delta_Reproducibility/src/preprocessing.py:14`; `QGD_Delta_Reproducibility/src/certification.py:27`; `QGD_Delta_Reproducibility/src/statistics.py:24`; `QGD_Delta_Reproducibility/src/statistics.py:37`; `QGD_Delta_Reproducibility/src/statistics.py:53` | analysis/QML/results/qml_results.json | `QGD_Delta_Reproducibility/results/main_results/main_results.json` | — | VERIFIED |
| REG-115 | §3.13 | [I] Refit reproduces the recorded B5MF hyper-parameters | [0.25, 0.001] | original: `analysis/QML/results/qml_results.json` (value [0.25, 0.001]) | reproduce_main_result.py | `QGD_Delta_Reproducibility/src/preprocessing.py:14`; `QGD_Delta_Reproducibility/src/certification.py:27`; `QGD_Delta_Reproducibility/src/statistics.py:24`; `QGD_Delta_Reproducibility/src/statistics.py:37`; `QGD_Delta_Reproducibility/src/statistics.py:53` | analysis/QML/results/qml_results.json | `QGD_Delta_Reproducibility/results/main_results/main_results.json` | — | VERIFIED |
| REG-116 | §5 | [I] Seven Stage-1 redraws: QGD-Δ mean ± SD; draws above B0 | 262.4 ± 71.1; 2/7 | original: `analysis/STAGE1_AUDIT/results/a5c_subsample_summary.json` (value [262.42857142857144, 2]) | reproduce_controls.py | `QGD_Delta_Reproducibility/scripts/reproduce_controls.py` | analysis/STAGE1_AUDIT/results/a5c_subsample_summary.json | `QGD_Delta_Reproducibility/results/controls/controls.json` | — | VERIFIED |
| REG-117 | §5, Table 4 | [I] Stage 2: MF decision-aligned mean graph coverage (fails gate) | 0.922 | original: `analysis/STAGE2/results/s2_summary.json` (value 0.9218232044198895) | reproduce_stage2.py | see Part A S06 | analysis/STAGE2/results/s2_summary.json | `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` | Table 4; Figure 4 | VERIFIED |
| REG-118 | §5, §3.13 | [I] Stage 2: QGD-Δ bandwidth on the lower grid edge (validation-loss / decision-aligned) | 0% / 95% | original: `analysis/STAGE2/results/s2_summary.json (per-draw selected hp)` | reproduce_stage2.py | see Part A S12 | analysis/STAGE2/results/s2_summary.json (per-draw selected hp) | `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` | Table 4 (notes) | PARTIALLY TRACEABLE — no original record (post-hoc derivation) |
| REG-119 | §5, Table 4b | [I] Stage 2 instability D1: SD(fixed hp) / SD(validation-loss) [CI] | 0.91 [0.73, 1.03] | original: `analysis/STAGE2/results/s2_summary.json` (value 0.9055215241888129) | extract_stage2_supplementary.py | `QGD_Delta_Reproducibility/scripts/extract_stage2_supplementary.py:51` | analysis/STAGE2/results/s2_summary.json | `QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json` | — | VERIFIED |
| REG-120 | §6, Table 5 | [I] Setup A: pooled incorrect-certificate rate | 6/2429 = 0.2% | original: `analysis/STAGE1_AUDIT/results/a4_finite_shot_repeats.json` (value 6) | reproduce_finite_shot.py | `QGD_Delta_Reproducibility/src/finite_shot.py:28`; `QGD_Delta_Reproducibility/src/finite_shot.py:40` | analysis/STAGE1_AUDIT/results/a4_finite_shot_repeats.json | `QGD_Delta_Reproducibility/results/finite_shot/finite_shot_setupA.json` | — | VERIFIED |
| REG-121 | §6, Table 5 | [I] Setup B, 10,000 shots: incorrect certificates (pooled) | 24 (6.0%) | original: `analysis/STAGE2/results/s2_fs1_recorded_model_shots.json` (value 24) | reproduce_finite_shot.py | `QGD_Delta_Reproducibility/src/finite_shot.py:28`; `QGD_Delta_Reproducibility/src/finite_shot.py:40` | analysis/STAGE2/results/s2_fs1_recorded_model_shots.json | `QGD_Delta_Reproducibility/results/finite_shot/finite_shot_setupB.json` | — | VERIFIED |
| REG-122 | §6, Table 5c | [I] Setup C, C11 ⊕ Q, validation-loss: mean ± SD; pooled incorrect rate | 11.7 ± 6.1; 20.2% | original: `analysis/STAGE2/results/s2_summary.json` (value [11.65, 6.054793664179604]) | extract_stage2_supplementary.py | see Part A FS-C3 | analysis/STAGE2/results/s2_summary.json | `QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json` | Table 5c | VERIFIED |
| REG-123 | §6, Table 5c | [I] Setup C, QGD-Δ, validation-loss: range; incorrect total; draws below B0 | 3–21; 70; 20/20 | original: `analysis/STAGE2/results/s2_summary.json` (value [3.0, 21.0, 70, 20]) | extract_stage2_supplementary.py | `QGD_Delta_Reproducibility/scripts/extract_stage2_supplementary.py:51` | analysis/STAGE2/results/s2_summary.json | `QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json` | — | VERIFIED |
| REG-124 | §6, Table 5c | [I] Setup C, C11 ⊕ Q, decision-aligned: mean ± SD; pooled incorrect rate | 16.8 ± 7.4; 14.6% | original: `analysis/STAGE2/results/s2_summary.json` (value [16.8, 7.445238676319814]) | extract_stage2_supplementary.py | `QGD_Delta_Reproducibility/scripts/extract_stage2_supplementary.py:51` | analysis/STAGE2/results/s2_summary.json | `QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json` | — | VERIFIED |
| REG-125 | §6, Table 5c | [I] Setup C, QGD-Δ, decision-aligned: range; incorrect total; draws below B0 | 5–34; 48; 20/20 | original: `analysis/STAGE2/results/s2_summary.json` (value [5.0, 34.0, 48, 20]) | extract_stage2_supplementary.py | `QGD_Delta_Reproducibility/scripts/extract_stage2_supplementary.py:51` | analysis/STAGE2/results/s2_summary.json | `QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json` | — | VERIFIED |
| REG-126 | §6 | [I] Engineering check (setup-B code path, 100,000 shots, one realisation): certified / incorrect | 131 / 1 | original: `analysis/STAGE2/results/s2_fs1_engineering_check.json` (value [131, 1]) | extract_stage2_supplementary.py | see Part A FS-B3 | analysis/STAGE2/results/s2_fs1_engineering_check.json | `QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json` | — | VERIFIED |
| REG-127 | §7.3, Table 6c | [I] Low-data n = 4000, validation-loss: Q − MF CI and Holm p | [-97, -22]; p_Holm 0.032 | original: `analysis/STAGE2/results/s2_summary.json` (value [-96.9, -21.85, 0.031948089599609375]) | extract_stage2_supplementary.py | see Part A R10 | analysis/STAGE2/results/s2_summary.json | `QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json` | Table 6c | VERIFIED |
| REG-128 | §7.3, Table 6c | [I] Low-data, decision-aligned: sizes with Q − C11 supported | 3/3 | original: `analysis/STAGE2/results/s2_summary.json` (value 3) | extract_stage2_supplementary.py | see Part A R12 | analysis/STAGE2/results/s2_summary.json | `QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json` | Table 6c | VERIFIED |
| REG-129 | §7.2 | [I] 200 CAL/TEST re-splits (frozen models): QGD-Δ − MF mean [2.5%, 97.5%] | +41.7 [-35.1, 110.1] | original: `analysis/STAGE1_AUDIT/results/a3b_resplit.json` (value [41.71, -35.099999999999994, 110.05000000000001]) | — | — | analysis/STAGE1_AUDIT/results/a3b_resplit.json | `analysis/STAGE1_AUDIT/results/a3b_resplit.json` | — | PARTIALLY TRACEABLE — package and original source are the same file (self-comparison; single recorded source); registry status RECORDED (single recorded source, no package re-derivation) |
| REG-130 | §4.3 | [I] 200 CAL/TEST re-splits: gradient boosting / fingerprint mean certificates | 614.1 / 482.6 | original: `analysis/STAGE1_AUDIT/results/a3b_resplit.json` (value [614.07, 482.575]) | reproduce_controls.py | `QGD_Delta_Reproducibility/scripts/reproduce_controls.py` | analysis/STAGE1_AUDIT/results/a3b_resplit.json | `QGD_Delta_Reproducibility/results/controls/controls.json` | — | VERIFIED |
| REG-131 | not reported | [H] Removed value: 392 (no-dynamics model) | — | original: `—` | manuscript_consistency_audit.py | `QGD_Delta_Reproducibility/scripts/manuscript_consistency_audit.py` | — | `QGD_Delta_Reproducibility/docs/EXPERIMENT_REGISTRY.md` | — | VERIFIED — removed value absent from the final manuscript (verified by pattern search) |
| REG-132 | not reported | [H] Removed value: 352, 291, 277, 232, 347, 253 (six-draw list) | — | original: `—` | manuscript_consistency_audit.py | `QGD_Delta_Reproducibility/scripts/manuscript_consistency_audit.py` | — | `QGD_Delta_Reproducibility/docs/EXPERIMENT_REGISTRY.md` | — | VERIFIED — removed value absent from the final manuscript (verified by pattern search) |
| REG-133 | not reported | [H] Removed value: 0.002 kcal/mol 'pair-gap' check | — | original: `—` | manuscript_consistency_audit.py | `QGD_Delta_Reproducibility/scripts/manuscript_consistency_audit.py` | — | `QGD_Delta_Reproducibility/docs/EXPERIMENT_REGISTRY.md` | — | VERIFIED — removed value absent from the final manuscript (verified by pattern search) |
| REG-134 | not reported | [H] Removed value: 228 / 321 / 307 (100 shots, 10,000 shots, analog noise) | — | original: `—` | manuscript_consistency_audit.py | `QGD_Delta_Reproducibility/scripts/manuscript_consistency_audit.py` | — | `QGD_Delta_Reproducibility/docs/EXPERIMENT_REGISTRY.md` | — | VERIFIED — removed value absent from the final manuscript (verified by pattern search); the number 307 occurs only as a different, traced quantity (claim M10: "…tion-number block only, 349 with the element block only and 307 with the bond-order block only; the cor…"), not as the removed value |

Registry status vocabulary (package): VERIFIED = package value equals the original record; RECOMPUTED = post-hoc read-only derivation with no original script; RECORDED = single recorded source; HISTORICAL = not regenerable; REMOVED = deliberately absent from the manuscript (the audit checks the absence).

## Chain details (Part A)

**D01** — Molecules after the MultiXC-QM9 / QM9-G4(MP2) inner join (none dropped) (§3.1; origin: frozen primary evaluation (data set)) — **VERIFIED**

* MANUSCRIPT CLAIM: "133,055 molecules"
* TABLE / FIGURE: Table 1
* RESULT FILE: `QGD_Delta_Reproducibility/results/main_results/main_results.json` → `dataset.{TRAIN,CAL,TEST}.n_molecules (sum)` gives "133,055 molecules"
* ORIGINAL RUN RECORD: `analysis/STAGE1_AUDIT/results/a1_dataset_recount.json` → `n_molecules` gives "133,055 molecules"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_main_result.py`
* FUNCTION / CODE BLOCK: `QGD_Delta_Reproducibility/src/preprocessing.py:14`; `analysis/S1/scripts/s1_qm9.py:43`; `analysis/S1/scripts/s1_qm9.py:69`; `analysis/QML/scripts/qml_common.py:23`; `analysis/QML/scripts/frozen_b0.py:13`; `analysis/E0/scripts/prep_qm9.py:20`
* INPUT DATA: analysis/E0/data/qm9_molecules.csv
* CONFIGURATION: `analysis/S1/scripts/s1_qm9.py:18`; `analysis/S1/scripts/s1_qm9.py:19`; `analysis/S1/scripts/s1_qm9.py:20`; `analysis/S1/scripts/s1_qm9.py:21`; `analysis/QML/scripts/qml_common.py:12`; `analysis/QML/scripts/qml_common.py:13`; `analysis/QML/scripts/qml_common.py:14`; `analysis/QML/scripts/krr.py:5`; `analysis/QML/scripts/krr.py:6`; `analysis/QML/scripts/qgd.py:12`; `analysis/QML/scripts/qgd.py:14`; `QGD_Delta_Reproducibility/config/main_config.yaml:22`
* EXPERIMENT DEFINITION: package registry E1_frozen_main (primary frozen evaluation) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:6`; `analysis/QML/QML_PROTOCOL.md:23`; `analysis/S1/S1_PROTOCOL.md:36`)
* EVIDENCE-REGISTRY ROW(S): "Molecules after the join (none dropped)" [VERIFIED]

**D02** — Heavy-atom range of the QM9 molecules (§3.1; origin: frozen primary evaluation (data set)) — **VERIFIED**

* MANUSCRIPT CLAIM: "1–9 heavy atoms"
* TABLE / FIGURE: Table 1
* RESULT FILE: `analysis/STAGE1_AUDIT/results/a1_dataset_recount.json` → `heavy_atoms.{min,max}` gives "1–9 heavy atoms"
* SCRIPT: `analysis/STAGE1_AUDIT/scripts/a1_dataset_recount.py`
* FUNCTION / CODE BLOCK: `analysis/STAGE1_AUDIT/scripts/a1_dataset_recount.py`
* INPUT DATA: analysis/E0/data/qm9_molecules.csv
* CONFIGURATION: `analysis/S1/scripts/s1_qm9.py:18`; `analysis/S1/scripts/s1_qm9.py:19`; `analysis/S1/scripts/s1_qm9.py:20`; `analysis/S1/scripts/s1_qm9.py:21`; `analysis/QML/scripts/qml_common.py:12`; `analysis/QML/scripts/qml_common.py:13`; `analysis/QML/scripts/qml_common.py:14`; `analysis/QML/scripts/krr.py:5`; `analysis/QML/scripts/krr.py:6`; `analysis/QML/scripts/qgd.py:12`; `analysis/QML/scripts/qgd.py:14`; `QGD_Delta_Reproducibility/config/main_config.yaml:22`
* EXPERIMENT DEFINITION: package registry E1_frozen_main (primary frozen evaluation) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:6`; `analysis/QML/QML_PROTOCOL.md:23`; `analysis/S1/S1_PROTOCOL.md:36`)
* NOTE: read from the Stage-1 recount record; the package does not re-derive this range

**D03TR** — TRAIN formulas / molecules of the seeded formula-level split (seed 20260928) (§3.12; origin: frozen primary evaluation (data set)) — **VERIFIED**

* MANUSCRIPT CLAIM: "127 formulas / 34,610 molecules (TRAIN)"
* TABLE / FIGURE: Table 1; Figure 2a
* RESULT FILE: `QGD_Delta_Reproducibility/results/main_results/main_results.json` → `dataset.TRAIN.n_formulas, n_molecules` gives "127 formulas / 34,610 molecules (TRAIN)"
* ORIGINAL RUN RECORD: `analysis/STAGE1_AUDIT/results/a1_dataset_recount.json` → `portions.TRAIN.{formulas,molecules}` gives "127 formulas / 34,610 molecules (TRAIN)"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_main_result.py`
* FUNCTION / CODE BLOCK: `QGD_Delta_Reproducibility/src/preprocessing.py:14`; `analysis/S1/scripts/s1_qm9.py:43`; `analysis/S1/scripts/s1_qm9.py:69`; `analysis/QML/scripts/qml_common.py:23`; `analysis/QML/scripts/frozen_b0.py:13`
* INPUT DATA: analysis/E0/data/qm9_molecules.csv
* CONFIGURATION: `analysis/S1/scripts/s1_qm9.py:18`; `analysis/S1/scripts/s1_qm9.py:19`; `analysis/S1/scripts/s1_qm9.py:20`; `analysis/S1/scripts/s1_qm9.py:21`; `analysis/QML/scripts/qml_common.py:12`; `analysis/QML/scripts/qml_common.py:13`; `analysis/QML/scripts/qml_common.py:14`; `analysis/QML/scripts/krr.py:5`; `analysis/QML/scripts/krr.py:6`; `analysis/QML/scripts/qgd.py:12`; `analysis/QML/scripts/qgd.py:14`; `QGD_Delta_Reproducibility/config/main_config.yaml:22`
* EXPERIMENT DEFINITION: package registry E1_frozen_main (primary frozen evaluation) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:6`; `analysis/QML/QML_PROTOCOL.md:23`; `analysis/S1/S1_PROTOCOL.md:36`)
* EVIDENCE-REGISTRY ROW(S): "TRAIN formulas / molecules" [VERIFIED]

**D03CA** — CAL formulas / molecules of the seeded formula-level split (seed 20260928) (§3.12; origin: frozen primary evaluation (data set)) — **VERIFIED**

* MANUSCRIPT CLAIM: "219 / 52,532 (CAL)"
* TABLE / FIGURE: Table 1; Figure 2a
* RESULT FILE: `QGD_Delta_Reproducibility/results/main_results/main_results.json` → `dataset.CAL.n_formulas, n_molecules` gives "219 / 52,532 (CAL)"
* ORIGINAL RUN RECORD: `analysis/STAGE1_AUDIT/results/a1_dataset_recount.json` → `portions.CAL.{formulas,molecules}` gives "219 / 52,532 (CAL)"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_main_result.py`
* FUNCTION / CODE BLOCK: `QGD_Delta_Reproducibility/src/preprocessing.py:14`; `analysis/S1/scripts/s1_qm9.py:43`; `analysis/S1/scripts/s1_qm9.py:69`; `analysis/QML/scripts/qml_common.py:23`; `analysis/QML/scripts/frozen_b0.py:13`
* INPUT DATA: analysis/E0/data/qm9_molecules.csv
* CONFIGURATION: `analysis/S1/scripts/s1_qm9.py:18`; `analysis/S1/scripts/s1_qm9.py:19`; `analysis/S1/scripts/s1_qm9.py:20`; `analysis/S1/scripts/s1_qm9.py:21`; `analysis/QML/scripts/qml_common.py:12`; `analysis/QML/scripts/qml_common.py:13`; `analysis/QML/scripts/qml_common.py:14`; `analysis/QML/scripts/krr.py:5`; `analysis/QML/scripts/krr.py:6`; `analysis/QML/scripts/qgd.py:12`; `analysis/QML/scripts/qgd.py:14`; `QGD_Delta_Reproducibility/config/main_config.yaml:22`
* EXPERIMENT DEFINITION: package registry E1_frozen_main (primary frozen evaluation) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:6`; `analysis/QML/QML_PROTOCOL.md:23`; `analysis/S1/S1_PROTOCOL.md:36`)
* EVIDENCE-REGISTRY ROW(S): "CAL formulas / molecules" [VERIFIED]

**D03TE** — TEST formulas / molecules of the seeded formula-level split (seed 20260928) (§3.12; origin: frozen primary evaluation (data set)) — **VERIFIED**

* MANUSCRIPT CLAIM: "271 / 45,913 (TEST)"
* TABLE / FIGURE: Table 1; Figure 2a
* RESULT FILE: `QGD_Delta_Reproducibility/results/main_results/main_results.json` → `dataset.TEST.n_formulas, n_molecules` gives "271 / 45,913 (TEST)"
* ORIGINAL RUN RECORD: `analysis/STAGE1_AUDIT/results/a1_dataset_recount.json` → `portions.TEST.{formulas,molecules}` gives "271 / 45,913 (TEST)"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_main_result.py`
* FUNCTION / CODE BLOCK: `QGD_Delta_Reproducibility/src/preprocessing.py:14`; `analysis/S1/scripts/s1_qm9.py:43`; `analysis/S1/scripts/s1_qm9.py:69`; `analysis/QML/scripts/qml_common.py:23`; `analysis/QML/scripts/frozen_b0.py:13`
* INPUT DATA: analysis/E0/data/qm9_molecules.csv
* CONFIGURATION: `analysis/S1/scripts/s1_qm9.py:18`; `analysis/S1/scripts/s1_qm9.py:19`; `analysis/S1/scripts/s1_qm9.py:20`; `analysis/S1/scripts/s1_qm9.py:21`; `analysis/QML/scripts/qml_common.py:12`; `analysis/QML/scripts/qml_common.py:13`; `analysis/QML/scripts/qml_common.py:14`; `analysis/QML/scripts/krr.py:5`; `analysis/QML/scripts/krr.py:6`; `analysis/QML/scripts/qgd.py:12`; `analysis/QML/scripts/qgd.py:14`; `QGD_Delta_Reproducibility/config/main_config.yaml:22`
* EXPERIMENT DEFINITION: package registry E1_frozen_main (primary frozen evaluation) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:6`; `analysis/QML/QML_PROTOCOL.md:23`; `analysis/S1/S1_PROTOCOL.md:36`)
* EVIDENCE-REGISTRY ROW(S): "TEST formulas / molecules" [VERIFIED]

**D04** — CAL certification graphs and pairs (§3.12; origin: frozen primary evaluation (data set)) — **VERIFIED**

* MANUSCRIPT CLAIM: "143 CAL graphs (1,197 pairs)"
* TABLE / FIGURE: Table 1; Figure 2a
* RESULT FILE: `QGD_Delta_Reproducibility/results/main_results/main_results.json` → `dataset.CAL.n_p1_graphs, n_p1_edges` gives "143 CAL graphs (1,197 pairs)"
* ORIGINAL RUN RECORD: `analysis/STAGE1_AUDIT/results/a1_dataset_recount.json` → `P1_CAL.{graphs,pairs}` gives "143 CAL graphs (1,197 pairs)"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_main_result.py`
* FUNCTION / CODE BLOCK: `QGD_Delta_Reproducibility/src/preprocessing.py:14`; `analysis/S1/scripts/s1_qm9.py:43`; `analysis/S1/scripts/s1_qm9.py:69`; `analysis/QML/scripts/qml_common.py:23`; `analysis/QML/scripts/frozen_b0.py:13`
* INPUT DATA: analysis/E0/data/qm9_molecules.csv
* CONFIGURATION: `analysis/S1/scripts/s1_qm9.py:18`; `analysis/S1/scripts/s1_qm9.py:19`; `analysis/S1/scripts/s1_qm9.py:20`; `analysis/S1/scripts/s1_qm9.py:21`; `analysis/QML/scripts/qml_common.py:12`; `analysis/QML/scripts/qml_common.py:13`; `analysis/QML/scripts/qml_common.py:14`; `analysis/QML/scripts/krr.py:5`; `analysis/QML/scripts/krr.py:6`; `analysis/QML/scripts/qgd.py:12`; `analysis/QML/scripts/qgd.py:14`; `QGD_Delta_Reproducibility/config/main_config.yaml:22`
* EXPERIMENT DEFINITION: package registry E1_frozen_main (primary frozen evaluation) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:6`; `analysis/QML/QML_PROTOCOL.md:23`; `analysis/S1/S1_PROTOCOL.md:36`)
* EVIDENCE-REGISTRY ROW(S): "CAL graphs / pairs" [VERIFIED]

**D05** — TEST graphs, pairs and distinct molecules (§3.12; origin: frozen primary evaluation (data set)) — **VERIFIED**

* MANUSCRIPT CLAIM: "181 TEST graphs (1,534 pairs over 2,749 distinct molecules)"
* TABLE / FIGURE: Table 1; Figure 2a
* RESULT FILE: `QGD_Delta_Reproducibility/results/main_results/main_results.json` → `dataset.TEST.n_p1_graphs, n_p1_edges, n_p1_molecules` gives "181 TEST graphs (1,534 pairs over 2,749 distinct molecules)"
* ORIGINAL RUN RECORD: `analysis/STAGE1_AUDIT/results/a1_dataset_recount.json` → `P1_TEST.{graphs,pairs,unique_molecules}` gives "181 TEST graphs (1,534 pairs over 2,749 distinct molecules)"
* INDEPENDENT RECOUNT: recount of results/main_results/test_edge_certificates.csv (model Q1) gives "181 TEST graphs (1,534 pairs over 2,749 distinct molecules)"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_main_result.py`
* FUNCTION / CODE BLOCK: `QGD_Delta_Reproducibility/src/preprocessing.py:14`; `analysis/S1/scripts/s1_qm9.py:43`; `analysis/S1/scripts/s1_qm9.py:69`; `analysis/QML/scripts/qml_common.py:23`; `analysis/QML/scripts/frozen_b0.py:13`
* INPUT DATA: analysis/E0/data/qm9_molecules.csv
* CONFIGURATION: `analysis/S1/scripts/s1_qm9.py:18`; `analysis/S1/scripts/s1_qm9.py:19`; `analysis/S1/scripts/s1_qm9.py:20`; `analysis/S1/scripts/s1_qm9.py:21`; `analysis/QML/scripts/qml_common.py:12`; `analysis/QML/scripts/qml_common.py:13`; `analysis/QML/scripts/qml_common.py:14`; `analysis/QML/scripts/krr.py:5`; `analysis/QML/scripts/krr.py:6`; `analysis/QML/scripts/qgd.py:12`; `analysis/QML/scripts/qgd.py:14`; `QGD_Delta_Reproducibility/config/main_config.yaml:22`
* EXPERIMENT DEFINITION: package registry E1_frozen_main (primary frozen evaluation) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:6`; `analysis/QML/QML_PROTOCOL.md:23`; `analysis/S1/S1_PROTOCOL.md:36`)
* EVIDENCE-REGISTRY ROW(S): "TEST graphs / pairs / molecules" [VERIFIED]

**D06** — Abstract: size of the held-out test split (Abstract; origin: frozen primary evaluation (data set)) — **VERIFIED**

* MANUSCRIPT CLAIM: "181 formula groups and 1,534 isomer pairs"
* TABLE / FIGURE: Table 1
* RESULT FILE: `QGD_Delta_Reproducibility/results/main_results/main_results.json` → `dataset.TEST.n_p1_graphs, n_p1_edges` gives "181 formula groups and 1,534 isomer pairs"
* ORIGINAL RUN RECORD: `analysis/STAGE1_AUDIT/results/a1_dataset_recount.json` → `P1_TEST` gives "181 formula groups and 1,534 isomer pairs"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_main_result.py`
* FUNCTION / CODE BLOCK: `QGD_Delta_Reproducibility/src/preprocessing.py:14`; `analysis/S1/scripts/s1_qm9.py:43`; `analysis/S1/scripts/s1_qm9.py:69`; `analysis/QML/scripts/qml_common.py:23`; `analysis/QML/scripts/frozen_b0.py:13`
* INPUT DATA: analysis/E0/data/qm9_molecules.csv
* CONFIGURATION: `analysis/S1/scripts/s1_qm9.py:18`; `analysis/S1/scripts/s1_qm9.py:19`; `analysis/S1/scripts/s1_qm9.py:20`; `analysis/S1/scripts/s1_qm9.py:21`; `analysis/QML/scripts/qml_common.py:12`; `analysis/QML/scripts/qml_common.py:13`; `analysis/QML/scripts/qml_common.py:14`; `analysis/QML/scripts/krr.py:5`; `analysis/QML/scripts/krr.py:6`; `analysis/QML/scripts/qgd.py:12`; `analysis/QML/scripts/qgd.py:14`; `QGD_Delta_Reproducibility/config/main_config.yaml:22`
* EXPERIMENT DEFINITION: package registry E1_frozen_main (primary frozen evaluation) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:6`; `analysis/QML/QML_PROTOCOL.md:23`; `analysis/S1/S1_PROTOCOL.md:36`)
* EVIDENCE-REGISTRY ROW(S): "TEST graphs / pairs / molecules" [VERIFIED]

**D07** — TRAIN pairs used only for the scale model and PD-CV (§3.12; origin: frozen primary evaluation (data set)) — **VERIFIED**

* MANUSCRIPT CLAIM: "742 TRAIN pairs in 88 graphs"
* TABLE / FIGURE: Table 1
* RESULT FILE: `QGD_Delta_Reproducibility/results/main_results/main_results.json` → `dataset.TRAIN.n_p1_edges, n_p1_graphs` gives "742 TRAIN pairs in 88 graphs"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_main_result.py`
* FUNCTION / CODE BLOCK: `QGD_Delta_Reproducibility/src/preprocessing.py:14`; `analysis/S1/scripts/s1_qm9.py:43`; `analysis/S1/scripts/s1_qm9.py:69`; `analysis/QML/scripts/qml_common.py:23`; `analysis/QML/scripts/frozen_b0.py:13`
* INPUT DATA: analysis/E0/data/qm9_molecules.csv
* CONFIGURATION: `analysis/S1/scripts/s1_qm9.py:18`; `analysis/S1/scripts/s1_qm9.py:19`; `analysis/S1/scripts/s1_qm9.py:20`; `analysis/S1/scripts/s1_qm9.py:21`; `analysis/QML/scripts/qml_common.py:12`; `analysis/QML/scripts/qml_common.py:13`; `analysis/QML/scripts/qml_common.py:14`; `analysis/QML/scripts/krr.py:5`; `analysis/QML/scripts/krr.py:6`; `analysis/QML/scripts/qgd.py:12`; `analysis/QML/scripts/qgd.py:14`; `QGD_Delta_Reproducibility/config/main_config.yaml:22`
* EXPERIMENT DEFINITION: package registry E1_frozen_main (primary frozen evaluation) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:6`; `analysis/QML/QML_PROTOCOL.md:23`; `analysis/S1/S1_PROTOCOL.md:36`)
* EVIDENCE-REGISTRY ROW(S): "TRAIN pairs / graphs used for the scale model and PD-CV" [RECOMPUTED]
* NOTE: registry status RECOMPUTED: the Stage-1 recount record has no TRAIN-pair entry; single package derivation

**D08** — GFN2-xTB level-identity check (tblite vs MultiXC, within-formula centred, per molecule) (§3.4; origin: diagnostic (classical S2 stage)) — **PARTIALLY TRACEABLE**

* MANUSCRIPT CLAIM: "34,593 TRAIN-formula molecules. After centring the energies within each formula, the median absolute per-molecule difference is 0.0016 kcal/mol (RMS 0.021 kcal/mol)"
* TABLE / FIGURE: Table 6 (panel B)
* RESULT FILE: `QGD_Delta_Reproducibility/results/provenance/xtb_level_check.json` → `n_molecules; median_abs_diff_kcal; rms_diff_kcal` gives "34,593 TRAIN-formula molecules. After centring the energies within each formula, the median absolute per-molecule difference is 0.0016 kcal/mol (RMS 0.021 kcal/mol)"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/trace_xtb_level_check.py`
* FUNCTION / CODE BLOCK: `QGD_Delta_Reproducibility/scripts/trace_xtb_level_check.py:37`; `analysis/S2/scripts/s2_xtb_qm9.py:17`
* INPUT DATA: analysis/E0/data/qm9_molecules.csv; analysis/S2/data/qm9_xtb_tblite.csv
* CONFIGURATION: `QGD_Delta_Reproducibility/scripts/trace_xtb_level_check.py`
* EXPERIMENT DEFINITION: package registry E12_xtb_level_identity (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:82`)
* EVIDENCE-REGISTRY ROW(S): "GFN2-xTB level check: median |Δ| per molecule, within-formula centred (classical S2 analysis)" [RECOMPUTED]
* WHY NOT FULLY TRACEABLE: the original computation was never recorded by a script (only a narrative statement in the S2 stage); the value is a post-hoc read-only re-derivation by the package script (registry status RECOMPUTED)

**F01** — B0 (original certification framework): certified / incorrect (Abstract; origin: frozen primary evaluation) — **VERIFIED**

* MANUSCRIPT CLAIM: "B0 certified 287 pairs (2 incorrect)"
* TABLE / FIGURE: Table 2; Figure 3
* RESULT FILE: `QGD_Delta_Reproducibility/results/main_results/main_results.json` → `models.B0.GFN2-xTB.{n_cert,n_wrong}` gives "B0 certified 287 pairs (2 incorrect)"
* ORIGINAL RUN RECORD: `analysis/QML/results/qml_results.json` → `models.B0.GFN2-xTB.GM.{n_cert,n_wrong}` gives "B0 certified 287 pairs (2 incorrect)"
* INDEPENDENT RECOUNT: recount of test_edge_certificates.csv (model B0) gives "B0 certified 287 pairs (2 incorrect)"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_main_result.py`
* FUNCTION / CODE BLOCK: `QGD_Delta_Reproducibility/src/certification.py:27`; `analysis/S1/scripts/s1_qm9.py:184`; `analysis/S1/scripts/s1_qm9.py:172`; `analysis/QML/scripts/qml_eval.py:34`; `QGD_Delta_Reproducibility/src/data_loading.py:33`
* INPUT DATA: analysis/E0/data/qm9_molecules.csv; analysis/QML/data/preds_<model>.npz (stored per-molecule Δ-predictions); analysis/QML/data/features_ideal.npz (index U)
* CONFIGURATION: `analysis/S1/scripts/s1_qm9.py:18`; `analysis/S1/scripts/s1_qm9.py:19`; `analysis/S1/scripts/s1_qm9.py:20`; `analysis/S1/scripts/s1_qm9.py:21`; `analysis/QML/scripts/qml_common.py:12`; `analysis/QML/scripts/qml_common.py:13`; `analysis/QML/scripts/qml_common.py:14`; `analysis/QML/scripts/krr.py:5`; `analysis/QML/scripts/krr.py:6`; `analysis/QML/scripts/qgd.py:12`; `analysis/QML/scripts/qgd.py:14`; `QGD_Delta_Reproducibility/config/main_config.yaml:22`
* EXPERIMENT DEFINITION: package registry E1_frozen_main (primary frozen evaluation) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:6`; `analysis/QML/QML_PROTOCOL.md:23`; `analysis/S1/S1_PROTOCOL.md:36`)
* EVIDENCE-REGISTRY ROW(S): "B0 (original certifier): certified / incorrect (GFN2-xTB)" [VERIFIED]

**F02** — QGD-Δ: certified / incorrect (Abstract; origin: frozen primary evaluation) — **VERIFIED**

* MANUSCRIPT CLAIM: "QGD-Δ 352 (0 incorrect)"
* TABLE / FIGURE: Table 2; Figure 3
* RESULT FILE: `QGD_Delta_Reproducibility/results/main_results/main_results.json` → `models.Q1.GFN2-xTB.{n_cert,n_wrong}` gives "QGD-Δ 352 (0 incorrect)"
* ORIGINAL RUN RECORD: `analysis/QML/results/qml_results.json` → `models.Q1.GFN2-xTB.GM` gives "QGD-Δ 352 (0 incorrect)"
* INDEPENDENT RECOUNT: recount of test_edge_certificates.csv (model Q1) gives "QGD-Δ 352 (0 incorrect)"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_main_result.py`
* FUNCTION / CODE BLOCK: `QGD_Delta_Reproducibility/src/certification.py:27`; `analysis/S1/scripts/s1_qm9.py:184`; `analysis/S1/scripts/s1_qm9.py:172`; `analysis/QML/scripts/qml_eval.py:34`; `QGD_Delta_Reproducibility/src/data_loading.py:33`; `analysis/QML/scripts/qml_main.py:33`; `analysis/QML/scripts/krr.py:54`; `analysis/QML/scripts/krr.py:41`; `analysis/QML/scripts/krr.py:10`; `analysis/QML/scripts/qgd.py:147`
* INPUT DATA: analysis/E0/data/qm9_molecules.csv; analysis/QML/data/preds_<model>.npz (stored per-molecule Δ-predictions); analysis/QML/data/features_ideal.npz (index U)
* CONFIGURATION: `analysis/S1/scripts/s1_qm9.py:18`; `analysis/S1/scripts/s1_qm9.py:19`; `analysis/S1/scripts/s1_qm9.py:20`; `analysis/S1/scripts/s1_qm9.py:21`; `analysis/QML/scripts/qml_common.py:12`; `analysis/QML/scripts/qml_common.py:13`; `analysis/QML/scripts/qml_common.py:14`; `analysis/QML/scripts/krr.py:5`; `analysis/QML/scripts/krr.py:6`; `analysis/QML/scripts/qgd.py:12`; `analysis/QML/scripts/qgd.py:14`; `QGD_Delta_Reproducibility/config/main_config.yaml:22`
* EXPERIMENT DEFINITION: package registry E1_frozen_main (primary frozen evaluation) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:6`; `analysis/QML/QML_PROTOCOL.md:23`; `analysis/S1/S1_PROTOCOL.md:36`)
* EVIDENCE-REGISTRY ROW(S): "QGD-Δ: certified / incorrect (GFN2-xTB)" [VERIFIED]

**F03** — QGD-Δ − B0 certificate difference and graph-cluster bootstrap CI (Abstract; origin: frozen primary evaluation) — **VERIFIED**

* MANUSCRIPT CLAIM: "+65 certificates (95% graph-cluster bootstrap CI [39, 92]"
* TABLE / FIGURE: Table 2; Figure 3
* RESULT FILE: `QGD_Delta_Reproducibility/results/statistics/main_tests.json` → `tests.GFN2-xTB.B0.{diff,ci95}` gives "+65 certificates (95% graph-cluster bootstrap CI [39, 92]"
* ORIGINAL RUN RECORD: `analysis/QML/results/qml_results.json` → `tests.GFN2-xTB.B0.{diff,ci95}` gives "+65 certificates (95% graph-cluster bootstrap CI [39, 92]"
* INDEPENDENT RECOUNT: difference recounted from test_edge_certificates.csv (CI not recountable without resampling) gives "+65 certificates (95% graph-cluster bootstrap CI [39, 92]"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_main_result.py`
* FUNCTION / CODE BLOCK: `QGD_Delta_Reproducibility/src/statistics.py:24`; `analysis/QML/scripts/qml_eval.py:61`; `QGD_Delta_Reproducibility/src/statistics.py:53`
* INPUT DATA: per-edge certificate vectors from frozen_assess (Q1, B0)
* CONFIGURATION: `analysis/S1/scripts/s1_qm9.py:18`; `analysis/S1/scripts/s1_qm9.py:19`; `analysis/S1/scripts/s1_qm9.py:20`; `analysis/S1/scripts/s1_qm9.py:21`; `analysis/QML/scripts/qml_common.py:12`; `analysis/QML/scripts/qml_common.py:13`; `analysis/QML/scripts/qml_common.py:14`; `analysis/QML/scripts/krr.py:5`; `analysis/QML/scripts/krr.py:6`; `analysis/QML/scripts/qgd.py:12`; `analysis/QML/scripts/qgd.py:14`; `QGD_Delta_Reproducibility/config/main_config.yaml:22`
* EXPERIMENT DEFINITION: package registry E1_frozen_main (primary frozen evaluation) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:6`; `analysis/QML/QML_PROTOCOL.md:23`; `analysis/S1/S1_PROTOCOL.md:36`)
* EVIDENCE-REGISTRY ROW(S): "QGD-Δ − B0: difference and 95% graph-cluster bootstrap CI" [VERIFIED]

**F04** — QGD-Δ − B0 exact sign-flip test, Holm-adjusted p (Abstract; origin: frozen primary evaluation (statistics)) — **VERIFIED**

* MANUSCRIPT CLAIM: "Holm-adjusted p = 4.39 × 10⁻⁶"
* TABLE / FIGURE: Table 2; Figure 3
* RESULT FILE: `QGD_Delta_Reproducibility/results/statistics/exact_signflip.json` → `tests.B0.p_exact_holm` gives "Holm-adjusted p = 4.39 × 10⁻⁶"
* ORIGINAL RUN RECORD: `QGD_Delta_Reproducibility/results/statistics/main_tests.json` → `tests.GFN2-xTB.B0.p_holm_exact (second package derivation, frozen-layer certificates)` gives "Holm-adjusted p = 4.39 × 10⁻⁶"
* INDEPENDENT RECOUNT: blueprint recomputation analysis/QGD_FINAL_PAPER_BLUEPRINT/results/exact_signflip_check.json gives "Holm-adjusted p = 4.39 × 10⁻⁶"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/exact_signflip_check.py`
* FUNCTION / CODE BLOCK: `QGD_Delta_Reproducibility/src/statistics.py:37`; `QGD_Delta_Reproducibility/src/statistics.py:53`; `QGD_Delta_Reproducibility/src/statistics.py:20`; `QGD_Delta_Reproducibility/scripts/exact_signflip_check.py`
* INPUT DATA: analysis/STAGE1_AUDIT/results/a2_cert_<model>.npz
* CONFIGURATION: `analysis/S1/scripts/s1_qm9.py:18`; `analysis/S1/scripts/s1_qm9.py:19`; `analysis/S1/scripts/s1_qm9.py:20`; `analysis/S1/scripts/s1_qm9.py:21`; `analysis/QML/scripts/qml_common.py:12`; `analysis/QML/scripts/qml_common.py:13`; `analysis/QML/scripts/qml_common.py:14`; `analysis/QML/scripts/krr.py:5`; `analysis/QML/scripts/krr.py:6`; `analysis/QML/scripts/qgd.py:12`; `analysis/QML/scripts/qgd.py:14`; `QGD_Delta_Reproducibility/config/main_config.yaml:22`; `QGD_Delta_Reproducibility/config/main_config.yaml:11`; `QGD_Delta_Reproducibility/config/seeds.yaml:12`; `QGD_Delta_Reproducibility/src/statistics.py:37`
* EXPERIMENT DEFINITION: package registry E1_frozen_main (primary frozen evaluation); package registry E13_exact_pvalues; QML protocol §5 (historical Monte-Carlo test) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:6`; `analysis/QML/QML_PROTOCOL.md:23`; `analysis/S1/S1_PROTOCOL.md:36`; `QGD_Delta_Reproducibility/config/experiment_registry.yaml:88`; `analysis/QML/QML_PROTOCOL.md:74`)
* EVIDENCE-REGISTRY ROW(S): "QGD-Δ − B0: exact sign-flip p (raw / Holm over 5 comparators)" [RECOMPUTED]
* NOTE: no recorded original value exists for an exact p (registry status RECOMPUTED); three independent derivations agree

**F05** — QGD-Δ − B0 exact raw p and Holm-adjusted p (§4.1; origin: frozen primary evaluation (statistics)) — **VERIFIED**

* MANUSCRIPT CLAIM: "exact raw p = 2.2 × 10⁻⁶, Holm-adjusted p = 4.39 × 10⁻⁶"
* TABLE / FIGURE: Table 2
* RESULT FILE: `QGD_Delta_Reproducibility/results/statistics/exact_signflip.json` → `tests.B0.{p_exact,p_exact_holm}` gives "exact raw p = 2.2 × 10⁻⁶, Holm-adjusted p = 4.39 × 10⁻⁶"
* ORIGINAL RUN RECORD: `QGD_Delta_Reproducibility/results/statistics/main_tests.json` → `tests.GFN2-xTB.B0.{p_exact,p_holm_exact}` gives "exact raw p = 2.2 × 10⁻⁶, Holm-adjusted p = 4.39 × 10⁻⁶"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/exact_signflip_check.py`
* FUNCTION / CODE BLOCK: `QGD_Delta_Reproducibility/src/statistics.py:37`; `QGD_Delta_Reproducibility/src/statistics.py:53`; `QGD_Delta_Reproducibility/src/statistics.py:20`
* INPUT DATA: analysis/STAGE1_AUDIT/results/a2_cert_<model>.npz
* CONFIGURATION: `analysis/S1/scripts/s1_qm9.py:18`; `analysis/S1/scripts/s1_qm9.py:19`; `analysis/S1/scripts/s1_qm9.py:20`; `analysis/S1/scripts/s1_qm9.py:21`; `analysis/QML/scripts/qml_common.py:12`; `analysis/QML/scripts/qml_common.py:13`; `analysis/QML/scripts/qml_common.py:14`; `analysis/QML/scripts/krr.py:5`; `analysis/QML/scripts/krr.py:6`; `analysis/QML/scripts/qgd.py:12`; `analysis/QML/scripts/qgd.py:14`; `QGD_Delta_Reproducibility/config/main_config.yaml:22`; `QGD_Delta_Reproducibility/config/main_config.yaml:11`; `QGD_Delta_Reproducibility/config/seeds.yaml:12`; `QGD_Delta_Reproducibility/src/statistics.py:37`
* EXPERIMENT DEFINITION: package registry E1_frozen_main (primary frozen evaluation); package registry E13_exact_pvalues; QML protocol §5 (historical Monte-Carlo test) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:6`; `analysis/QML/QML_PROTOCOL.md:23`; `analysis/S1/S1_PROTOCOL.md:36`; `QGD_Delta_Reproducibility/config/experiment_registry.yaml:88`; `analysis/QML/QML_PROTOCOL.md:74`)
* EVIDENCE-REGISTRY ROW(S): "QGD-Δ − B0: exact sign-flip p (raw / Holm over 5 comparators)" [RECOMPUTED]

**F06** — Historical Monte-Carlo Holm p (10⁴ permutations; resolution floor) (§4.1; origin: historical record (statistics)) — **VERIFIED**

* MANUSCRIPT CLAIM: "historical Monte-Carlo Holm p = 0.0005"
* TABLE / FIGURE: Table 2
* RESULT FILE: `QGD_Delta_Reproducibility/results/statistics/main_tests.json` → `tests.GFN2-xTB.B0.p_holm_mc` gives "historical Monte-Carlo Holm p = 0.0005"
* ORIGINAL RUN RECORD: `analysis/QML/results/qml_results.json` → `tests.GFN2-xTB.B0.p_holm` gives "historical Monte-Carlo Holm p = 0.0005"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_main_result.py`
* FUNCTION / CODE BLOCK: `QGD_Delta_Reproducibility/src/statistics.py:24`; `analysis/QML/scripts/qml_eval.py:61`; `QGD_Delta_Reproducibility/src/statistics.py:53`
* INPUT DATA: per-edge certificate vectors (Q1, B0)
* CONFIGURATION: `analysis/S1/scripts/s1_qm9.py:18`; `analysis/S1/scripts/s1_qm9.py:19`; `analysis/S1/scripts/s1_qm9.py:20`; `analysis/S1/scripts/s1_qm9.py:21`; `analysis/QML/scripts/qml_common.py:12`; `analysis/QML/scripts/qml_common.py:13`; `analysis/QML/scripts/qml_common.py:14`; `analysis/QML/scripts/krr.py:5`; `analysis/QML/scripts/krr.py:6`; `analysis/QML/scripts/qgd.py:12`; `analysis/QML/scripts/qgd.py:14`; `QGD_Delta_Reproducibility/config/main_config.yaml:22`; `QGD_Delta_Reproducibility/config/main_config.yaml:11`; `QGD_Delta_Reproducibility/config/seeds.yaml:12`; `QGD_Delta_Reproducibility/src/statistics.py:37`
* EXPERIMENT DEFINITION: package registry E1_frozen_main (primary frozen evaluation); package registry E13_exact_pvalues; QML protocol §5 (historical Monte-Carlo test) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:6`; `analysis/QML/QML_PROTOCOL.md:23`; `analysis/S1/S1_PROTOCOL.md:36`; `QGD_Delta_Reproducibility/config/experiment_registry.yaml:88`; `analysis/QML/QML_PROTOCOL.md:74`)
* EVIDENCE-REGISTRY ROW(S): "QGD-Δ − B0: historical Holm p (10⁴ Monte-Carlo permutations; resolution floor)" [VERIFIED]

**F07** — Formula graphs with more / fewer QGD-Δ certificates than B0 (§4.1; origin: frozen primary evaluation) — **VERIFIED**

* MANUSCRIPT CLAIM: "more certificates in 67 graphs, fewer in 23"
* TABLE / FIGURE: Table 2
* RESULT FILE: `QGD_Delta_Reproducibility/results/statistics/main_tests.json` → `tests.GFN2-xTB.B0.{graphs_better,graphs_worse}` gives "more certificates in 67 graphs, fewer in 23"
* ORIGINAL RUN RECORD: `analysis/QML/results/qml_results.json` → `tests.GFN2-xTB.B0.{graphs_better,graphs_worse}` gives "more certificates in 67 graphs, fewer in 23"
* INDEPENDENT RECOUNT: recount of test_edge_certificates.csv gives "more certificates in 67 graphs, fewer in 23"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_main_result.py`
* FUNCTION / CODE BLOCK: `QGD_Delta_Reproducibility/src/statistics.py:24`; `analysis/QML/scripts/qml_eval.py:61`; `QGD_Delta_Reproducibility/src/statistics.py:53`
* INPUT DATA: per-edge certificate vectors (Q1, B0)
* CONFIGURATION: `analysis/S1/scripts/s1_qm9.py:18`; `analysis/S1/scripts/s1_qm9.py:19`; `analysis/S1/scripts/s1_qm9.py:20`; `analysis/S1/scripts/s1_qm9.py:21`; `analysis/QML/scripts/qml_common.py:12`; `analysis/QML/scripts/qml_common.py:13`; `analysis/QML/scripts/qml_common.py:14`; `analysis/QML/scripts/krr.py:5`; `analysis/QML/scripts/krr.py:6`; `analysis/QML/scripts/qgd.py:12`; `analysis/QML/scripts/qgd.py:14`; `QGD_Delta_Reproducibility/config/main_config.yaml:22`
* EXPERIMENT DEFINITION: package registry E1_frozen_main (primary frozen evaluation) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:6`; `analysis/QML/QML_PROTOCOL.md:23`; `analysis/S1/S1_PROTOCOL.md:36`)
* EVIDENCE-REGISTRY ROW(S): "QGD-Δ − B0: graphs better / worse" [VERIFIED]

**F08** — Graph coverage, B0 and QGD-Δ (§4.1; origin: frozen primary evaluation) — **VERIFIED**

* MANUSCRIPT CLAIM: "Graph coverage was 0.934 for B0 and 0.961 for QGD-Δ"
* TABLE / FIGURE: Table 2
* RESULT FILE: `QGD_Delta_Reproducibility/results/main_results/main_results.json` → `models.{B0,Q1}.GFN2-xTB.graph_coverage` gives "Graph coverage was 0.934 for B0 and 0.961 for QGD-Δ"
* ORIGINAL RUN RECORD: `analysis/QML/results/qml_results.json` → `models.{B0,Q1}.GFN2-xTB.GM.graph_coverage` gives "Graph coverage was 0.934 for B0 and 0.961 for QGD-Δ"
* INDEPENDENT RECOUNT: recount of test_edge_certificates.csv gives "Graph coverage was 0.934 for B0 and 0.961 for QGD-Δ"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_main_result.py`
* FUNCTION / CODE BLOCK: `QGD_Delta_Reproducibility/src/certification.py:27`; `analysis/S1/scripts/s1_qm9.py:184`; `analysis/S1/scripts/s1_qm9.py:172`; `analysis/QML/scripts/qml_eval.py:34`; `QGD_Delta_Reproducibility/src/data_loading.py:33`
* INPUT DATA: analysis/E0/data/qm9_molecules.csv; analysis/QML/data/preds_<model>.npz (stored per-molecule Δ-predictions); analysis/QML/data/features_ideal.npz (index U)
* CONFIGURATION: `analysis/S1/scripts/s1_qm9.py:18`; `analysis/S1/scripts/s1_qm9.py:19`; `analysis/S1/scripts/s1_qm9.py:20`; `analysis/S1/scripts/s1_qm9.py:21`; `analysis/QML/scripts/qml_common.py:12`; `analysis/QML/scripts/qml_common.py:13`; `analysis/QML/scripts/qml_common.py:14`; `analysis/QML/scripts/krr.py:5`; `analysis/QML/scripts/krr.py:6`; `analysis/QML/scripts/qgd.py:12`; `analysis/QML/scripts/qgd.py:14`; `QGD_Delta_Reproducibility/config/main_config.yaml:22`
* EXPERIMENT DEFINITION: package registry E1_frozen_main (primary frozen evaluation) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:6`; `analysis/QML/QML_PROTOCOL.md:23`; `analysis/S1/S1_PROTOCOL.md:36`)
* EVIDENCE-REGISTRY ROW(S): "B0 (original certifier): graph coverage" [VERIFIED]

**F09** — TEST molecules still requiring a reference calculation (§4.1; origin: frozen primary evaluation) — **VERIFIED**

* MANUSCRIPT CLAIM: "fell from 2,256 to 2,155 of 2,749"
* TABLE / FIGURE: Table 2
* RESULT FILE: `QGD_Delta_Reproducibility/results/main_results/main_results.json` → `models.{B0,Q1}.GFN2-xTB.reference_molecules_needed / _total` gives "fell from 2,256 to 2,155 of 2,749"
* ORIGINAL RUN RECORD: `analysis/QML/results/qml_results.json` → `models.{B0,Q1}.GFN2-xTB.GM.reference_molecules_needed` gives "fell from 2,256 to 2,155 of 2,749"
* INDEPENDENT RECOUNT: recount of test_edge_certificates.csv gives "fell from 2,256 to 2,155 of 2,749"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_main_result.py`
* FUNCTION / CODE BLOCK: `QGD_Delta_Reproducibility/src/certification.py:27`; `analysis/S1/scripts/s1_qm9.py:184`; `analysis/S1/scripts/s1_qm9.py:172`; `analysis/QML/scripts/qml_eval.py:34`; `QGD_Delta_Reproducibility/src/data_loading.py:33`
* INPUT DATA: analysis/E0/data/qm9_molecules.csv; analysis/QML/data/preds_<model>.npz (stored per-molecule Δ-predictions); analysis/QML/data/features_ideal.npz (index U)
* CONFIGURATION: `analysis/S1/scripts/s1_qm9.py:18`; `analysis/S1/scripts/s1_qm9.py:19`; `analysis/S1/scripts/s1_qm9.py:20`; `analysis/S1/scripts/s1_qm9.py:21`; `analysis/QML/scripts/qml_common.py:12`; `analysis/QML/scripts/qml_common.py:13`; `analysis/QML/scripts/qml_common.py:14`; `analysis/QML/scripts/krr.py:5`; `analysis/QML/scripts/krr.py:6`; `analysis/QML/scripts/qgd.py:12`; `analysis/QML/scripts/qgd.py:14`; `QGD_Delta_Reproducibility/config/main_config.yaml:22`
* EXPERIMENT DEFINITION: package registry E1_frozen_main (primary frozen evaluation) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:6`; `analysis/QML/QML_PROTOCOL.md:23`; `analysis/S1/S1_PROTOCOL.md:36`)
* EVIDENCE-REGISTRY ROW(S): "B0 → QGD-Δ: TEST reference molecules still needed" [VERIFIED]

**F10** — Pair-residual MAE, B0 → QGD-Δ (§4.1; origin: frozen primary evaluation) — **VERIFIED**

* MANUSCRIPT CLAIM: "pair-residual MAE from 3.39 to 2.72 kcal/mol"
* TABLE / FIGURE: Table 2
* RESULT FILE: `QGD_Delta_Reproducibility/results/main_results/main_results.json` → `models.{B0,Q1}.GFN2-xTB.mae_pair_residual` gives "pair-residual MAE from 3.39 to 2.72 kcal/mol"
* ORIGINAL RUN RECORD: `analysis/QML/results/qml_results.json` → `models.{B0,Q1}.GFN2-xTB.pred.mae_pair_residual` gives "pair-residual MAE from 3.39 to 2.72 kcal/mol"
* INDEPENDENT RECOUNT: recount |dhat − dref| from test_edge_certificates.csv gives "pair-residual MAE from 3.39 to 2.72 kcal/mol"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_main_result.py`
* FUNCTION / CODE BLOCK: `QGD_Delta_Reproducibility/src/certification.py:27`; `analysis/S1/scripts/s1_qm9.py:184`; `analysis/S1/scripts/s1_qm9.py:172`; `analysis/QML/scripts/qml_eval.py:34`; `QGD_Delta_Reproducibility/src/data_loading.py:33`
* INPUT DATA: analysis/E0/data/qm9_molecules.csv; analysis/QML/data/preds_<model>.npz (stored per-molecule Δ-predictions); analysis/QML/data/features_ideal.npz (index U)
* CONFIGURATION: `analysis/S1/scripts/s1_qm9.py:18`; `analysis/S1/scripts/s1_qm9.py:19`; `analysis/S1/scripts/s1_qm9.py:20`; `analysis/S1/scripts/s1_qm9.py:21`; `analysis/QML/scripts/qml_common.py:12`; `analysis/QML/scripts/qml_common.py:13`; `analysis/QML/scripts/qml_common.py:14`; `analysis/QML/scripts/krr.py:5`; `analysis/QML/scripts/krr.py:6`; `analysis/QML/scripts/qgd.py:12`; `analysis/QML/scripts/qgd.py:14`; `QGD_Delta_Reproducibility/config/main_config.yaml:22`
* EXPERIMENT DEFINITION: package registry E1_frozen_main (primary frozen evaluation) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:6`; `analysis/QML/QML_PROTOCOL.md:23`; `analysis/S1/S1_PROTOCOL.md:36`)
* NOTE: not an evidence-registry row; traced through Table 2 (generate_tables.py reads main_results.json)

**F11** — Median calibrated bound, B0 → QGD-Δ (§4.1; origin: frozen primary evaluation) — **VERIFIED**

* MANUSCRIPT CLAIM: "median bound rose from 10.56 to 11.49 kcal/mol"
* TABLE / FIGURE: Table 2
* RESULT FILE: `QGD_Delta_Reproducibility/results/main_results/main_results.json` → `models.{B0,Q1}.GFN2-xTB.median_bound_kcal` gives "median bound rose from 10.56 to 11.49 kcal/mol"
* ORIGINAL RUN RECORD: `analysis/QML/results/qml_results.json` → `models.{B0,Q1}.GFN2-xTB.GM.median_bound_kcal` gives "median bound rose from 10.56 to 11.49 kcal/mol"
* INDEPENDENT RECOUNT: recount of test_edge_certificates.csv gives "median bound rose from 10.56 to 11.49 kcal/mol"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_main_result.py`
* FUNCTION / CODE BLOCK: `QGD_Delta_Reproducibility/src/certification.py:27`; `analysis/S1/scripts/s1_qm9.py:184`; `analysis/S1/scripts/s1_qm9.py:172`; `analysis/QML/scripts/qml_eval.py:34`; `QGD_Delta_Reproducibility/src/data_loading.py:33`
* INPUT DATA: analysis/E0/data/qm9_molecules.csv; analysis/QML/data/preds_<model>.npz (stored per-molecule Δ-predictions); analysis/QML/data/features_ideal.npz (index U)
* CONFIGURATION: `analysis/S1/scripts/s1_qm9.py:18`; `analysis/S1/scripts/s1_qm9.py:19`; `analysis/S1/scripts/s1_qm9.py:20`; `analysis/S1/scripts/s1_qm9.py:21`; `analysis/QML/scripts/qml_common.py:12`; `analysis/QML/scripts/qml_common.py:13`; `analysis/QML/scripts/qml_common.py:14`; `analysis/QML/scripts/krr.py:5`; `analysis/QML/scripts/krr.py:6`; `analysis/QML/scripts/qgd.py:12`; `analysis/QML/scripts/qgd.py:14`; `QGD_Delta_Reproducibility/config/main_config.yaml:22`
* EXPERIMENT DEFINITION: package registry E1_frozen_main (primary frozen evaluation) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:6`; `analysis/QML/QML_PROTOCOL.md:23`; `analysis/S1/S1_PROTOCOL.md:36`)
* EVIDENCE-REGISTRY ROW(S): "B0 → QGD-Δ: median bound (kcal/mol)" [VERIFIED]

**F12** — 0 vs 2 incorrect certificates: exact binomial p (descriptive) (§3.14; origin: frozen primary evaluation (statistics)) — **PARTIALLY TRACEABLE** (STORED-RESULT PROVENANCE; `DATA_PROVENANCE.md` §6.3)

* MANUSCRIPT CLAIM: "exact binomial p = 0.5"
* TABLE / FIGURE: —
* RESULT FILE: `analysis/STAGE1_AUDIT/results/a3_statistics.json` → `wrong_certificates.exact_binomial_p_2_vs_0` gives "exact binomial p = 0.5"
* SCRIPT: `analysis/STAGE1_AUDIT/scripts/a3_statistics.py`
* FUNCTION / CODE BLOCK: `analysis/STAGE1_AUDIT/scripts/a3_statistics.py:100`
* INPUT DATA: analysis/STAGE1_AUDIT/results/a2_cert_<model>.npz
* CONFIGURATION: `analysis/S1/scripts/s1_qm9.py:18`; `analysis/S1/scripts/s1_qm9.py:19`; `analysis/S1/scripts/s1_qm9.py:20`; `analysis/S1/scripts/s1_qm9.py:21`; `analysis/QML/scripts/qml_common.py:12`; `analysis/QML/scripts/qml_common.py:13`; `analysis/QML/scripts/qml_common.py:14`; `analysis/QML/scripts/krr.py:5`; `analysis/QML/scripts/krr.py:6`; `analysis/QML/scripts/qgd.py:12`; `analysis/QML/scripts/qgd.py:14`; `QGD_Delta_Reproducibility/config/main_config.yaml:22`; `QGD_Delta_Reproducibility/config/main_config.yaml:11`; `QGD_Delta_Reproducibility/config/seeds.yaml:12`; `QGD_Delta_Reproducibility/src/statistics.py:37`
* EXPERIMENT DEFINITION: package registry E1_frozen_main (primary frozen evaluation); package registry E13_exact_pvalues; QML protocol §5 (historical Monte-Carlo test) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:6`; `analysis/QML/QML_PROTOCOL.md:23`; `analysis/S1/S1_PROTOCOL.md:36`; `QGD_Delta_Reproducibility/config/experiment_registry.yaml:88`; `analysis/QML/QML_PROTOCOL.md:74`)
* EVIDENCE-REGISTRY ROW(S): "0 vs 2 incorrect certificates: exact binomial p (descriptive only)" [VERIFIED]
* WHY NOT FULLY TRACEABLE: single recorded source (Stage-1 audit record); no package script re-derives it (registry lists no script)

**F13** — Conformal rank and number of CAL graphs (§3.11; origin: frozen primary evaluation (certification)) — **VERIFIED**

* MANUSCRIPT CLAIM: "137th smallest score of the n = 143 CAL graphs"
* TABLE / FIGURE: Table 1
* RESULT FILE: `QGD_Delta_Reproducibility/results/main_results/main_results.json` → `models.Q1.GFN2-xTB.{conformal_rank,n_cal_graphs}` gives "137th smallest score of the n = 143 CAL graphs"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_main_result.py`
* FUNCTION / CODE BLOCK: `QGD_Delta_Reproducibility/src/certification.py:27`; `analysis/S1/scripts/s1_qm9.py:184`; `analysis/S1/scripts/s1_qm9.py:172`; `analysis/QML/scripts/qml_eval.py:34`; `QGD_Delta_Reproducibility/src/data_loading.py:33`; `analysis/E1/scripts/e1_common.py:17`; `analysis/E1/scripts/e1_common.py:22`
* INPUT DATA: analysis/E0/data/qm9_molecules.csv; analysis/QML/data/preds_<model>.npz (stored per-molecule Δ-predictions); analysis/QML/data/features_ideal.npz (index U)
* CONFIGURATION: `analysis/S1/scripts/s1_qm9.py:18`; `analysis/S1/scripts/s1_qm9.py:19`; `analysis/S1/scripts/s1_qm9.py:20`; `analysis/S1/scripts/s1_qm9.py:21`; `analysis/QML/scripts/qml_common.py:12`; `analysis/QML/scripts/qml_common.py:13`; `analysis/QML/scripts/qml_common.py:14`; `analysis/QML/scripts/krr.py:5`; `analysis/QML/scripts/krr.py:6`; `analysis/QML/scripts/qgd.py:12`; `analysis/QML/scripts/qgd.py:14`; `QGD_Delta_Reproducibility/config/main_config.yaml:22`
* EXPERIMENT DEFINITION: package registry E1_frozen_main (primary frozen evaluation) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:6`; `analysis/QML/QML_PROTOCOL.md:23`; `analysis/S1/S1_PROTOCOL.md:36`)

**M01** — Mean-field control: certificates, QGD-Δ − MF difference, CI and exact Holm p (Abstract; origin: classical control (matched mean-field)) — **VERIFIED**

* MANUSCRIPT CLAIM: "certified 358 pairs (QGD-Δ - mean-field -6, 95% CI [-26, 14], p = 0.622)"
* TABLE / FIGURE: Table 3; Figure 3
* RESULT FILE: `QGD_Delta_Reproducibility/results/main_results/main_results.json` → `models.B5MF.GFN2-xTB.n_cert; statistics/main_tests.json tests.GFN2-xTB.B5MF.{diff,ci95}; statistics/exact_signflip.json tests.B5MF.p_exact_holm` gives "certified 358 pairs (QGD-Δ - mean-field -6, 95% CI [-26, 14], p = 0.622)"
* ORIGINAL RUN RECORD: `analysis/QML/results/qml_results.json` → `models.B5MF.GM.n_cert; tests.GFN2-xTB.B5MF.{diff,ci95}; (p: a3_statistics 10⁶-permutation estimate)` gives "certified 358 pairs (QGD-Δ - mean-field -6, 95% CI [-26, 14], p = 0.622)"
* INDEPENDENT RECOUNT: recount of test_edge_certificates.csv (counts and difference) gives "certified 358 pairs (QGD-Δ - mean-field -6, 95% CI [-26, 14], p = 0.622)"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_main_result.py; QGD_Delta_Reproducibility/scripts/exact_signflip_check.py`
* FUNCTION / CODE BLOCK: `QGD_Delta_Reproducibility/src/certification.py:27`; `analysis/S1/scripts/s1_qm9.py:184`; `analysis/S1/scripts/s1_qm9.py:172`; `analysis/QML/scripts/qml_eval.py:34`; `QGD_Delta_Reproducibility/src/data_loading.py:33`; `QGD_Delta_Reproducibility/src/statistics.py:24`; `analysis/QML/scripts/qml_eval.py:61`; `QGD_Delta_Reproducibility/src/statistics.py:53`; `QGD_Delta_Reproducibility/src/statistics.py:37`; `QGD_Delta_Reproducibility/src/statistics.py:53`; `QGD_Delta_Reproducibility/src/statistics.py:20`; `analysis/QML/scripts/qgd.py:123`; `analysis/QML/scripts/qgd.py:184`
* INPUT DATA: analysis/E0/data/qm9_molecules.csv; analysis/QML/data/preds_<model>.npz (stored per-molecule Δ-predictions); analysis/QML/data/features_ideal.npz (index U)
* CONFIGURATION: `analysis/S1/scripts/s1_qm9.py:18`; `analysis/S1/scripts/s1_qm9.py:19`; `analysis/S1/scripts/s1_qm9.py:20`; `analysis/S1/scripts/s1_qm9.py:21`; `analysis/QML/scripts/qml_common.py:12`; `analysis/QML/scripts/qml_common.py:13`; `analysis/QML/scripts/qml_common.py:14`; `analysis/QML/scripts/krr.py:5`; `analysis/QML/scripts/krr.py:6`; `analysis/QML/scripts/qgd.py:12`; `analysis/QML/scripts/qgd.py:14`; `QGD_Delta_Reproducibility/config/main_config.yaml:22`
* EXPERIMENT DEFINITION: package registry E1_frozen_main (primary frozen evaluation) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:6`; `analysis/QML/QML_PROTOCOL.md:23`; `analysis/S1/S1_PROTOCOL.md:36`)
* EVIDENCE-REGISTRY ROW(S): "QGD-Δ − MF: difference, CI, exact Holm p" [VERIFIED]

**M02** — QGD-Δ − MF exact Holm p (frozen draw) (§4.2; origin: classical control (matched mean-field)) — **VERIFIED**

* MANUSCRIPT CLAIM: "exact Holm p = 0.622"
* TABLE / FIGURE: Table 3
* RESULT FILE: `QGD_Delta_Reproducibility/results/statistics/exact_signflip.json` → `tests.B5MF.p_exact_holm` gives "exact Holm p = 0.622"
* ORIGINAL RUN RECORD: `analysis/STAGE1_AUDIT/results/a3_statistics.json` → `tests.B5MF.p_signflip_mc_1e6 (10⁶-permutation Monte-Carlo, raw)` gives "exact Holm p = 0.622"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/exact_signflip_check.py`
* FUNCTION / CODE BLOCK: `QGD_Delta_Reproducibility/src/statistics.py:37`; `QGD_Delta_Reproducibility/src/statistics.py:53`; `QGD_Delta_Reproducibility/src/statistics.py:20`
* INPUT DATA: analysis/STAGE1_AUDIT/results/a2_cert_<model>.npz
* CONFIGURATION: `analysis/S1/scripts/s1_qm9.py:18`; `analysis/S1/scripts/s1_qm9.py:19`; `analysis/S1/scripts/s1_qm9.py:20`; `analysis/S1/scripts/s1_qm9.py:21`; `analysis/QML/scripts/qml_common.py:12`; `analysis/QML/scripts/qml_common.py:13`; `analysis/QML/scripts/qml_common.py:14`; `analysis/QML/scripts/krr.py:5`; `analysis/QML/scripts/krr.py:6`; `analysis/QML/scripts/qgd.py:12`; `analysis/QML/scripts/qgd.py:14`; `QGD_Delta_Reproducibility/config/main_config.yaml:22`; `QGD_Delta_Reproducibility/config/main_config.yaml:11`; `QGD_Delta_Reproducibility/config/seeds.yaml:12`; `QGD_Delta_Reproducibility/src/statistics.py:37`
* EXPERIMENT DEFINITION: package registry E1_frozen_main (primary frozen evaluation); package registry E13_exact_pvalues; QML protocol §5 (historical Monte-Carlo test) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:6`; `analysis/QML/QML_PROTOCOL.md:23`; `analysis/S1/S1_PROTOCOL.md:36`; `QGD_Delta_Reproducibility/config/experiment_registry.yaml:88`; `analysis/QML/QML_PROTOCOL.md:74`)
* EVIDENCE-REGISTRY ROW(S): "QGD-Δ − MF exact p agrees with the Stage-1 10⁶-permutation estimate" [VERIFIED]
* NOTE: Holm leaves this p unchanged because it is the largest of the five; the Stage-1 10⁶-permutation raw estimate agrees to 3 decimals

**M03** — Correlation of QGD-Δ and MF per-molecule predictions (Abstract; origin: classical control (matched mean-field)) — **VERIFIED**

* MANUSCRIPT CLAIM: "correlated at r = 0.85"
* TABLE / FIGURE: Table 3 (notes)
* RESULT FILE: `QGD_Delta_Reproducibility/results/main_results/main_results.json` → `correlation_Q1_MF.molecule_pearson` gives "correlated at r = 0.85"
* ORIGINAL RUN RECORD: `analysis/STAGE1_AUDIT/results/a3_statistics.json` → `correlation.molecule_level_pearson_Q1_B5MF` gives "correlated at r = 0.85"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_main_result.py`
* FUNCTION / CODE BLOCK: `QGD_Delta_Reproducibility/scripts/reproduce_main_result.py:113`
* INPUT DATA: analysis/QML/data/preds_Q1.npz; analysis/QML/data/preds_B5MF.npz
* CONFIGURATION: `analysis/S1/scripts/s1_qm9.py:18`; `analysis/S1/scripts/s1_qm9.py:19`; `analysis/S1/scripts/s1_qm9.py:20`; `analysis/S1/scripts/s1_qm9.py:21`; `analysis/QML/scripts/qml_common.py:12`; `analysis/QML/scripts/qml_common.py:13`; `analysis/QML/scripts/qml_common.py:14`; `analysis/QML/scripts/krr.py:5`; `analysis/QML/scripts/krr.py:6`; `analysis/QML/scripts/qgd.py:12`; `analysis/QML/scripts/qgd.py:14`; `QGD_Delta_Reproducibility/config/main_config.yaml:22`
* EXPERIMENT DEFINITION: package registry E1_frozen_main (primary frozen evaluation) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:6`; `analysis/QML/QML_PROTOCOL.md:23`; `analysis/S1/S1_PROTOCOL.md:36`)
* EVIDENCE-REGISTRY ROW(S): "Pearson r of QGD-Δ and MF predictions: molecule level (2,749) / pair level (1,534)" [VERIFIED]

**M04** — Molecule- and pair-level correlations of QGD-Δ and MF (§4.2; origin: classical control (matched mean-field)) — **VERIFIED**

* MANUSCRIPT CLAIM: "r = 0.85 (molecule level, 2,749 molecules), and their pair differences at r = 0.73 (pair level, 1,534 pairs)"
* TABLE / FIGURE: Table 3 (notes)
* RESULT FILE: `QGD_Delta_Reproducibility/results/main_results/main_results.json` → `correlation_Q1_MF.{molecule_pearson,n_molecules,pair_pearson,n_pairs}` gives "r = 0.85 (molecule level, 2,749 molecules), and their pair differences at r = 0.73 (pair level, 1,534 pairs)"
* ORIGINAL RUN RECORD: `analysis/STAGE1_AUDIT/results/a3_statistics.json` → `correlation.{molecule_level_pearson_Q1_B5MF, pair_level_pearson_Q1_B5MF_of_predicted_differential_error}` gives "r = 0.85 (molecule level, 2,749 molecules), and their pair differences at r = 0.73 (pair level, 1,534 pairs)"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_main_result.py`
* FUNCTION / CODE BLOCK: `QGD_Delta_Reproducibility/scripts/reproduce_main_result.py:113`
* INPUT DATA: analysis/QML/data/preds_Q1.npz; analysis/QML/data/preds_B5MF.npz
* CONFIGURATION: `analysis/S1/scripts/s1_qm9.py:18`; `analysis/S1/scripts/s1_qm9.py:19`; `analysis/S1/scripts/s1_qm9.py:20`; `analysis/S1/scripts/s1_qm9.py:21`; `analysis/QML/scripts/qml_common.py:12`; `analysis/QML/scripts/qml_common.py:13`; `analysis/QML/scripts/qml_common.py:14`; `analysis/QML/scripts/krr.py:5`; `analysis/QML/scripts/krr.py:6`; `analysis/QML/scripts/qgd.py:12`; `analysis/QML/scripts/qgd.py:14`; `QGD_Delta_Reproducibility/config/main_config.yaml:22`
* EXPERIMENT DEFINITION: package registry E1_frozen_main (primary frozen evaluation) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:6`; `analysis/QML/QML_PROTOCOL.md:23`; `analysis/S1/S1_PROTOCOL.md:36`)
* EVIDENCE-REGISTRY ROW(S): "Pearson r of QGD-Δ and MF predictions: molecule level (2,749) / pair level (1,534)" [VERIFIED]

**M05** — Mean-field control: incorrect certificates and graph coverage (§4.2; origin: classical control (matched mean-field)) — **VERIFIED**

* MANUSCRIPT CLAIM: "(0 incorrect; graph coverage 0.928)"
* TABLE / FIGURE: Table 3
* RESULT FILE: `QGD_Delta_Reproducibility/results/main_results/main_results.json` → `models.B5MF.GFN2-xTB.{n_wrong,graph_coverage}` gives "(0 incorrect; graph coverage 0.928)"
* ORIGINAL RUN RECORD: `analysis/QML/results/qml_results.json` → `models.B5MF.GM` gives "(0 incorrect; graph coverage 0.928)"
* INDEPENDENT RECOUNT: recount of test_edge_certificates.csv gives "(0 incorrect; graph coverage 0.928)"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_main_result.py`
* FUNCTION / CODE BLOCK: `QGD_Delta_Reproducibility/src/certification.py:27`; `analysis/S1/scripts/s1_qm9.py:184`; `analysis/S1/scripts/s1_qm9.py:172`; `analysis/QML/scripts/qml_eval.py:34`; `QGD_Delta_Reproducibility/src/data_loading.py:33`
* INPUT DATA: analysis/E0/data/qm9_molecules.csv; analysis/QML/data/preds_<model>.npz (stored per-molecule Δ-predictions); analysis/QML/data/features_ideal.npz (index U)
* CONFIGURATION: `analysis/S1/scripts/s1_qm9.py:18`; `analysis/S1/scripts/s1_qm9.py:19`; `analysis/S1/scripts/s1_qm9.py:20`; `analysis/S1/scripts/s1_qm9.py:21`; `analysis/QML/scripts/qml_common.py:12`; `analysis/QML/scripts/qml_common.py:13`; `analysis/QML/scripts/qml_common.py:14`; `analysis/QML/scripts/krr.py:5`; `analysis/QML/scripts/krr.py:6`; `analysis/QML/scripts/qgd.py:12`; `analysis/QML/scripts/qgd.py:14`; `QGD_Delta_Reproducibility/config/main_config.yaml:22`
* EXPERIMENT DEFINITION: package registry E1_frozen_main (primary frozen evaluation) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:6`; `analysis/QML/QML_PROTOCOL.md:23`; `analysis/S1/S1_PROTOCOL.md:36`)
* EVIDENCE-REGISTRY ROW(S): "Mean-field control: graph coverage" [VERIFIED]

**M06** — Interaction-off control (U = 0), frozen draw (§4.2; origin: classical control (interaction-off; post hoc)) — **VERIFIED**

* MANUSCRIPT CLAIM: "certified 418 pairs (1 incorrect), 66 more than QGD-Δ (95% CI [43, 90]), with graph coverage 0.928"
* TABLE / FIGURE: Table 3
* RESULT FILE: `QGD_Delta_Reproducibility/results/controls/controls.json` → `stage1_controls.interaction_off_U0.{n_cert,n_wrong,vs_Q1,graph_coverage}` gives "certified 418 pairs (1 incorrect), 66 more than QGD-Δ (95% CI [43, 90]), with graph coverage 0.928"
* ORIGINAL RUN RECORD: `analysis/STAGE1_AUDIT/results/a5_failure_first.json` → `Q1_U0_noninteracting.{n_cert,n_wrong,vs_Q1_retuned,graph_coverage}` gives "certified 418 pairs (1 incorrect), 66 more than QGD-Δ (95% CI [43, 90]), with graph coverage 0.928"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_controls.py`
* FUNCTION / CODE BLOCK: `analysis/STAGE1_AUDIT/scripts/a5_failure_first.py:42`; `analysis/STAGE1_AUDIT/scripts/a5_failure_first.py:67`; `analysis/STAGE1_AUDIT/scripts/krr_runner.py:8`; `analysis/STAGE1_AUDIT/scripts/audit_common.py:40`
* INPUT DATA: analysis/STAGE1_AUDIT/features_U0.npz; analysis/STAGE1_AUDIT/results/a5_failure_first.json
* CONFIGURATION: `analysis/STAGE1_AUDIT/scripts/a5_failure_first.py:42`; `analysis/QML/scripts/qml_common.py:12`; `analysis/QML/scripts/qml_common.py:13`; `analysis/QML/scripts/qml_common.py:14`; `analysis/QML/scripts/krr.py:5`; `analysis/QML/scripts/krr.py:6`
* EXPERIMENT DEFINITION: package registry E4_stage1_ablations (post-hoc) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:28`)
* EVIDENCE-REGISTRY ROW(S): "Interaction off (U = 0): certified / incorrect / coverage" [VERIFIED]
* NOTE: CI from the a5 run's own 10⁵ sign-flip / bootstrap routine (a5_failure_first.py::signflip), not from main_tests.json

**M07** — Composition / bond-count descriptor model C11, frozen draw (§4.2; origin: classical control (descriptor; post hoc)) — **VERIFIED**

* MANUSCRIPT CLAIM: "C11 certified 353 (2 incorrect)"
* TABLE / FIGURE: Table 3
* RESULT FILE: `QGD_Delta_Reproducibility/results/controls/controls.json` → `stage1_controls.composition_bondcount_C11.{n_cert,n_wrong}` gives "C11 certified 353 (2 incorrect)"
* ORIGINAL RUN RECORD: `analysis/STAGE1_AUDIT/results/a5_failure_first.json` → `COMP_descriptor_rbf.{n_cert,n_wrong}` gives "C11 certified 353 (2 incorrect)"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_controls.py`
* FUNCTION / CODE BLOCK: `analysis/STAGE1_AUDIT/scripts/a5_failure_first.py:42`; `analysis/STAGE1_AUDIT/scripts/krr_runner.py:8`
* INPUT DATA: analysis/E0/data/qm9_molecules.csv (11 descriptor columns)
* CONFIGURATION: `analysis/STAGE1_AUDIT/scripts/a5_failure_first.py:42`; `analysis/QML/scripts/qml_common.py:12`; `analysis/QML/scripts/qml_common.py:13`; `analysis/QML/scripts/qml_common.py:14`; `analysis/QML/scripts/krr.py:5`; `analysis/QML/scripts/krr.py:6`
* EXPERIMENT DEFINITION: package registry E4_stage1_ablations (post-hoc) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:28`)
* EVIDENCE-REGISTRY ROW(S): "C11 composition/bond-count descriptors: certified / incorrect" [VERIFIED]

**M08** — Shuffled-label and random-feature controls (§4.2; origin: classical control (negative controls)) — **VERIFIED**

* MANUSCRIPT CLAIM: "certified 200 (3 incorrect) and 208 (2 incorrect)"
* TABLE / FIGURE: Table 3
* RESULT FILE: `QGD_Delta_Reproducibility/results/main_results/main_results.json` → `models.{CTRL_shuffled,CTRL_randfeat}.GFN2-xTB.{n_cert,n_wrong}` gives "certified 200 (3 incorrect) and 208 (2 incorrect)"
* ORIGINAL RUN RECORD: `analysis/QML/results/qml_results.json` → `models.{CTRL_shuffled,CTRL_randfeat}.GM` gives "certified 200 (3 incorrect) and 208 (2 incorrect)"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_main_result.py`
* FUNCTION / CODE BLOCK: `QGD_Delta_Reproducibility/src/certification.py:27`; `analysis/S1/scripts/s1_qm9.py:184`; `analysis/S1/scripts/s1_qm9.py:172`; `analysis/QML/scripts/qml_eval.py:34`; `QGD_Delta_Reproducibility/src/data_loading.py:33`; `analysis/QML/scripts/qml_main.py:116`; `analysis/QML/scripts/qml_main.py:120`
* INPUT DATA: analysis/E0/data/qm9_molecules.csv; analysis/QML/data/preds_<model>.npz (stored per-molecule Δ-predictions); analysis/QML/data/features_ideal.npz (index U)
* CONFIGURATION: `QGD_Delta_Reproducibility/config/seeds.yaml:9`; `QGD_Delta_Reproducibility/config/seeds.yaml:10`; `analysis/S1/scripts/s1_qm9.py:18`; `analysis/S1/scripts/s1_qm9.py:19`; `analysis/S1/scripts/s1_qm9.py:20`; `analysis/S1/scripts/s1_qm9.py:21`; `analysis/QML/scripts/qml_common.py:12`; `analysis/QML/scripts/qml_common.py:13`
* EXPERIMENT DEFINITION: package registry E3_controls (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:22`; `analysis/QML/QML_PROTOCOL.md:81`)
* EVIDENCE-REGISTRY ROW(S): "Shuffled-label control: certified / incorrect (GFN2-xTB)" [VERIFIED]

**M09** — Kernel–target alignment (§4.2; origin: classical control (diagnostic)) — **VERIFIED**

* MANUSCRIPT CLAIM: "0.041 for QGD-Δ, 0.043 for MF, 0.044 for WL and 0.089 for the fingerprint kernel"
* TABLE / FIGURE: —
* RESULT FILE: `QGD_Delta_Reproducibility/results/controls/controls.json` → `stage1_controls.kernel_target_alignment.{Q1,B5MF,B5WL,B4}` gives "0.041 for QGD-Δ, 0.043 for MF, 0.044 for WL and 0.089 for the fingerprint kernel"
* ORIGINAL RUN RECORD: `analysis/QML/results/qml_kernel_audit.json` → `alignment.{Q1,B5MF,B5WL,B4}` gives "0.041 for QGD-Δ, 0.043 for MF, 0.044 for WL and 0.089 for the fingerprint kernel"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_controls.py`
* FUNCTION / CODE BLOCK: `analysis/QML/scripts/qml_kernel_audit.py:44`
* INPUT DATA: analysis/QML/data/features_ideal.npz
* CONFIGURATION: `QGD_Delta_Reproducibility/config/seeds.yaml:9`; `QGD_Delta_Reproducibility/config/seeds.yaml:10`; `analysis/S1/scripts/s1_qm9.py:18`; `analysis/S1/scripts/s1_qm9.py:19`; `analysis/S1/scripts/s1_qm9.py:20`; `analysis/S1/scripts/s1_qm9.py:21`; `analysis/QML/scripts/qml_common.py:12`; `analysis/QML/scripts/qml_common.py:13`
* EXPERIMENT DEFINITION: package registry E3_controls (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:22`; `analysis/QML/QML_PROTOCOL.md:81`)
* EVIDENCE-REGISTRY ROW(S): "Kernel–target alignment: QGD-Δ / MF / WL / fingerprint" [VERIFIED]
* NOTE: controls.json copies qml_kernel_audit.json; the registry row compares the file with itself (single recorded source)

**M10** — Single-block feature ablations, QGD-Δ and MF (§4.4; origin: robustness analysis (post-hoc ablation)) — **PARTIALLY TRACEABLE**

* MANUSCRIPT CLAIM: "76 pairs with the excitation-number block only, 349 with the element block only and 307 with the bond-order block only; the corresponding mean-field values were 230, 302 and 299"
* TABLE / FIGURE: Table 6 (panel B) — see note
* RESULT FILE: `QGD_Delta_Reproducibility/results/controls/controls.json` → `stage1_controls.feature_blocks.{Q1,B5MF}_only{PN,EL,BO}.n_cert` gives "76 pairs with the excitation-number block only, 349 with the element block only and 307 with the bond-order block only; the corresponding mean-field values were 230, 302 and 299"
* ORIGINAL RUN RECORD: `analysis/STAGE1_AUDIT/results/a5_failure_first.json` → `{Q1,B5MF}_only{PN,EL,BO}.n_cert` gives "76 pairs with the excitation-number block only, 349 with the element block only and 307 with the bond-order block only; the corresponding mean-field values were 230, 302 and 299"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_controls.py`
* FUNCTION / CODE BLOCK: `analysis/STAGE1_AUDIT/scripts/a5_failure_first.py:42`
* INPUT DATA: analysis/QML/data/features_ideal.npz (column blocks)
* CONFIGURATION: `analysis/STAGE1_AUDIT/scripts/a5_failure_first.py:42`; `analysis/QML/scripts/qml_common.py:12`; `analysis/QML/scripts/qml_common.py:13`; `analysis/QML/scripts/qml_common.py:14`; `analysis/QML/scripts/krr.py:5`; `analysis/QML/scripts/krr.py:6`
* EXPERIMENT DEFINITION: package registry E4_stage1_ablations (post-hoc) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:28`)
* EVIDENCE-REGISTRY ROW(S): "Feature-block ablation, excitation-number block only: QGD-Δ / MF" [VERIFIED]
* WHY NOT FULLY TRACEABLE: the manuscript cites 'Table 6, panel B and Supplementary S3' but Table 6 panel B does not contain the block-ablation numbers and Supplementary S3 is an outline only; the values are traceable to controls.json / a5_failure_first.json

**K01** — Classical learners: certificates (Abstract; origin: classical control (baselines)) — **VERIFIED**

* MANUSCRIPT CLAIM: "Weisfeiler–Lehman kernel 523, fingerprint kernel 505, gradient boosting 615"
* TABLE / FIGURE: Table 3; Figure 3
* RESULT FILE: `QGD_Delta_Reproducibility/results/main_results/main_results.json` → `models.{B5WL,B4,B3}.GFN2-xTB.n_cert` gives "Weisfeiler–Lehman kernel 523, fingerprint kernel 505, gradient boosting 615"
* ORIGINAL RUN RECORD: `analysis/QML/results/qml_results.json` → `models.{B5WL,B4,B3}.GM.n_cert` gives "Weisfeiler–Lehman kernel 523, fingerprint kernel 505, gradient boosting 615"
* INDEPENDENT RECOUNT: recount of test_edge_certificates.csv gives "Weisfeiler–Lehman kernel 523, fingerprint kernel 505, gradient boosting 615"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_main_result.py`
* FUNCTION / CODE BLOCK: `QGD_Delta_Reproducibility/src/certification.py:27`; `analysis/S1/scripts/s1_qm9.py:184`; `analysis/S1/scripts/s1_qm9.py:172`; `analysis/QML/scripts/qml_eval.py:34`; `QGD_Delta_Reproducibility/src/data_loading.py:33`; `analysis/QML/scripts/qml_main.py:33`; `analysis/QML/scripts/krr.py:54`; `analysis/QML/scripts/krr.py:41`; `analysis/QML/scripts/krr.py:10`; `analysis/QML/scripts/qml_main.py:56`
* INPUT DATA: analysis/E0/data/qm9_molecules.csv; analysis/QML/data/preds_<model>.npz (stored per-molecule Δ-predictions); analysis/QML/data/features_ideal.npz (index U)
* CONFIGURATION: `analysis/S1/scripts/s1_qm9.py:18`; `analysis/S1/scripts/s1_qm9.py:19`; `analysis/S1/scripts/s1_qm9.py:20`; `analysis/S1/scripts/s1_qm9.py:21`; `analysis/QML/scripts/qml_common.py:12`; `analysis/QML/scripts/qml_common.py:13`; `analysis/QML/scripts/qml_common.py:14`; `analysis/QML/scripts/krr.py:5`; `analysis/QML/scripts/krr.py:6`; `analysis/QML/scripts/qgd.py:12`; `analysis/QML/scripts/qgd.py:14`; `QGD_Delta_Reproducibility/config/main_config.yaml:22`
* EXPERIMENT DEFINITION: package registry E1_frozen_main (primary frozen evaluation) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:6`; `analysis/QML/QML_PROTOCOL.md:23`; `analysis/S1/S1_PROTOCOL.md:36`)
* EVIDENCE-REGISTRY ROW(S): "WL kernel: certified / incorrect (GFN2-xTB)" [VERIFIED]

**K02** — Classical baselines: certificates and incorrect certificates (§4.3; origin: classical control (baselines)) — **VERIFIED**

* MANUSCRIPT CLAIM: "WL 523 (0 incorrect), fingerprint kernel 505 (1 incorrect) and gradient boosting 615 (0 incorrect)"
* TABLE / FIGURE: Table 3; Figure 3
* RESULT FILE: `QGD_Delta_Reproducibility/results/main_results/main_results.json` → `models.{B5WL,B4,B3}.GFN2-xTB.{n_cert,n_wrong}` gives "WL 523 (0 incorrect), fingerprint kernel 505 (1 incorrect) and gradient boosting 615 (0 incorrect)"
* ORIGINAL RUN RECORD: `analysis/QML/results/qml_results.json` → `models.{B5WL,B4,B3}.GM` gives "WL 523 (0 incorrect), fingerprint kernel 505 (1 incorrect) and gradient boosting 615 (0 incorrect)"
* INDEPENDENT RECOUNT: recount of test_edge_certificates.csv gives "WL 523 (0 incorrect), fingerprint kernel 505 (1 incorrect) and gradient boosting 615 (0 incorrect)"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_main_result.py`
* FUNCTION / CODE BLOCK: `QGD_Delta_Reproducibility/src/certification.py:27`; `analysis/S1/scripts/s1_qm9.py:184`; `analysis/S1/scripts/s1_qm9.py:172`; `analysis/QML/scripts/qml_eval.py:34`; `QGD_Delta_Reproducibility/src/data_loading.py:33`
* INPUT DATA: analysis/E0/data/qm9_molecules.csv; analysis/QML/data/preds_<model>.npz (stored per-molecule Δ-predictions); analysis/QML/data/features_ideal.npz (index U)
* CONFIGURATION: `analysis/S1/scripts/s1_qm9.py:18`; `analysis/S1/scripts/s1_qm9.py:19`; `analysis/S1/scripts/s1_qm9.py:20`; `analysis/S1/scripts/s1_qm9.py:21`; `analysis/QML/scripts/qml_common.py:12`; `analysis/QML/scripts/qml_common.py:13`; `analysis/QML/scripts/qml_common.py:14`; `analysis/QML/scripts/krr.py:5`; `analysis/QML/scripts/krr.py:6`; `analysis/QML/scripts/qgd.py:12`; `analysis/QML/scripts/qgd.py:14`; `QGD_Delta_Reproducibility/config/main_config.yaml:22`
* EXPERIMENT DEFINITION: package registry E1_frozen_main (primary frozen evaluation) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:6`; `analysis/QML/QML_PROTOCOL.md:23`; `analysis/S1/S1_PROTOCOL.md:36`)
* EVIDENCE-REGISTRY ROW(S): "Fingerprint kernel: certified / incorrect (GFN2-xTB)" [VERIFIED]

**K03** — Baseline − QGD-Δ differences and CIs (WL, fingerprint, gradient boosting) (§4.3; origin: classical control (baselines)) — **VERIFIED**

* MANUSCRIPT CLAIM: "171 [141, 201], 153 [124, 181] and 263 [229, 298]"
* TABLE / FIGURE: Table 3
* RESULT FILE: `QGD_Delta_Reproducibility/results/statistics/main_tests.json` → `tests.GFN2-xTB.{B5WL,B4,B3}.{diff,ci95} (sign reversed)` gives "171 [141, 201], 153 [124, 181] and 263 [229, 298]"
* ORIGINAL RUN RECORD: `analysis/QML/results/qml_results.json` → `tests.GFN2-xTB.{B5WL,B4,B3}` gives "171 [141, 201], 153 [124, 181] and 263 [229, 298]"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_main_result.py`
* FUNCTION / CODE BLOCK: `QGD_Delta_Reproducibility/src/statistics.py:24`; `analysis/QML/scripts/qml_eval.py:61`; `QGD_Delta_Reproducibility/src/statistics.py:53`
* INPUT DATA: per-edge certificate vectors
* CONFIGURATION: `analysis/S1/scripts/s1_qm9.py:18`; `analysis/S1/scripts/s1_qm9.py:19`; `analysis/S1/scripts/s1_qm9.py:20`; `analysis/S1/scripts/s1_qm9.py:21`; `analysis/QML/scripts/qml_common.py:12`; `analysis/QML/scripts/qml_common.py:13`; `analysis/QML/scripts/qml_common.py:14`; `analysis/QML/scripts/krr.py:5`; `analysis/QML/scripts/krr.py:6`; `analysis/QML/scripts/qgd.py:12`; `analysis/QML/scripts/qgd.py:14`; `QGD_Delta_Reproducibility/config/main_config.yaml:22`
* EXPERIMENT DEFINITION: package registry E1_frozen_main (primary frozen evaluation) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:6`; `analysis/QML/QML_PROTOCOL.md:23`; `analysis/S1/S1_PROTOCOL.md:36`)
* EVIDENCE-REGISTRY ROW(S): "QGD-Δ − WL: difference, CI" [VERIFIED]

**K04** — Exact Holm p of the three baseline comparisons (§4.3; origin: classical control (statistics)) — **VERIFIED**

* MANUSCRIPT CLAIM: "exact Holm p < 10⁻¹⁹ in each case"
* TABLE / FIGURE: Table 3
* RESULT FILE: `QGD_Delta_Reproducibility/results/statistics/exact_signflip.json` → `tests.{B5WL,B4,B3}.p_exact_holm (max)` gives "exact Holm p < 10⁻¹⁹ in each case"
* ORIGINAL RUN RECORD: `QGD_Delta_Reproducibility/results/statistics/main_tests.json` → `tests.GFN2-xTB.{B5WL,B4,B3}.p_holm_exact` gives "exact Holm p < 10⁻¹⁹ in each case"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/exact_signflip_check.py`
* FUNCTION / CODE BLOCK: `QGD_Delta_Reproducibility/src/statistics.py:37`; `QGD_Delta_Reproducibility/src/statistics.py:53`; `QGD_Delta_Reproducibility/src/statistics.py:20`
* INPUT DATA: analysis/STAGE1_AUDIT/results/a2_cert_<model>.npz
* CONFIGURATION: `analysis/S1/scripts/s1_qm9.py:18`; `analysis/S1/scripts/s1_qm9.py:19`; `analysis/S1/scripts/s1_qm9.py:20`; `analysis/S1/scripts/s1_qm9.py:21`; `analysis/QML/scripts/qml_common.py:12`; `analysis/QML/scripts/qml_common.py:13`; `analysis/QML/scripts/qml_common.py:14`; `analysis/QML/scripts/krr.py:5`; `analysis/QML/scripts/krr.py:6`; `analysis/QML/scripts/qgd.py:12`; `analysis/QML/scripts/qgd.py:14`; `QGD_Delta_Reproducibility/config/main_config.yaml:22`; `QGD_Delta_Reproducibility/config/main_config.yaml:11`; `QGD_Delta_Reproducibility/config/seeds.yaml:12`; `QGD_Delta_Reproducibility/src/statistics.py:37`
* EXPERIMENT DEFINITION: package registry E1_frozen_main (primary frozen evaluation); package registry E13_exact_pvalues; QML protocol §5 (historical Monte-Carlo test) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:6`; `analysis/QML/QML_PROTOCOL.md:23`; `analysis/S1/S1_PROTOCOL.md:36`; `QGD_Delta_Reproducibility/config/experiment_registry.yaml:88`; `analysis/QML/QML_PROTOCOL.md:74`)
* EVIDENCE-REGISTRY ROW(S): "QGD-Δ − WL: exact Holm p" [RECOMPUTED]

**K05** — Fingerprint kernel under-coverage (graph coverage, CP interval, mean over 200 re-splits) (§4.3; origin: classical control (validity caveat)) — **VERIFIED**

* MANUSCRIPT CLAIM: "(graph coverage 0.906, Clopper–Pearson interval [0.854, 0.944], upper limit below 0.95; mean over 200 CAL/TEST re-splits 0.952)"
* TABLE / FIGURE: Table 3; Figure 3
* RESULT FILE: `QGD_Delta_Reproducibility/results/controls/controls.json` → `caveats.B4_undercoverage.{graph_coverage,cp95,mean_coverage_over_200_resplits}` gives "(graph coverage 0.906, Clopper–Pearson interval [0.854, 0.944], upper limit below 0.95; mean over 200 CAL/TEST re-splits 0.952)"
* ORIGINAL RUN RECORD: `analysis/QML/results/qml_results.json` → `models.B4.GM.{graph_coverage,graph_coverage_cp}; a3b_resplit models.B4.graph_cov_mean` gives "(graph coverage 0.906, Clopper–Pearson interval [0.854, 0.944], upper limit below 0.95; mean over 200 CAL/TEST re-splits 0.952)"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_controls.py`
* FUNCTION / CODE BLOCK: `QGD_Delta_Reproducibility/scripts/reproduce_controls.py:37`; `analysis/E1/scripts/e1_common.py:28`
* INPUT DATA: results/main_results/main_results.json; analysis/STAGE1_AUDIT/results/a3b_resplit.json
* CONFIGURATION: `analysis/S1/scripts/s1_qm9.py:18`; `analysis/S1/scripts/s1_qm9.py:19`; `analysis/S1/scripts/s1_qm9.py:20`; `analysis/S1/scripts/s1_qm9.py:21`; `analysis/QML/scripts/qml_common.py:12`; `analysis/QML/scripts/qml_common.py:13`; `analysis/QML/scripts/qml_common.py:14`; `analysis/QML/scripts/krr.py:5`; `analysis/QML/scripts/krr.py:6`; `analysis/QML/scripts/qgd.py:12`; `analysis/QML/scripts/qgd.py:14`; `QGD_Delta_Reproducibility/config/main_config.yaml:22`
* EXPERIMENT DEFINITION: package registry E1_frozen_main (primary frozen evaluation) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:6`; `analysis/QML/QML_PROTOCOL.md:23`; `analysis/S1/S1_PROTOCOL.md:36`)
* EVIDENCE-REGISTRY ROW(S): "Fingerprint kernel graph coverage and CP interval (under-coverage)" [VERIFIED]

**K06** — Gradient-boosting training-set size vs kernel models (§4.3; origin: classical control (asymmetry)) — **VERIFIED**

* MANUSCRIPT CLAIM: "Gradient boosting was trained on 34,610 molecules, about 4.3 times the 8,000 of the kernel models"
* TABLE / FIGURE: Table 3; Figure 3
* RESULT FILE: `QGD_Delta_Reproducibility/results/controls/controls.json` → `caveats.B3_data_budget.{n_train_B3,n_train_kernel_models,ratio}` gives "Gradient boosting was trained on 34,610 molecules, about 4.3 times the 8,000 of the kernel models"
* ORIGINAL RUN RECORD: `analysis/QML/data/preds_meta.json` → `B3.n_train / Q1.n_train` gives "Gradient boosting was trained on 34,610 molecules, about 4.3 times the 8,000 of the kernel models"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_controls.py`
* FUNCTION / CODE BLOCK: `analysis/QML/scripts/qml_main.py:56`; `analysis/QML/scripts/qml_common.py:13`
* INPUT DATA: analysis/QML/data/preds_meta.json
* CONFIGURATION: `analysis/S1/scripts/s1_qm9.py:18`; `analysis/S1/scripts/s1_qm9.py:19`; `analysis/S1/scripts/s1_qm9.py:20`; `analysis/S1/scripts/s1_qm9.py:21`; `analysis/QML/scripts/qml_common.py:12`; `analysis/QML/scripts/qml_common.py:13`; `analysis/QML/scripts/qml_common.py:14`; `analysis/QML/scripts/krr.py:5`; `analysis/QML/scripts/krr.py:6`; `analysis/QML/scripts/qgd.py:12`; `analysis/QML/scripts/qgd.py:14`; `QGD_Delta_Reproducibility/config/main_config.yaml:22`
* EXPERIMENT DEFINITION: package registry E1_frozen_main (primary frozen evaluation) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:6`; `analysis/QML/QML_PROTOCOL.md:23`; `analysis/S1/S1_PROTOCOL.md:36`)
* EVIDENCE-REGISTRY ROW(S): "Gradient boosting training molecules vs kernel models (ratio)" [VERIFIED]

**K07** — Abstract: gradient-boosting data asymmetry (Abstract; origin: classical control (asymmetry)) — **VERIFIED**

* MANUSCRIPT CLAIM: "about 4.3 times more training data"
* TABLE / FIGURE: Table 3
* RESULT FILE: `QGD_Delta_Reproducibility/results/controls/controls.json` → `caveats.B3_data_budget.ratio` gives "about 4.3 times more training data"
* ORIGINAL RUN RECORD: `analysis/QML/data/preds_meta.json` → `B3.n_train / Q1.n_train` gives "about 4.3 times more training data"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_controls.py`
* FUNCTION / CODE BLOCK: `analysis/QML/scripts/qml_main.py:56`
* INPUT DATA: analysis/QML/data/preds_meta.json
* CONFIGURATION: `analysis/S1/scripts/s1_qm9.py:18`; `analysis/S1/scripts/s1_qm9.py:19`; `analysis/S1/scripts/s1_qm9.py:20`; `analysis/S1/scripts/s1_qm9.py:21`; `analysis/QML/scripts/qml_common.py:12`; `analysis/QML/scripts/qml_common.py:13`; `analysis/QML/scripts/qml_common.py:14`; `analysis/QML/scripts/krr.py:5`; `analysis/QML/scripts/krr.py:6`; `analysis/QML/scripts/qgd.py:12`; `analysis/QML/scripts/qgd.py:14`; `QGD_Delta_Reproducibility/config/main_config.yaml:22`
* EXPERIMENT DEFINITION: package registry E1_frozen_main (primary frozen evaluation) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:6`; `analysis/QML/QML_PROTOCOL.md:23`; `analysis/S1/S1_PROTOCOL.md:36`)
* EVIDENCE-REGISTRY ROW(S): "Gradient boosting training molecules vs kernel models (ratio)" [VERIFIED]

**K08** — WL validity on this split (§4.3; origin: classical control (baselines)) — **VERIFIED**

* MANUSCRIPT CLAIM: "WL is data-matched and valid on this split (coverage 0.961)"
* TABLE / FIGURE: Table 3
* RESULT FILE: `QGD_Delta_Reproducibility/results/main_results/main_results.json` → `models.B5WL.GFN2-xTB.graph_coverage` gives "WL is data-matched and valid on this split (coverage 0.961)"
* ORIGINAL RUN RECORD: `analysis/QML/results/qml_results.json` → `models.B5WL.GM.graph_coverage` gives "WL is data-matched and valid on this split (coverage 0.961)"
* INDEPENDENT RECOUNT: recount of test_edge_certificates.csv gives "WL is data-matched and valid on this split (coverage 0.961)"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_main_result.py`
* FUNCTION / CODE BLOCK: `QGD_Delta_Reproducibility/src/certification.py:27`; `analysis/S1/scripts/s1_qm9.py:184`; `analysis/S1/scripts/s1_qm9.py:172`; `analysis/QML/scripts/qml_eval.py:34`; `QGD_Delta_Reproducibility/src/data_loading.py:33`
* INPUT DATA: analysis/E0/data/qm9_molecules.csv; analysis/QML/data/preds_<model>.npz (stored per-molecule Δ-predictions); analysis/QML/data/features_ideal.npz (index U)
* CONFIGURATION: `analysis/S1/scripts/s1_qm9.py:18`; `analysis/S1/scripts/s1_qm9.py:19`; `analysis/S1/scripts/s1_qm9.py:20`; `analysis/S1/scripts/s1_qm9.py:21`; `analysis/QML/scripts/qml_common.py:12`; `analysis/QML/scripts/qml_common.py:13`; `analysis/QML/scripts/qml_common.py:14`; `analysis/QML/scripts/krr.py:5`; `analysis/QML/scripts/krr.py:6`; `analysis/QML/scripts/qgd.py:12`; `analysis/QML/scripts/qgd.py:14`; `QGD_Delta_Reproducibility/config/main_config.yaml:22`
* EXPERIMENT DEFINITION: package registry E1_frozen_main (primary frozen evaluation) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:6`; `analysis/QML/QML_PROTOCOL.md:23`; `analysis/S1/S1_PROTOCOL.md:36`)
* EVIDENCE-REGISTRY ROW(S): "WL kernel: graph coverage" [VERIFIED]

**K09** — Baselines over 200 CAL/TEST re-splits (WL mean certificates / incorrect; GB and fingerprint means) (§4.3; origin: robustness analysis (post-hoc re-splits)) — **PARTIALLY TRACEABLE** (WL row: STORED-RESULT PROVENANCE; `DATA_PROVENANCE.md` §6.3)

* MANUSCRIPT CLAIM: "it certified 536.6 pairs on average with a mean of 0.005 incorrect certificates per split; gradient boosting and the fingerprint kernel certified 614.1 and 482.6 on average"
* TABLE / FIGURE: Table 6 (panel B, partly)
* RESULT FILE: `analysis/STAGE1_AUDIT/results/a3b_resplit.json` → `models.B5WL.{cert_mean,wrong_mean}; models.{B3,B4}.cert_mean` gives "it certified 536.6 pairs on average with a mean of 0.005 incorrect certificates per split; gradient boosting and the fingerprint kernel certified 614.1 and 482.6 on average"
* ORIGINAL RUN RECORD: `QGD_Delta_Reproducibility/results/controls/controls.json` → `robustness.calibration_test_resplits_200.{B5WL,B3,B4}.cert_mean (copy)` gives "it certified 536.6 pairs on average with a mean of 0.005 incorrect certificates per split; gradient boosting and the fingerprint kernel certified 614.1 and 482.6 on average"
* SCRIPT: `analysis/STAGE1_AUDIT/scripts/a3b_resplit.py`
* FUNCTION / CODE BLOCK: `analysis/STAGE1_AUDIT/scripts/a3b_resplit.py:50`
* INPUT DATA: analysis/QML/data/preds_<model>.npz; frozen certification graphs
* CONFIGURATION: `analysis/STAGE1_AUDIT/scripts/a3b_resplit.py:50`; `QGD_Delta_Reproducibility/config/seeds.yaml:15`
* EXPERIMENT DEFINITION: package registry E6_resplits_and_cal_bootstrap (post-hoc) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:40`)
* EVIDENCE-REGISTRY ROW(S): "WL mean certificates / incorrect over 200 re-splits" [RECORDED]
* WHY NOT FULLY TRACEABLE: single recorded source (Stage-1 audit a3b_resplit.json; registry status RECORDED for the WL row); the WL wrong_mean is not copied into controls.json

**K10** — Frozen MSE-CV hyper-parameter selections at GFN2-xTB (§3.13; origin: frozen primary evaluation (model selection)) — **VERIFIED**

* MANUSCRIPT CLAIM: "QGD-Δ selected (m, λ) = (0.25, 0.01), MF (0.25, 0.001), WL (0.25, 0.01) and the fingerprint kernel (p, λ) = (1, 0.001)"
* TABLE / FIGURE: —
* RESULT FILE: `QGD_Delta_Reproducibility/results/main_results/main_results.json` → `selected_hyperparameters_GFN2.{Q1,B5MF,B5WL,B4}` gives "QGD-Δ selected (m, λ) = (0.25, 0.01), MF (0.25, 0.001), WL (0.25, 0.01) and the fingerprint kernel (p, λ) = (1, 0.001)"
* ORIGINAL RUN RECORD: `analysis/QML/results/qml_results.json` → `meta.<model>.hp[0]` gives "QGD-Δ selected (m, λ) = (0.25, 0.01), MF (0.25, 0.001), WL (0.25, 0.01) and the fingerprint kernel (p, λ) = (1, 0.001)"
* INDEPENDENT RECOUNT: deeper re-execution record main_results.json → refit (QGD-Δ, MF only) gives "QGD-Δ selected (m, λ) = (0.25, 0.01), MF (0.25, 0.001), WL (0.25, 0.01) and the fingerprint kernel (p, λ) = (1, 0.001)"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_main_result.py`
* FUNCTION / CODE BLOCK: `analysis/QML/scripts/qml_main.py:33`; `analysis/QML/scripts/krr.py:54`; `analysis/QML/scripts/krr.py:41`; `analysis/QML/scripts/krr.py:10`
* INPUT DATA: analysis/QML/data/preds_meta.json (copied into qml_results.json meta)
* CONFIGURATION: `analysis/S1/scripts/s1_qm9.py:18`; `analysis/S1/scripts/s1_qm9.py:19`; `analysis/S1/scripts/s1_qm9.py:20`; `analysis/S1/scripts/s1_qm9.py:21`; `analysis/QML/scripts/qml_common.py:12`; `analysis/QML/scripts/qml_common.py:13`; `analysis/QML/scripts/qml_common.py:14`; `analysis/QML/scripts/krr.py:5`; `analysis/QML/scripts/krr.py:6`; `analysis/QML/scripts/qgd.py:12`; `analysis/QML/scripts/qgd.py:14`; `QGD_Delta_Reproducibility/config/main_config.yaml:22`
* EXPERIMENT DEFINITION: package registry E1_frozen_main (primary frozen evaluation) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:6`; `analysis/QML/QML_PROTOCOL.md:23`; `analysis/S1/S1_PROTOCOL.md:36`)
* EVIDENCE-REGISTRY ROW(S): "Frozen MSE-CV selection at GFN2-xTB, QGD-Δ: (m, λ)" [RECORDED]
* NOTE: WL and fingerprint selections are recorded only (registry status RECORDED); QGD-Δ and MF selections were reproduced by the --refit re-execution

**S01** — Stage 2, QGD-Δ, validation-loss selection over 20 draws (Abstract; origin: Stage-2 (validation-loss selection)) — **VERIFIED**

* MANUSCRIPT CLAIM: "257.5 ± 40.3 pairs under validation-loss model selection (above B0 in 5 of 20)"
* TABLE / FIGURE: Table 4; Figure 4
* RESULT FILE: `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` → `representations.Q.MSE.{mean,sd,n_above_B0}` gives "257.5 ± 40.3 pairs under validation-loss model selection (above B0 in 5 of 20)"
* ORIGINAL RUN RECORD: `analysis/STAGE2/results/s2_summary.json` → `representations.Q.MSE.cert.{mean,sd}; per_draw` gives "257.5 ± 40.3 pairs under validation-loss model selection (above B0 in 5 of 20)"
* INDEPENDENT RECOUNT: recount of the 20 per-draw files main/dNN_Q.json gives "257.5 ± 40.3 pairs under validation-loss model selection (above B0 in 5 of 20)"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_stage2.py`
* FUNCTION / CODE BLOCK: `analysis/STAGE2/scripts/s2_main.py:21`; `analysis/STAGE2/scripts/s2_run.py:74`; `analysis/STAGE2/scripts/s2_krr.py:44`; `analysis/STAGE2/scripts/s2_krr.py:80`; `analysis/STAGE2/scripts/s2_common.py:29`; `analysis/STAGE2/scripts/s2_common.py:95`
* INPUT DATA: analysis/STAGE2/results/main/dNN_<rep>.json (20 draws); analysis/STAGE2/results/s2_summary.json
* CONFIGURATION: `analysis/STAGE2/scripts/s2_common.py:29`; `analysis/STAGE2/scripts/s2_krr.py:15`; `analysis/STAGE2/scripts/s2_krr.py:16`; `QGD_Delta_Reproducibility/config/seeds.yaml:22`
* EXPERIMENT DEFINITION: package registry E7_stage2_20_draws; Stage-2 protocol §7.1 (pre-specified) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:46`; `analysis/STAGE2/STAGE2_ENHANCEMENT_PROTOCOL.md:180`)
* EVIDENCE-REGISTRY ROW(S): "Stage 2, QGD-Δ, validation-loss: mean ± SD (range) of 20 draws" [VERIFIED]

**S02** — Stage 2, QGD-Δ, decision-aligned selection over 20 draws (Abstract; origin: Stage-2 (decision-aligned selection) — PIPELINE-SELECTION RESULT) — **VERIFIED**

* MANUSCRIPT CLAIM: "382.9 ± 25.8 under a decision-aligned selection rule"
* TABLE / FIGURE: Table 4; Figure 4
* RESULT FILE: `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` → `representations.Q.PD.{mean,sd}` gives "382.9 ± 25.8 under a decision-aligned selection rule"
* ORIGINAL RUN RECORD: `analysis/STAGE2/results/s2_summary.json` → `representations.Q.PD.cert` gives "382.9 ± 25.8 under a decision-aligned selection rule"
* INDEPENDENT RECOUNT: recount of main/dNN_Q.json gives "382.9 ± 25.8 under a decision-aligned selection rule"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_stage2.py`
* FUNCTION / CODE BLOCK: `analysis/STAGE2/scripts/s2_main.py:21`; `analysis/STAGE2/scripts/s2_run.py:74`; `analysis/STAGE2/scripts/s2_krr.py:44`; `analysis/STAGE2/scripts/s2_krr.py:80`; `analysis/STAGE2/scripts/s2_common.py:29`; `analysis/STAGE2/scripts/s2_common.py:95`
* INPUT DATA: analysis/STAGE2/results/main/dNN_<rep>.json (20 draws); analysis/STAGE2/results/s2_summary.json
* CONFIGURATION: `analysis/STAGE2/scripts/s2_common.py:29`; `analysis/STAGE2/scripts/s2_krr.py:15`; `analysis/STAGE2/scripts/s2_krr.py:16`; `QGD_Delta_Reproducibility/config/seeds.yaml:22`
* EXPERIMENT DEFINITION: package registry E7_stage2_20_draws; Stage-2 protocol §7.1 (pre-specified) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:46`; `analysis/STAGE2/STAGE2_ENHANCEMENT_PROTOCOL.md:180`)
* EVIDENCE-REGISTRY ROW(S): "Stage 2, QGD-Δ, decision-aligned: mean ± SD (range) of 20 draws" [VERIFIED]

**S03** — Stage 2 validation-loss: QGD-Δ mean ± SD, range, draws above B0 (§5; origin: Stage-2 (validation-loss selection)) — **VERIFIED**

* MANUSCRIPT CLAIM: "QGD-Δ certified 257.5 ± 40.3 pairs (range 173–315) and exceeded B0 in only 5 of 20 draws"
* TABLE / FIGURE: Table 4; Figure 4
* RESULT FILE: `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` → `representations.Q.MSE.{mean,sd,min,max,n_above_B0}` gives "QGD-Δ certified 257.5 ± 40.3 pairs (range 173–315) and exceeded B0 in only 5 of 20 draws"
* INDEPENDENT RECOUNT: recount of main/dNN_Q.json gives "QGD-Δ certified 257.5 ± 40.3 pairs (range 173–315) and exceeded B0 in only 5 of 20 draws"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_stage2.py`
* FUNCTION / CODE BLOCK: `analysis/STAGE2/scripts/s2_main.py:21`; `analysis/STAGE2/scripts/s2_run.py:74`; `analysis/STAGE2/scripts/s2_krr.py:44`; `analysis/STAGE2/scripts/s2_krr.py:80`; `analysis/STAGE2/scripts/s2_common.py:29`; `analysis/STAGE2/scripts/s2_common.py:95`
* INPUT DATA: analysis/STAGE2/results/main/dNN_<rep>.json (20 draws); analysis/STAGE2/results/s2_summary.json
* CONFIGURATION: `analysis/STAGE2/scripts/s2_common.py:29`; `analysis/STAGE2/scripts/s2_krr.py:15`; `analysis/STAGE2/scripts/s2_krr.py:16`; `QGD_Delta_Reproducibility/config/seeds.yaml:22`
* EXPERIMENT DEFINITION: package registry E7_stage2_20_draws; Stage-2 protocol §7.1 (pre-specified) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:46`; `analysis/STAGE2/STAGE2_ENHANCEMENT_PROTOCOL.md:180`)
* EVIDENCE-REGISTRY ROW(S): "Stage 2, QGD-Δ, validation-loss: mean ± SD (range) of 20 draws" [VERIFIED]

**S04** — Stage 2 validation-loss: MF mean ± SD (§5; origin: Stage-2 (validation-loss selection)) — **VERIFIED**

* MANUSCRIPT CLAIM: "MF certified 275.3 ± 75.4"
* TABLE / FIGURE: Table 4; Figure 4
* RESULT FILE: `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` → `representations.MF.MSE.{mean,sd}` gives "MF certified 275.3 ± 75.4"
* ORIGINAL RUN RECORD: `analysis/STAGE2/results/s2_summary.json` → `representations.MF.MSE.cert` gives "MF certified 275.3 ± 75.4"
* INDEPENDENT RECOUNT: recount of main/dNN_MF.json gives "MF certified 275.3 ± 75.4"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_stage2.py`
* FUNCTION / CODE BLOCK: `analysis/STAGE2/scripts/s2_main.py:21`; `analysis/STAGE2/scripts/s2_run.py:74`; `analysis/STAGE2/scripts/s2_krr.py:44`; `analysis/STAGE2/scripts/s2_krr.py:80`; `analysis/STAGE2/scripts/s2_common.py:29`; `analysis/STAGE2/scripts/s2_common.py:95`
* INPUT DATA: analysis/STAGE2/results/main/dNN_<rep>.json (20 draws); analysis/STAGE2/results/s2_summary.json
* CONFIGURATION: `analysis/STAGE2/scripts/s2_common.py:29`; `analysis/STAGE2/scripts/s2_krr.py:15`; `analysis/STAGE2/scripts/s2_krr.py:16`; `QGD_Delta_Reproducibility/config/seeds.yaml:22`
* EXPERIMENT DEFINITION: package registry E7_stage2_20_draws; Stage-2 protocol §7.1 (pre-specified) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:46`; `analysis/STAGE2/STAGE2_ENHANCEMENT_PROTOCOL.md:180`)
* EVIDENCE-REGISTRY ROW(S): "Stage 2, Mean-field, validation-loss: mean ± SD (range) of 20 draws" [VERIFIED]

**S05** — Stage 2 decision-aligned: QGD-Δ mean ± SD, range, draws above B0, paired change vs validation-loss (§5; origin: Stage-2 (decision-aligned selection) — PIPELINE-SELECTION RESULT) — **VERIFIED**

* MANUSCRIPT CLAIM: "QGD-Δ certified 382.9 ± 25.8 (range 329–423; above B0 in 20 of 20; paired change relative to validation-loss selection +125.4, 95% CI [103.9, 146.9])"
* TABLE / FIGURE: Table 4; Table 4b; Figure 4
* RESULT FILE: `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` → `representations.Q.PD.{mean,sd,min,max,n_above_B0}; stage2_supplementary.json instability_Q.H6_sd_pd_over_sd_mse` gives "QGD-Δ certified 382.9 ± 25.8 (range 329–423; above B0 in 20 of 20; paired change relative to validation-loss selection +125.4, 95% CI [103.9, 146.9])"
* INDEPENDENT RECOUNT: recount of main/dNN_Q.json (paired change recounted; CI read from s2_summary.json) gives "QGD-Δ certified 382.9 ± 25.8 (range 329–423; above B0 in 20 of 20; paired change relative to validation-loss selection +125.4, 95% CI [103.9, 146.9])"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_stage2.py; QGD_Delta_Reproducibility/scripts/extract_stage2_supplementary.py`
* FUNCTION / CODE BLOCK: `analysis/STAGE2/scripts/s2_main.py:21`; `analysis/STAGE2/scripts/s2_run.py:74`; `analysis/STAGE2/scripts/s2_krr.py:44`; `analysis/STAGE2/scripts/s2_krr.py:80`; `analysis/STAGE2/scripts/s2_common.py:29`; `analysis/STAGE2/scripts/s2_common.py:95`; `analysis/STAGE2/scripts/s2_analysis.py:158`
* INPUT DATA: analysis/STAGE2/results/main/dNN_<rep>.json (20 draws); analysis/STAGE2/results/s2_summary.json
* CONFIGURATION: `analysis/STAGE2/scripts/s2_common.py:29`; `analysis/STAGE2/scripts/s2_krr.py:15`; `analysis/STAGE2/scripts/s2_krr.py:16`; `QGD_Delta_Reproducibility/config/seeds.yaml:22`
* EXPERIMENT DEFINITION: package registry E7_stage2_20_draws; Stage-2 protocol §7.1 (pre-specified) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:46`; `analysis/STAGE2/STAGE2_ENHANCEMENT_PROTOCOL.md:180`)
* EVIDENCE-REGISTRY ROW(S): "QGD-Δ decision-aligned − validation-loss: mean change and CI" [VERIFIED]

**S06** — Stage 2 decision-aligned MF: mean ± SD and failed coverage gate (§5; origin: Stage-2 (decision-aligned selection) — PIPELINE-SELECTION RESULT) — **VERIFIED**

* MANUSCRIPT CLAIM: "377.9 ± 58.6, which then failed the coverage gate (mean coverage 0.922)"
* TABLE / FIGURE: Table 4; Figure 4
* RESULT FILE: `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` → `representations.MF.PD.{mean,sd,mean_graph_coverage,validity_gate_recorded}` gives "377.9 ± 58.6, which then failed the coverage gate (mean coverage 0.922)"
* ORIGINAL RUN RECORD: `analysis/STAGE2/results/s2_summary.json` → `representations.MF.PD.{cert,graph_coverage,validity_gate}` gives "377.9 ± 58.6, which then failed the coverage gate (mean coverage 0.922)"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_stage2.py`
* FUNCTION / CODE BLOCK: `analysis/STAGE2/scripts/s2_main.py:21`; `analysis/STAGE2/scripts/s2_run.py:74`; `analysis/STAGE2/scripts/s2_krr.py:44`; `analysis/STAGE2/scripts/s2_krr.py:80`; `analysis/STAGE2/scripts/s2_common.py:29`; `analysis/STAGE2/scripts/s2_common.py:95`
* INPUT DATA: analysis/STAGE2/results/main/dNN_<rep>.json (20 draws); analysis/STAGE2/results/s2_summary.json
* CONFIGURATION: `analysis/STAGE2/scripts/s2_common.py:29`; `analysis/STAGE2/scripts/s2_krr.py:15`; `analysis/STAGE2/scripts/s2_krr.py:16`; `QGD_Delta_Reproducibility/config/seeds.yaml:22`
* EXPERIMENT DEFINITION: package registry E7_stage2_20_draws; Stage-2 protocol §7.1 (pre-specified) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:46`; `analysis/STAGE2/STAGE2_ENHANCEMENT_PROTOCOL.md:180`)
* EVIDENCE-REGISTRY ROW(S): "Stage 2: MF decision-aligned mean graph coverage (fails gate)" [VERIFIED]

**S07** — Stage 2 decision-aligned hybrids C11 ⊕ Q and C11 ⊕ MF (§5; origin: Stage-2 (decision-aligned selection) — PIPELINE-SELECTION RESULT) — **VERIFIED**

* MANUSCRIPT CLAIM: "(403.4 ± 57.8 and 418.8 ± 59.2)"
* TABLE / FIGURE: Table 4
* RESULT FILE: `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` → `representations.{C11+Q,C11+MF}.PD.{mean,sd}` gives "(403.4 ± 57.8 and 418.8 ± 59.2)"
* INDEPENDENT RECOUNT: recount of main/dNN_C11+Q.json, dNN_C11+MF.json gives "(403.4 ± 57.8 and 418.8 ± 59.2)"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_stage2.py`
* FUNCTION / CODE BLOCK: `analysis/STAGE2/scripts/s2_main.py:21`; `analysis/STAGE2/scripts/s2_run.py:74`; `analysis/STAGE2/scripts/s2_krr.py:44`; `analysis/STAGE2/scripts/s2_krr.py:80`; `analysis/STAGE2/scripts/s2_common.py:29`; `analysis/STAGE2/scripts/s2_common.py:95`
* INPUT DATA: analysis/STAGE2/results/main/dNN_<rep>.json (20 draws); analysis/STAGE2/results/s2_summary.json
* CONFIGURATION: `analysis/STAGE2/scripts/s2_common.py:29`; `analysis/STAGE2/scripts/s2_krr.py:15`; `analysis/STAGE2/scripts/s2_krr.py:16`; `QGD_Delta_Reproducibility/config/seeds.yaml:22`
* EXPERIMENT DEFINITION: package registry E7_stage2_20_draws; Stage-2 protocol §7.1 (pre-specified) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:46`; `analysis/STAGE2/STAGE2_ENHANCEMENT_PROTOCOL.md:180`)
* EVIDENCE-REGISTRY ROW(S): "Stage 2, C11 ⊕ Q, decision-aligned: mean ± SD (range) of 20 draws" [VERIFIED]

**S08** — Stage 2 paired QGD-Δ − MF contrast (P5), both criteria (§5; origin: Stage-2 (both criteria; reported separately)) — **VERIFIED**

* MANUSCRIPT CLAIM: "(-17.8 under validation-loss and +4.95 under decision-aligned selection)"
* TABLE / FIGURE: —
* RESULT FILE: `analysis/STAGE2/results/s2_summary.json` → `contrasts.{MSE,PD}.P5.mean` gives "(-17.8 under validation-loss and +4.95 under decision-aligned selection)"
* ORIGINAL RUN RECORD: `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` → `recorded_contrasts.{MSE,PD}.P5.mean (package copy)` gives "(-17.8 under validation-loss and +4.95 under decision-aligned selection)"
* INDEPENDENT RECOUNT: recount: mean of per-draw Q − MF differences gives "(-17.8 under validation-loss and +4.95 under decision-aligned selection)"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_stage2.py`
* FUNCTION / CODE BLOCK: `analysis/STAGE2/scripts/s2_analysis.py:81`; `analysis/STAGE2/scripts/s2_analysis.py:52`; `analysis/STAGE2/scripts/s2_analysis.py:30`; `analysis/STAGE2/scripts/s2_analysis.py:36`; `analysis/STAGE2/scripts/s2_analysis.py:23`
* INPUT DATA: analysis/STAGE2/results/main/dNN_<rep>.json
* CONFIGURATION: `analysis/STAGE2/scripts/s2_common.py:29`; `analysis/STAGE2/scripts/s2_krr.py:15`; `analysis/STAGE2/scripts/s2_krr.py:16`; `QGD_Delta_Reproducibility/config/seeds.yaml:22`
* EXPERIMENT DEFINITION: package registry E7_stage2_20_draws; Stage-2 protocol §7.1 (pre-specified) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:46`; `analysis/STAGE2/STAGE2_ENHANCEMENT_PROTOCOL.md:180`)
* EVIDENCE-REGISTRY ROW(S): "Stage 2 contrast P5 (Q − MF), validation-loss: mean; decision" [VERIFIED]
* NOTE: registry row compares the recorded contrast with itself; the per-draw recount here provides the independent check

**S09** — Stage 2 interaction-off contrasts (P6, P3), both criteria (§5; origin: Stage-2 (both criteria; reported separately)) — **VERIFIED**

* MANUSCRIPT CLAIM: "(Q - U0: -180.25 and -46.2; C11 ⊕ Q - C11 ⊕ U0: -120.35 and -53.9)"
* TABLE / FIGURE: —
* RESULT FILE: `analysis/STAGE2/results/s2_summary.json` → `contrasts.{MSE,PD}.{P6,P3}.mean` gives "(Q - U0: -180.25 and -46.2; C11 ⊕ Q - C11 ⊕ U0: -120.35 and -53.9)"
* INDEPENDENT RECOUNT: recount: mean of per-draw differences gives "(Q - U0: -180.25 and -46.2; C11 ⊕ Q - C11 ⊕ U0: -120.35 and -53.9)"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_stage2.py`
* FUNCTION / CODE BLOCK: `analysis/STAGE2/scripts/s2_analysis.py:81`; `analysis/STAGE2/scripts/s2_analysis.py:52`; `analysis/STAGE2/scripts/s2_analysis.py:30`; `analysis/STAGE2/scripts/s2_analysis.py:36`; `analysis/STAGE2/scripts/s2_analysis.py:23`
* INPUT DATA: analysis/STAGE2/results/main/dNN_<rep>.json
* CONFIGURATION: `analysis/STAGE2/scripts/s2_common.py:29`; `analysis/STAGE2/scripts/s2_krr.py:15`; `analysis/STAGE2/scripts/s2_krr.py:16`; `QGD_Delta_Reproducibility/config/seeds.yaml:22`
* EXPERIMENT DEFINITION: package registry E7_stage2_20_draws; Stage-2 protocol §7.1 (pre-specified) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:46`; `analysis/STAGE2/STAGE2_ENHANCEMENT_PROTOCOL.md:180`)
* EVIDENCE-REGISTRY ROW(S): "Stage 2 contrast P6 (Q − U0), validation-loss: mean; decision" [VERIFIED]; "Stage 2 contrast P6 (Q − U0), decision-aligned: mean; decision" [VERIFIED]

**S10** — Stage 2 QGD-Δ − C11 contrast (P4), both criteria (§5; origin: Stage-2 (both criteria; reported separately)) — **VERIFIED**

* MANUSCRIPT CLAIM: "QGD-Δ certified fewer pairs than C11 (-67.10); under decision-aligned selection it certified more (+54.75)"
* TABLE / FIGURE: —
* RESULT FILE: `analysis/STAGE2/results/s2_summary.json` → `contrasts.{MSE,PD}.P4.mean` gives "QGD-Δ certified fewer pairs than C11 (-67.10); under decision-aligned selection it certified more (+54.75)"
* INDEPENDENT RECOUNT: recount: mean of per-draw differences gives "QGD-Δ certified fewer pairs than C11 (-67.10); under decision-aligned selection it certified more (+54.75)"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_stage2.py`
* FUNCTION / CODE BLOCK: `analysis/STAGE2/scripts/s2_analysis.py:81`; `analysis/STAGE2/scripts/s2_analysis.py:52`; `analysis/STAGE2/scripts/s2_analysis.py:30`; `analysis/STAGE2/scripts/s2_analysis.py:36`; `analysis/STAGE2/scripts/s2_analysis.py:23`
* INPUT DATA: analysis/STAGE2/results/main/dNN_<rep>.json
* CONFIGURATION: `analysis/STAGE2/scripts/s2_common.py:29`; `analysis/STAGE2/scripts/s2_krr.py:15`; `analysis/STAGE2/scripts/s2_krr.py:16`; `QGD_Delta_Reproducibility/config/seeds.yaml:22`
* EXPERIMENT DEFINITION: package registry E7_stage2_20_draws; Stage-2 protocol §7.1 (pre-specified) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:46`; `analysis/STAGE2/STAGE2_ENHANCEMENT_PROTOCOL.md:180`)
* EVIDENCE-REGISTRY ROW(S): "Stage 2 contrast P4 (Q − C11), validation-loss: mean; decision" [VERIFIED]; "Stage 2 contrast P4 (Q − C11), decision-aligned: mean; decision" [VERIFIED]

**S11** — Pre-specified Stage-2 decision status (§5; origin: Stage-2 (pre-specified decision rule)) — **VERIFIED**

* MANUSCRIPT CLAIM: "returned status E"
* TABLE / FIGURE: Table 4 (notes)
* RESULT FILE: `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` → `recorded_status.status` gives "returned status E"
* ORIGINAL RUN RECORD: `analysis/STAGE2/results/s2_summary.json` → `status.status` gives "returned status E"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_stage2.py`
* FUNCTION / CODE BLOCK: `analysis/STAGE2/scripts/s2_analysis.py:296`
* INPUT DATA: analysis/STAGE2/results/s2_summary.json
* CONFIGURATION: `analysis/STAGE2/scripts/s2_common.py:29`; `analysis/STAGE2/scripts/s2_krr.py:15`; `analysis/STAGE2/scripts/s2_krr.py:16`; `QGD_Delta_Reproducibility/config/seeds.yaml:22`
* EXPERIMENT DEFINITION: package registry E7_stage2_20_draws; Stage-2 protocol §7.1 (pre-specified) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:46`; `analysis/STAGE2/STAGE2_ENHANCEMENT_PROTOCOL.md:180`)
* EVIDENCE-REGISTRY ROW(S): "Stage-2 pre-specified status" [VERIFIED]

**S12** — QGD-Δ bandwidth on the lower grid edge (decision-aligned / validation-loss) (§5; origin: Stage-2 (both criteria; reported separately)) — **VERIFIED**

* MANUSCRIPT CLAIM: "95% of draws (0% under validation-loss selection)"
* TABLE / FIGURE: Table 4 (notes)
* RESULT FILE: `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` → `grid_edge_rate_Q.{PD,MSE}` gives "95% of draws (0% under validation-loss selection)"
* INDEPENDENT RECOUNT: recount of m_edge flags in main/dNN_Q.json gives "95% of draws (0% under validation-loss selection)"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_stage2.py`
* FUNCTION / CODE BLOCK: `analysis/STAGE2/scripts/s2_krr.py:80`
* INPUT DATA: analysis/STAGE2/results/main/dNN_<rep>.json (20 draws); analysis/STAGE2/results/s2_summary.json
* CONFIGURATION: `analysis/STAGE2/scripts/s2_common.py:29`; `analysis/STAGE2/scripts/s2_krr.py:15`; `analysis/STAGE2/scripts/s2_krr.py:16`; `QGD_Delta_Reproducibility/config/seeds.yaml:22`
* EXPERIMENT DEFINITION: package registry E7_stage2_20_draws; Stage-2 protocol §7.1 (pre-specified) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:46`; `analysis/STAGE2/STAGE2_ENHANCEMENT_PROTOCOL.md:180`)
* EVIDENCE-REGISTRY ROW(S): "Stage 2: QGD-Δ bandwidth on the lower grid edge (validation-loss / decision-aligned)" [RECOMPUTED]

**S13** — Instability diagnostics D1–D3 for QGD-Δ (§5; origin: Stage-2 (pre-specified diagnostics)) — **VERIFIED**

* MANUSCRIPT CLAIM: "(ratio 0.91 [0.73, 1.03]); the test certificate count varied by 359 on average across the six ridge values at the selected bandwidth (diagnostic only, never used for selection); and the within-draw standard deviation from resampling the 143 calibration graphs (53.4) was at least as large as the across-draw standard deviation (40.3)"
* TABLE / FIGURE: Table 4b
* RESULT FILE: `QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json` → `instability_Q.{D1_sd_fix_over_sd_mse,D2_lambda_profile_range,D3_calibration}` gives "(ratio 0.91 [0.73, 1.03]); the test certificate count varied by 359 on average across the six ridge values at the selected bandwidth (diagnostic only, never used for selection); and the within-draw standard deviation from resampling the 143 calibration graphs (53.4) was at least as large as the across-draw standard deviation (40.3)"
* ORIGINAL RUN RECORD: `analysis/STAGE2/results/s2_summary.json` → `instability.Q` gives "(ratio 0.91 [0.73, 1.03]); the test certificate count varied by 359 on average across the six ridge values at the selected bandwidth (diagnostic only, never used for selection); and the within-draw standard deviation from resampling the 143 calibration graphs (53.4) was at least as large as the across-draw standard deviation (40.3)"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/extract_stage2_supplementary.py`
* FUNCTION / CODE BLOCK: `analysis/STAGE2/scripts/s2_analysis.py:153`; `analysis/STAGE2/scripts/s2_analysis.py:172`; `analysis/STAGE2/scripts/s2_fixhp.py`
* INPUT DATA: analysis/STAGE2/results/s2_summary.json (instability.Q); analysis/STAGE2/results/s2_fixhp.json
* CONFIGURATION: `analysis/STAGE2/scripts/s2_common.py:29`; `analysis/STAGE2/scripts/s2_krr.py:15`; `analysis/STAGE2/scripts/s2_krr.py:16`; `QGD_Delta_Reproducibility/config/seeds.yaml:22`; `analysis/STAGE2/scripts/s2_fixhp.py`; `analysis/STAGE2/scripts/s2_analysis.py:43`
* EXPERIMENT DEFINITION: package registry E7_stage2_20_draws; Stage-2 protocol §7.1 (pre-specified); Stage-2 protocol §8 instability diagnostics (pre-specified; package registry E15_stage2_instability_diagnostics, added in the traceability repair) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:46`; `QGD_Delta_Reproducibility/config/experiment_registry.yaml:106`; `analysis/STAGE2/STAGE2_ENHANCEMENT_PROTOCOL.md:180`; `analysis/STAGE2/STAGE2_ENHANCEMENT_PROTOCOL.md:246`)
* EVIDENCE-REGISTRY ROW(S): "QGD-Δ instability: λ-profile range / calibration-bootstrap SD vs across-draw SD" [VERIFIED]

**S14** — Seven post-hoc training redraws (frozen grid, MSE-CV), QGD-Δ and MF (§5; origin: robustness analysis (post-hoc training redraws)) — **VERIFIED**

* MANUSCRIPT CLAIM: "QGD-Δ certified 352, 335, 272, 233, 136, 257 and 252 (mean 262.4 ± 71.1; above B0 in 2 of 7) with 0, 0, 5, 2, 1, 0 and 1 incorrect certificates; MF certified 358, 319, 316, 328, 376, 366 and 200 (above B0 in 6 of 7)"
* TABLE / FIGURE: Table 6 (panel B)
* RESULT FILE: `QGD_Delta_Reproducibility/results/controls/controls.json` → `robustness.training_subsample_redraws_frozen_grid[*].{Q1_cert,Q1_wrong,MF_cert}; subsample_summary` gives "QGD-Δ certified 352, 335, 272, 233, 136, 257 and 252 (mean 262.4 ± 71.1; above B0 in 2 of 7) with 0, 0, 5, 2, 1, 0 and 1 incorrect certificates; MF certified 358, 319, 316, 328, 376, 366 and 200 (above B0 in 6 of 7)"
* ORIGINAL RUN RECORD: `analysis/STAGE1_AUDIT/results/a5c_subsample_summary.json` → `table[*]` gives "QGD-Δ certified 352, 335, 272, 233, 136, 257 and 252 (mean 262.4 ± 71.1; above B0 in 2 of 7) with 0, 0, 5, 2, 1, 0 and 1 incorrect certificates; MF certified 358, 319, 316, 328, 376, 366 and 200 (above B0 in 6 of 7)"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_controls.py`
* FUNCTION / CODE BLOCK: `analysis/STAGE1_AUDIT/scripts/a5b_subsample_seeds.py`; `analysis/STAGE1_AUDIT/scripts/a5c_subsample_summary.py`
* INPUT DATA: analysis/STAGE1_AUDIT/results/a5b_subsample_seeds.json
* CONFIGURATION: `analysis/STAGE1_AUDIT/scripts/a5b_subsample_seeds.py`; `QGD_Delta_Reproducibility/config/seeds.yaml:16`
* EXPERIMENT DEFINITION: package registry E5_stage1_subsamples (post-hoc) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:34`)
* EVIDENCE-REGISTRY ROW(S): "Seven Stage-1 training redraws (frozen grid): QGD-Δ certificates" [VERIFIED]

**S15** — Frozen QGD-Δ count relative to the Stage-2 validation-loss range (§5; origin: Stage-2 vs frozen primary evaluation) — **VERIFIED**

* MANUSCRIPT CLAIM: "the frozen count of 352 lies above the whole Stage-2 range"
* TABLE / FIGURE: Figure 4
* RESULT FILE: `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` → `representations.Q.MSE.max vs models.Q1.n_cert` gives "the frozen count of 352 lies above the whole Stage-2 range"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_stage2.py`
* FUNCTION / CODE BLOCK: `analysis/STAGE2/scripts/s2_main.py:21`; `analysis/STAGE2/scripts/s2_run.py:74`; `analysis/STAGE2/scripts/s2_krr.py:44`; `analysis/STAGE2/scripts/s2_krr.py:80`; `analysis/STAGE2/scripts/s2_common.py:29`; `analysis/STAGE2/scripts/s2_common.py:95`
* INPUT DATA: analysis/STAGE2/results/main/dNN_<rep>.json (20 draws); analysis/STAGE2/results/s2_summary.json
* CONFIGURATION: `analysis/STAGE2/scripts/s2_common.py:29`; `analysis/STAGE2/scripts/s2_krr.py:15`; `analysis/STAGE2/scripts/s2_krr.py:16`; `QGD_Delta_Reproducibility/config/seeds.yaml:22`
* EXPERIMENT DEFINITION: package registry E7_stage2_20_draws; Stage-2 protocol §7.1 (pre-specified) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:46`; `analysis/STAGE2/STAGE2_ENHANCEMENT_PROTOCOL.md:180`)

**FS-A1** — Setup A (trained and deployed on 1,000-shot features; 10 seeded realisations) (§6; origin: finite-shot (setup A; post hoc)) — **VERIFIED**

* MANUSCRIPT CLAIM: "QGD-Δ certified 242.9 ± 26.0 pairs (range 196–281; 6 incorrect of 2,429 pooled certificates, 0.2%), below B0 in all 10 realisations"
* TABLE / FIGURE: Table 5; Figure 5a
* RESULT FILE: `QGD_Delta_Reproducibility/results/finite_shot/finite_shot_setupA.json` → `mean, sd, min, max, wrong_total, per_run_cert (sum), wrong_rate, n_below_B0, n_realisations` gives "QGD-Δ certified 242.9 ± 26.0 pairs (range 196–281; 6 incorrect of 2,429 pooled certificates, 0.2%), below B0 in all 10 realisations"
* ORIGINAL RUN RECORD: `analysis/STAGE1_AUDIT/results/a4_finite_shot_repeats.json` → `summary.{mean,sd,min,max,wrong_total}` gives "QGD-Δ certified 242.9 ± 26.0 pairs (range 196–281; 6 incorrect of 2,429 pooled certificates, 0.2%), below B0 in all 10 realisations"
* INDEPENDENT RECOUNT: recount of a4_finite_shot_repeats.json → repeats[*] gives "QGD-Δ certified 242.9 ± 26.0 pairs (range 196–281; 6 incorrect of 2,429 pooled certificates, 0.2%), below B0 in all 10 realisations"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_finite_shot.py`
* FUNCTION / CODE BLOCK: `QGD_Delta_Reproducibility/src/finite_shot.py:28`; `analysis/STAGE1_AUDIT/scripts/a4_finite_shot_repeats.py:36`; `analysis/STAGE1_AUDIT/scripts/a4_finite_shot_repeats.py:30`; `analysis/QML/scripts/qgd.py:164`; `analysis/STAGE1_AUDIT/scripts/krr_runner.py:8`; `analysis/STAGE1_AUDIT/scripts/audit_common.py:40`
* INPUT DATA: analysis/STAGE1_AUDIT/results/a4_finite_shot_repeats.json; analysis/QML/data/features_ideal.npz; analysis/QML/data/features_noise.npz (index)
* CONFIGURATION: `analysis/STAGE1_AUDIT/scripts/a4_finite_shot_repeats.py`; `QGD_Delta_Reproducibility/config/seeds.yaml:19`
* EXPERIMENT DEFINITION: package registry E8_finite_shot_setup_A (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:56`)
* EVIDENCE-REGISTRY ROW(S): "Setup A (trained and deployed on 1,000-shot features): mean ± SD, range, incorrect, below B0" [VERIFIED]

**FS-H** — Historical single unseeded setup-A value (not regenerable; salted Python hash seed) (§6; origin: historical record (finite-shot)) — **VERIFIED**

* MANUSCRIPT CLAIM: "historical single value of 246"
* TABLE / FIGURE: Table 5 (notes)
* RESULT FILE: `QGD_Delta_Reproducibility/results/finite_shot/finite_shot_setupA.json` → `historical_unseeded_single_draw` gives "historical single value of 246"
* ORIGINAL RUN RECORD: `analysis/QML/results/qml_results.json` → `models.Q1_shots1000.GFN2-xTB.GM.n_cert` gives "historical single value of 246"
* INDEPENDENT RECOUNT: a4_finite_shot_repeats.json → reproduce_stored.n_cert (stored features re-propagated) gives "historical single value of 246"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_finite_shot.py`
* FUNCTION / CODE BLOCK: `analysis/QML/scripts/compute_features.py:27`; `analysis/QML/scripts/qml_main.py:136`; `analysis/STAGE1_AUDIT/scripts/a4_finite_shot_repeats.py:49`
* INPUT DATA: analysis/QML/data/features_noise.npz (stored historical draw); analysis/QML/data/preds_Q1_shots1000.npz
* CONFIGURATION: `QGD_Delta_Reproducibility/config/seeds.yaml:18`
* EXPERIMENT DEFINITION: package registry E10_finite_shot_historical (historical, non-regenerable) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:73`)
* EVIDENCE-REGISTRY ROW(S): "Historical single unseeded setup-A value (not regenerable; salted hash seed)" [HISTORICAL]
* NOTE: HISTORICAL: the stored feature draw reproduces 246, but the draw itself cannot be regenerated (seed default_rng([20260929, i, hash(mode) % 100000]); Python str hash is salted). Not recreated in this audit.

**FS-B1** — Setup B, 1,000 shots (frozen exact-feature model deployed on shot features; 20 realisations) (§6; origin: finite-shot (setup B)) — **VERIFIED**

* MANUSCRIPT CLAIM: "QGD-Δ certified 19.15 ± 7.8 pairs over 20 realisations (range 3–34) with 58 incorrect of 383 pooled certificates (15.1%)"
* TABLE / FIGURE: Table 5; Figure 5b
* RESULT FILE: `QGD_Delta_Reproducibility/results/finite_shot/finite_shot_setupB.json` → `by_shots.1000.{mean,sd,n_realisations,min,max,wrong_total,per_run_cert,wrong_rate}` gives "QGD-Δ certified 19.15 ± 7.8 pairs over 20 realisations (range 3–34) with 58 incorrect of 383 pooled certificates (15.1%)"
* ORIGINAL RUN RECORD: `analysis/STAGE2/results/s2_summary.json` → `FS1.1000.cert.{mean,sd,min,max}, wrong_total` gives "QGD-Δ certified 19.15 ± 7.8 pairs over 20 realisations (range 3–34) with 58 incorrect of 383 pooled certificates (15.1%)"
* INDEPENDENT RECOUNT: recount of s2_fs1_recorded_model_shots.json → runs (shots = 1000) gives "QGD-Δ certified 19.15 ± 7.8 pairs over 20 realisations (range 3–34) with 58 incorrect of 383 pooled certificates (15.1%)"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_finite_shot.py`
* FUNCTION / CODE BLOCK: `QGD_Delta_Reproducibility/src/finite_shot.py:40`; `analysis/STAGE2/scripts/s2_shots_fs1.py:25`; `analysis/STAGE2/scripts/s2_run.py:36`; `analysis/STAGE2/scripts/s2_common.py:40`; `analysis/QML/scripts/qgd.py:164`
* INPUT DATA: analysis/STAGE2/results/s2_fs1_recorded_model_shots.json; analysis/STAGE2/cache/exactP_edge.npy
* CONFIGURATION: `analysis/STAGE2/scripts/s2_common.py:40`; `QGD_Delta_Reproducibility/config/seeds.yaml:20`
* EXPERIMENT DEFINITION: package registry E9_finite_shot_setup_B; Stage-2 protocol §10 (FS1) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:64`; `analysis/STAGE2/STAGE2_ENHANCEMENT_PROTOCOL.md:274`)
* EVIDENCE-REGISTRY ROW(S): "Setup B, 1,000 shots: mean ± SD; incorrect / certificates" [VERIFIED]

**FS-B2** — Setup B, 10,000 shots (10 realisations) (§6; origin: finite-shot (setup B)) — **VERIFIED**

* MANUSCRIPT CLAIM: "39.9 ± 15.4 over 10 realisations at 10,000 shots (24 incorrect, 6.0%)"
* TABLE / FIGURE: Table 5; Figure 5b
* RESULT FILE: `QGD_Delta_Reproducibility/results/finite_shot/finite_shot_setupB.json` → `by_shots.10000.{mean,sd,n_realisations,wrong_total,wrong_rate}` gives "39.9 ± 15.4 over 10 realisations at 10,000 shots (24 incorrect, 6.0%)"
* INDEPENDENT RECOUNT: recount of s2_fs1_recorded_model_shots.json → runs (shots = 10000) gives "39.9 ± 15.4 over 10 realisations at 10,000 shots (24 incorrect, 6.0%)"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_finite_shot.py`
* FUNCTION / CODE BLOCK: `QGD_Delta_Reproducibility/src/finite_shot.py:40`; `analysis/STAGE2/scripts/s2_shots_fs1.py:25`
* INPUT DATA: analysis/STAGE2/results/s2_fs1_recorded_model_shots.json
* CONFIGURATION: `analysis/STAGE2/scripts/s2_common.py:40`; `QGD_Delta_Reproducibility/config/seeds.yaml:20`
* EXPERIMENT DEFINITION: package registry E9_finite_shot_setup_B; Stage-2 protocol §10 (FS1) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:64`; `analysis/STAGE2/STAGE2_ENHANCEMENT_PROTOCOL.md:274`)
* EVIDENCE-REGISTRY ROW(S): "Setup B, 10,000 shots: mean ± SD; incorrect rate" [VERIFIED]

**FS-B3** — Engineering check outside the protocol (setup-B code path, 100,000 shots, one realisation) (§6; origin: finite-shot (setup-B engineering check; not a protocol experiment)) — **VERIFIED**

* MANUSCRIPT CLAIM: "gave 131 certificates (1 incorrect)"
* TABLE / FIGURE: —
* RESULT FILE: `QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json` → `FS1_engineering_check.shots_100000_rep0.{n_cert,n_wrong}` gives "gave 131 certificates (1 incorrect)"
* ORIGINAL RUN RECORD: `analysis/STAGE2/results/s2_fs1_engineering_check.json` → `shots_100000_rep0.{n_cert,n_wrong}` gives "gave 131 certificates (1 incorrect)"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/extract_stage2_supplementary.py`
* FUNCTION / CODE BLOCK: `analysis/STAGE2/scripts/s2_shots_check.py`
* INPUT DATA: analysis/STAGE2/results/s2_fs1_engineering_check.json
* CONFIGURATION: `analysis/STAGE2/scripts/s2_common.py:40`; `QGD_Delta_Reproducibility/config/seeds.yaml:20`
* EXPERIMENT DEFINITION: package registry E9_finite_shot_setup_B; Stage-2 protocol §10 (FS1) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:64`; `analysis/STAGE2/STAGE2_ENHANCEMENT_PROTOCOL.md:274`)
* EVIDENCE-REGISTRY ROW(S): "Engineering check (setup-B code path, 100,000 shots, one realisation): certified / incorrect" [VERIFIED]

**FS-C1** — Setup C, QGD-Δ, validation-loss selection (20 draws, one 1,000-shot realisation each) (§6; origin: finite-shot (setup C; pre-specified Stage-2 FS2)) — **VERIFIED**

* MANUSCRIPT CLAIM: "QGD-Δ certified 11.6 ± 5.0 pairs (range 3–21; 70 incorrect, 30.2% of pooled certificates) under validation-loss selection"
* TABLE / FIGURE: Table 5c; Figure 5c
* RESULT FILE: `QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json` → `FS2.MSE_Q.{shot_cert,wrong_total,wrong_rate}` gives "QGD-Δ certified 11.6 ± 5.0 pairs (range 3–21; 70 incorrect, 30.2% of pooled certificates) under validation-loss selection"
* ORIGINAL RUN RECORD: `analysis/STAGE2/results/s2_summary.json` → `FS2.MSE_Q.shot_cert` gives "QGD-Δ certified 11.6 ± 5.0 pairs (range 3–21; 70 incorrect, 30.2% of pooled certificates) under validation-loss selection"
* INDEPENDENT RECOUNT: recount of main/dNN_Q.json shots[0] gives "QGD-Δ certified 11.6 ± 5.0 pairs (range 3–21; 70 incorrect, 30.2% of pooled certificates) under validation-loss selection"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/extract_stage2_supplementary.py`
* FUNCTION / CODE BLOCK: `QGD_Delta_Reproducibility/scripts/extract_stage2_supplementary.py:51`; `analysis/STAGE2/scripts/s2_main.py:19`; `analysis/STAGE2/scripts/s2_run.py:36`; `analysis/STAGE2/scripts/s2_run.py:74`; `analysis/STAGE2/scripts/s2_common.py:40`
* INPUT DATA: analysis/STAGE2/results/main/dNN_Q.json (arms.<arm>.shots[0])
* CONFIGURATION: `analysis/STAGE2/scripts/s2_main.py:22`; `analysis/STAGE2/scripts/s2_common.py:40`
* EXPERIMENT DEFINITION: Stage-2 protocol §10, FS2 (pre-specified); package registry E14_finite_shot_setup_C and `config/seeds.yaml` → finite_shot.setup_C_stage2_draw_models_deployed_on_shots (added in the traceability repair) (`analysis/STAGE2/STAGE2_ENHANCEMENT_PROTOCOL.md:287`; `QGD_Delta_Reproducibility/config/experiment_registry.yaml:95`; `QGD_Delta_Reproducibility/config/seeds.yaml:21`)
* EVIDENCE-REGISTRY ROW(S): "Setup C (Stage-2 FS2), QGD-Δ, validation-loss: mean ± SD; pooled incorrect rate" [VERIFIED]

**FS-C2** — Setup C, QGD-Δ, decision-aligned selection (§6; origin: finite-shot (setup C; pre-specified Stage-2 FS2)) — **VERIFIED**

* MANUSCRIPT CLAIM: "19.6 ± 9.7 (range 5–34; 48 incorrect, 12.2%) under decision-aligned selection"
* TABLE / FIGURE: Table 5c; Figure 5c
* RESULT FILE: `QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json` → `FS2.PD_Q.{shot_cert,wrong_total,wrong_rate}` gives "19.6 ± 9.7 (range 5–34; 48 incorrect, 12.2%) under decision-aligned selection"
* INDEPENDENT RECOUNT: recount of main/dNN_Q.json shots[0] gives "19.6 ± 9.7 (range 5–34; 48 incorrect, 12.2%) under decision-aligned selection"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/extract_stage2_supplementary.py`
* FUNCTION / CODE BLOCK: `QGD_Delta_Reproducibility/scripts/extract_stage2_supplementary.py:51`; `analysis/STAGE2/scripts/s2_main.py:19`
* INPUT DATA: analysis/STAGE2/results/main/dNN_Q.json
* CONFIGURATION: `analysis/STAGE2/scripts/s2_main.py:22`; `analysis/STAGE2/scripts/s2_common.py:40`
* EXPERIMENT DEFINITION: Stage-2 protocol §10, FS2 (pre-specified); package registry E14_finite_shot_setup_C and `config/seeds.yaml` → finite_shot.setup_C_stage2_draw_models_deployed_on_shots (added in the traceability repair) (`analysis/STAGE2/STAGE2_ENHANCEMENT_PROTOCOL.md:287`; `QGD_Delta_Reproducibility/config/experiment_registry.yaml:95`; `QGD_Delta_Reproducibility/config/seeds.yaml:21`)
* EVIDENCE-REGISTRY ROW(S): "Setup C (Stage-2 FS2), QGD-Δ, decision-aligned: mean ± SD; pooled incorrect rate" [VERIFIED]

**FS-C3** — Setup C, C11 ⊕ Q, both criteria (§6; origin: finite-shot (setup C; pre-specified Stage-2 FS2)) — **VERIFIED**

* MANUSCRIPT CLAIM: "C11 ⊕ Q certified 11.7 ± 6.1 (20.2% incorrect) and 16.8 ± 7.4 (14.6%)"
* TABLE / FIGURE: Table 5c
* RESULT FILE: `QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json` → `FS2.{MSE,PD}_C11+Q.{shot_cert,wrong_rate}` gives "C11 ⊕ Q certified 11.7 ± 6.1 (20.2% incorrect) and 16.8 ± 7.4 (14.6%)"
* INDEPENDENT RECOUNT: recount of main/dNN_C11+Q.json shots[0] gives "C11 ⊕ Q certified 11.7 ± 6.1 (20.2% incorrect) and 16.8 ± 7.4 (14.6%)"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/extract_stage2_supplementary.py`
* FUNCTION / CODE BLOCK: `QGD_Delta_Reproducibility/scripts/extract_stage2_supplementary.py:51`
* INPUT DATA: analysis/STAGE2/results/main/dNN_C11+Q.json
* CONFIGURATION: `analysis/STAGE2/scripts/s2_main.py:22`; `analysis/STAGE2/scripts/s2_common.py:40`
* EXPERIMENT DEFINITION: Stage-2 protocol §10, FS2 (pre-specified); package registry E14_finite_shot_setup_C and `config/seeds.yaml` → finite_shot.setup_C_stage2_draw_models_deployed_on_shots (added in the traceability repair) (`analysis/STAGE2/STAGE2_ENHANCEMENT_PROTOCOL.md:287`; `QGD_Delta_Reproducibility/config/experiment_registry.yaml:95`; `QGD_Delta_Reproducibility/config/seeds.yaml:21`)
* EVIDENCE-REGISTRY ROW(S): "Setup C, C11 ⊕ Q, validation-loss: mean ± SD; pooled incorrect rate" [VERIFIED]

**FS-C4** — Setup C: all draws below B0 in every arm (§6; origin: finite-shot (setup C; pre-specified Stage-2 FS2)) — **VERIFIED**

* MANUSCRIPT CLAIM: "All 20 draws fell below B0 in every arm"
* TABLE / FIGURE: Table 5c
* RESULT FILE: `QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json` → `FS2.{MSE,PD}_{Q,C11+Q}.n_below_B0` gives "All 20 draws fell below B0 in every arm"
* INDEPENDENT RECOUNT: recount of shots[0] in the 80 per-draw files gives "All 20 draws fell below B0 in every arm"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/extract_stage2_supplementary.py`
* FUNCTION / CODE BLOCK: `QGD_Delta_Reproducibility/scripts/extract_stage2_supplementary.py:51`
* INPUT DATA: analysis/STAGE2/results/main/dNN_{Q,C11+Q}.json
* CONFIGURATION: `analysis/STAGE2/scripts/s2_main.py:22`; `analysis/STAGE2/scripts/s2_common.py:40`
* EXPERIMENT DEFINITION: Stage-2 protocol §10, FS2 (pre-specified); package registry E14_finite_shot_setup_C and `config/seeds.yaml` → finite_shot.setup_C_stage2_draw_models_deployed_on_shots (added in the traceability repair) (`analysis/STAGE2/STAGE2_ENHANCEMENT_PROTOCOL.md:287`; `QGD_Delta_Reproducibility/config/experiment_registry.yaml:95`; `QGD_Delta_Reproducibility/config/seeds.yaml:21`)

**FS-ALL** — Abstract: all three finite-shot setups below B0 at 1,000 shots (Abstract; origin: finite-shot (setups A, B, C; reported separately, not pooled)) — **VERIFIED**

* MANUSCRIPT CLAIM: "certification fell below B0 in all three finite-shot setups"
* TABLE / FIGURE: Tables 5, 5c; Figure 5
* RESULT FILE: `QGD_Delta_Reproducibility/results/finite_shot/finite_shot_setupA.json` → `FA.n_below_B0; FB.by_shots.1000.max; SUP.FS2.{MSE,PD}_Q.n_below_B0` gives "certification fell below B0 in all three finite-shot setups"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_finite_shot.py; QGD_Delta_Reproducibility/scripts/extract_stage2_supplementary.py`
* FUNCTION / CODE BLOCK: `QGD_Delta_Reproducibility/src/finite_shot.py:28`; `QGD_Delta_Reproducibility/src/finite_shot.py:40`; `QGD_Delta_Reproducibility/scripts/extract_stage2_supplementary.py:51`
* INPUT DATA: a4_finite_shot_repeats.json; s2_fs1_recorded_model_shots.json; main/dNN_Q.json
* CONFIGURATION: `analysis/STAGE1_AUDIT/scripts/a4_finite_shot_repeats.py`; `QGD_Delta_Reproducibility/config/seeds.yaml:19`; `analysis/STAGE2/scripts/s2_common.py:40`; `QGD_Delta_Reproducibility/config/seeds.yaml:20`; `analysis/STAGE2/scripts/s2_main.py:22`; `analysis/STAGE2/scripts/s2_common.py:40`
* EXPERIMENT DEFINITION: package registry E8_finite_shot_setup_A; package registry E9_finite_shot_setup_B; Stage-2 protocol §10 (FS1); Stage-2 protocol §10, FS2 (pre-specified; package registry E14_finite_shot_setup_C, added in the repair, `experiment_registry.yaml:95`) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:56`; `QGD_Delta_Reproducibility/config/experiment_registry.yaml:64`; `analysis/STAGE2/STAGE2_ENHANCEMENT_PROTOCOL.md:274`; `analysis/STAGE2/STAGE2_ENHANCEMENT_PROTOCOL.md:287`)
* NOTE: three separate per-setup facts; no pooled number is formed

**R01** — PBE/SZ: QGD-Δ − B0 and exact Holm p (§7.1; origin: robustness analysis (secondary low-cost level)) — **VERIFIED**

* MANUSCRIPT CLAIM: "+25 [9, 42] at PBE/SZ (exact Holm p = 0.0093)"
* TABLE / FIGURE: Table 6 (panel A)
* RESULT FILE: `QGD_Delta_Reproducibility/results/statistics/main_tests.json` → `tests.PBE/SZ.B0.{diff,ci95,p_holm_exact}` gives "+25 [9, 42] at PBE/SZ (exact Holm p = 0.0093)"
* ORIGINAL RUN RECORD: `analysis/QML/results/qml_results.json` → `tests.PBE/SZ.B0.{diff,ci95} (p: exact only in package)` gives "+25 [9, 42] at PBE/SZ (exact Holm p = 0.0093)"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_main_result.py`
* FUNCTION / CODE BLOCK: `QGD_Delta_Reproducibility/src/certification.py:27`; `analysis/S1/scripts/s1_qm9.py:184`; `analysis/S1/scripts/s1_qm9.py:172`; `analysis/QML/scripts/qml_eval.py:34`; `QGD_Delta_Reproducibility/src/data_loading.py:33`; `QGD_Delta_Reproducibility/src/statistics.py:24`; `analysis/QML/scripts/qml_eval.py:61`; `QGD_Delta_Reproducibility/src/statistics.py:53`; `QGD_Delta_Reproducibility/src/statistics.py:37`; `QGD_Delta_Reproducibility/src/statistics.py:53`; `QGD_Delta_Reproducibility/src/statistics.py:20`
* INPUT DATA: analysis/E0/data/qm9_molecules.csv; analysis/QML/data/preds_<model>.npz (stored per-molecule Δ-predictions); analysis/QML/data/features_ideal.npz (index U)
* CONFIGURATION: `analysis/S1/scripts/s1_qm9.py:18`; `analysis/S1/scripts/s1_qm9.py:19`; `analysis/S1/scripts/s1_qm9.py:20`; `analysis/S1/scripts/s1_qm9.py:21`; `analysis/QML/scripts/qml_common.py:12`; `analysis/QML/scripts/qml_common.py:13`; `analysis/QML/scripts/qml_common.py:14`; `analysis/QML/scripts/krr.py:5`; `analysis/QML/scripts/krr.py:6`; `analysis/QML/scripts/qgd.py:12`; `analysis/QML/scripts/qgd.py:14`; `QGD_Delta_Reproducibility/config/main_config.yaml:22`
* EXPERIMENT DEFINITION: package registry E2_secondary_levels (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:15`; `analysis/QML/QML_PROTOCOL.md:65`)
* EVIDENCE-REGISTRY ROW(S): "PBE/SZ: QGD-Δ − B0 [CI]" [VERIFIED]

**R02** — PBE/DZP: QGD-Δ − B0 and exact Holm p (§7.1; origin: robustness analysis (secondary low-cost level)) — **VERIFIED**

* MANUSCRIPT CLAIM: "+52 [30, 74] at PBE/DZP (p = 1.4 × 10⁻⁵)"
* TABLE / FIGURE: Table 6 (panel A)
* RESULT FILE: `QGD_Delta_Reproducibility/results/statistics/main_tests.json` → `tests.PBE/DZP.B0.{diff,ci95,p_holm_exact}` gives "+52 [30, 74] at PBE/DZP (p = 1.4 × 10⁻⁵)"
* ORIGINAL RUN RECORD: `analysis/QML/results/qml_results.json` → `tests.PBE/DZP.B0` gives "+52 [30, 74] at PBE/DZP (p = 1.4 × 10⁻⁵)"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_main_result.py`
* FUNCTION / CODE BLOCK: `QGD_Delta_Reproducibility/src/certification.py:27`; `analysis/S1/scripts/s1_qm9.py:184`; `analysis/S1/scripts/s1_qm9.py:172`; `analysis/QML/scripts/qml_eval.py:34`; `QGD_Delta_Reproducibility/src/data_loading.py:33`; `QGD_Delta_Reproducibility/src/statistics.py:24`; `analysis/QML/scripts/qml_eval.py:61`; `QGD_Delta_Reproducibility/src/statistics.py:53`; `QGD_Delta_Reproducibility/src/statistics.py:37`; `QGD_Delta_Reproducibility/src/statistics.py:53`; `QGD_Delta_Reproducibility/src/statistics.py:20`
* INPUT DATA: analysis/E0/data/qm9_molecules.csv; analysis/QML/data/preds_<model>.npz (stored per-molecule Δ-predictions); analysis/QML/data/features_ideal.npz (index U)
* CONFIGURATION: `analysis/S1/scripts/s1_qm9.py:18`; `analysis/S1/scripts/s1_qm9.py:19`; `analysis/S1/scripts/s1_qm9.py:20`; `analysis/S1/scripts/s1_qm9.py:21`; `analysis/QML/scripts/qml_common.py:12`; `analysis/QML/scripts/qml_common.py:13`; `analysis/QML/scripts/qml_common.py:14`; `analysis/QML/scripts/krr.py:5`; `analysis/QML/scripts/krr.py:6`; `analysis/QML/scripts/qgd.py:12`; `analysis/QML/scripts/qgd.py:14`; `QGD_Delta_Reproducibility/config/main_config.yaml:22`
* EXPERIMENT DEFINITION: package registry E2_secondary_levels (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:15`; `analysis/QML/QML_PROTOCOL.md:65`)
* EVIDENCE-REGISTRY ROW(S): "PBE/DZP: QGD-Δ − B0 [CI]" [VERIFIED]

**R03** — B3LYP/TZP: reversal of QGD-Δ − B0 (§7.1; origin: robustness analysis (secondary low-cost level)) — **VERIFIED**

* MANUSCRIPT CLAIM: "-24 [-45, -3] (p = 0.037), with QGD-Δ certifying 806 pairs against 830 for B0"
* TABLE / FIGURE: Table 6 (panel A)
* RESULT FILE: `QGD_Delta_Reproducibility/results/statistics/main_tests.json` → `tests.B3LYP/TZP.B0.{diff,ci95,p_holm_exact}; main_results models.{Q1,B0}.B3LYP/TZP.n_cert` gives "-24 [-45, -3] (p = 0.037), with QGD-Δ certifying 806 pairs against 830 for B0"
* ORIGINAL RUN RECORD: `analysis/QML/results/qml_results.json` → `tests.B3LYP/TZP.B0; models.{Q1,B0}.B3LYP/TZP.GM.n_cert` gives "-24 [-45, -3] (p = 0.037), with QGD-Δ certifying 806 pairs against 830 for B0"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_main_result.py`
* FUNCTION / CODE BLOCK: `QGD_Delta_Reproducibility/src/certification.py:27`; `analysis/S1/scripts/s1_qm9.py:184`; `analysis/S1/scripts/s1_qm9.py:172`; `analysis/QML/scripts/qml_eval.py:34`; `QGD_Delta_Reproducibility/src/data_loading.py:33`; `QGD_Delta_Reproducibility/src/statistics.py:24`; `analysis/QML/scripts/qml_eval.py:61`; `QGD_Delta_Reproducibility/src/statistics.py:53`; `QGD_Delta_Reproducibility/src/statistics.py:37`; `QGD_Delta_Reproducibility/src/statistics.py:53`; `QGD_Delta_Reproducibility/src/statistics.py:20`
* INPUT DATA: analysis/E0/data/qm9_molecules.csv; analysis/QML/data/preds_<model>.npz (stored per-molecule Δ-predictions); analysis/QML/data/features_ideal.npz (index U)
* CONFIGURATION: `analysis/S1/scripts/s1_qm9.py:18`; `analysis/S1/scripts/s1_qm9.py:19`; `analysis/S1/scripts/s1_qm9.py:20`; `analysis/S1/scripts/s1_qm9.py:21`; `analysis/QML/scripts/qml_common.py:12`; `analysis/QML/scripts/qml_common.py:13`; `analysis/QML/scripts/qml_common.py:14`; `analysis/QML/scripts/krr.py:5`; `analysis/QML/scripts/krr.py:6`; `analysis/QML/scripts/qgd.py:12`; `analysis/QML/scripts/qgd.py:14`; `QGD_Delta_Reproducibility/config/main_config.yaml:22`
* EXPERIMENT DEFINITION: package registry E2_secondary_levels (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:15`; `analysis/QML/QML_PROTOCOL.md:65`)
* EVIDENCE-REGISTRY ROW(S): "B3LYP/TZP: QGD-Δ − B0 [CI]" [VERIFIED]

**R04** — Abstract: reversal at B3LYP/TZP (Abstract; origin: robustness analysis (secondary low-cost level)) — **VERIFIED**

* MANUSCRIPT CLAIM: "the gain over B0 reversed (-24)"
* TABLE / FIGURE: Table 6 (panel A)
* RESULT FILE: `QGD_Delta_Reproducibility/results/statistics/main_tests.json` → `tests.B3LYP/TZP.B0.diff` gives "the gain over B0 reversed (-24)"
* ORIGINAL RUN RECORD: `analysis/QML/results/qml_results.json` → `tests.B3LYP/TZP.B0.diff` gives "the gain over B0 reversed (-24)"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_main_result.py`
* FUNCTION / CODE BLOCK: `QGD_Delta_Reproducibility/src/statistics.py:24`; `analysis/QML/scripts/qml_eval.py:61`; `QGD_Delta_Reproducibility/src/statistics.py:53`
* INPUT DATA: analysis/E0/data/qm9_molecules.csv; analysis/QML/data/preds_<model>.npz (stored per-molecule Δ-predictions); analysis/QML/data/features_ideal.npz (index U)
* CONFIGURATION: `analysis/S1/scripts/s1_qm9.py:18`; `analysis/S1/scripts/s1_qm9.py:19`; `analysis/S1/scripts/s1_qm9.py:20`; `analysis/S1/scripts/s1_qm9.py:21`; `analysis/QML/scripts/qml_common.py:12`; `analysis/QML/scripts/qml_common.py:13`; `analysis/QML/scripts/qml_common.py:14`; `analysis/QML/scripts/krr.py:5`; `analysis/QML/scripts/krr.py:6`; `analysis/QML/scripts/qgd.py:12`; `analysis/QML/scripts/qgd.py:14`; `QGD_Delta_Reproducibility/config/main_config.yaml:22`
* EXPERIMENT DEFINITION: package registry E2_secondary_levels (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:15`; `analysis/QML/QML_PROTOCOL.md:65`)
* EVIDENCE-REGISTRY ROW(S): "B3LYP/TZP: QGD-Δ − B0 [CI]" [VERIFIED]

**R05** — QGD-Δ − MF at the three secondary levels (§7.1; origin: robustness analysis (secondary low-cost level)) — **VERIFIED**

* MANUSCRIPT CLAIM: "(QGD-Δ - MF: -8, -19 and -45 at PBE/SZ, PBE/DZP and B3LYP/TZP)"
* TABLE / FIGURE: Table 6 (panel A)
* RESULT FILE: `QGD_Delta_Reproducibility/results/statistics/main_tests.json` → `tests.{PBE/SZ,PBE/DZP,B3LYP/TZP}.B5MF.diff` gives "(QGD-Δ - MF: -8, -19 and -45 at PBE/SZ, PBE/DZP and B3LYP/TZP)"
* ORIGINAL RUN RECORD: `analysis/QML/results/qml_results.json` → `tests.<level>.B5MF.diff` gives "(QGD-Δ - MF: -8, -19 and -45 at PBE/SZ, PBE/DZP and B3LYP/TZP)"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_main_result.py`
* FUNCTION / CODE BLOCK: `QGD_Delta_Reproducibility/src/statistics.py:24`; `analysis/QML/scripts/qml_eval.py:61`; `QGD_Delta_Reproducibility/src/statistics.py:53`
* INPUT DATA: analysis/E0/data/qm9_molecules.csv; analysis/QML/data/preds_<model>.npz (stored per-molecule Δ-predictions); analysis/QML/data/features_ideal.npz (index U)
* CONFIGURATION: `analysis/S1/scripts/s1_qm9.py:18`; `analysis/S1/scripts/s1_qm9.py:19`; `analysis/S1/scripts/s1_qm9.py:20`; `analysis/S1/scripts/s1_qm9.py:21`; `analysis/QML/scripts/qml_common.py:12`; `analysis/QML/scripts/qml_common.py:13`; `analysis/QML/scripts/qml_common.py:14`; `analysis/QML/scripts/krr.py:5`; `analysis/QML/scripts/krr.py:6`; `analysis/QML/scripts/qgd.py:12`; `analysis/QML/scripts/qgd.py:14`; `QGD_Delta_Reproducibility/config/main_config.yaml:22`
* EXPERIMENT DEFINITION: package registry E2_secondary_levels (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:15`; `analysis/QML/QML_PROTOCOL.md:65`)
* NOTE: not an evidence-registry row; traced through Table 6 panel A (generate_tables.py reads main_tests.json)

**R06** — 200 CAL/TEST re-splits with the frozen models (§7.2; origin: robustness analysis (post-hoc re-splits)) — **VERIFIED**

* MANUSCRIPT CLAIM: "QGD-Δ certified 380 ± 37, B0 255 ± 53 and MF 338 ± 37 (QGD-Δ - MF mean +41.7, 2.5–97.5% range [-35.1, 110.1])"
* TABLE / FIGURE: Table 6 (panel B)
* RESULT FILE: `QGD_Delta_Reproducibility/results/controls/controls.json` → `robustness.calibration_test_resplits_200.{Q1,B0,B5MF}.{cert_mean,cert_sd}; a3b_resplit diffs.Q1-B5MF` gives "QGD-Δ certified 380 ± 37, B0 255 ± 53 and MF 338 ± 37 (QGD-Δ - MF mean +41.7, 2.5–97.5% range [-35.1, 110.1])"
* ORIGINAL RUN RECORD: `analysis/STAGE1_AUDIT/results/a3b_resplit.json` → `models.{Q1,B0,B5MF}.{cert_mean,cert_sd}; diffs.Q1-B5MF` gives "QGD-Δ certified 380 ± 37, B0 255 ± 53 and MF 338 ± 37 (QGD-Δ - MF mean +41.7, 2.5–97.5% range [-35.1, 110.1])"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_controls.py`
* FUNCTION / CODE BLOCK: `analysis/STAGE1_AUDIT/scripts/a3b_resplit.py:50`
* INPUT DATA: analysis/QML/data/preds_<model>.npz; frozen certification graphs
* CONFIGURATION: `analysis/STAGE1_AUDIT/scripts/a3b_resplit.py:50`; `QGD_Delta_Reproducibility/config/seeds.yaml:15`
* EXPERIMENT DEFINITION: package registry E6_resplits_and_cal_bootstrap (post-hoc) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:40`)
* EVIDENCE-REGISTRY ROW(S): "200 CAL/TEST re-splits: QGD-Δ / B0 / MF mean" [VERIFIED]
* NOTE: the QGD-Δ − MF re-split interval is a single recorded source (registry status RECORDED)

**R07** — Calibration-graph bootstrap (2,000 resamples) (§7.2; origin: robustness analysis (post-hoc calibration bootstrap)) — **VERIFIED**

* MANUSCRIPT CLAIM: "QGD-Δ - B0 +93 [-25, 244] and QGD-Δ - MF -2 [-118, 115]"
* TABLE / FIGURE: Table 6 (panel B)
* RESULT FILE: `QGD_Delta_Reproducibility/results/controls/controls.json` → `robustness.calibration_bootstrap.{Q1-B0,Q1-B5MF}.{mean,q025,q975}` gives "QGD-Δ - B0 +93 [-25, 244] and QGD-Δ - MF -2 [-118, 115]"
* ORIGINAL RUN RECORD: `analysis/STAGE1_AUDIT/results/a3_statistics.json` → `calibration_resampling.diffs` gives "QGD-Δ - B0 +93 [-25, 244] and QGD-Δ - MF -2 [-118, 115]"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/reproduce_controls.py`
* FUNCTION / CODE BLOCK: `analysis/STAGE1_AUDIT/scripts/a3_statistics.py:79`
* INPUT DATA: analysis/STAGE1_AUDIT/results/a2_cert_<model>.npz
* CONFIGURATION: `analysis/STAGE1_AUDIT/scripts/a3b_resplit.py:50`; `QGD_Delta_Reproducibility/config/seeds.yaml:15`
* EXPERIMENT DEFINITION: package registry E6_resplits_and_cal_bootstrap (post-hoc) (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:40`)
* EVIDENCE-REGISTRY ROW(S): "Calibration-graph bootstrap: QGD-Δ − B0 / QGD-Δ − MF mean [2.5%, 97.5%]" [VERIFIED]

**R08** — External set X1 (graphs, pairs, heavy atoms; certificates of all models) (§7.2; origin: robustness analysis (external set X1)) — **PARTIALLY TRACEABLE (STORED-RESULT PROVENANCE)**; heavy-atom range: CONFLICT C-3 found in the first repair, RESOLVED in the second repair

* MANUSCRIPT CLAIM: "(40 graphs, 79 pairs, 10–14 heavy atoms), QGD-Δ certified 3 pairs and B0 4 (MF 17 with 2 incorrect and coverage 0.75; WL 8; fingerprint 7; gradient boosting 11)"
* TABLE / FIGURE: Table 6 (panel B)
* RESULT FILE: `analysis/QML/results/qml_external.json` → `sets.X1A.<model>.GM.{n_cert,n_wrong,graph_coverage}; qubits_x.{min,max}; (graphs/pairs: analysis/S2/results/s2_final.json external_methods.X1A)` gives "(40 graphs, 79 pairs, 10–14 heavy atoms), QGD-Δ certified 3 pairs and B0 4 (MF 17 with 2 incorrect and coverage 0.75; WL 8; fingerprint 7; gradient boosting 11)"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/generate_tables.py (read-only)`
* FUNCTION / CODE BLOCK: `analysis/QML/scripts/qml_external.py:62`; `analysis/QML/scripts/qml_external.py:132`; `analysis/S2/scripts/s2_main.py:179`
* INPUT DATA: analysis/S2/data/x1_molecules.csv
* CONFIGURATION: `analysis/QML/scripts/qml_external.py:62`
* EXPERIMENT DEFINITION: package registry E11_external (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:77`)
* EVIDENCE-REGISTRY ROW(S): "External X1: B0 / QGD-Δ / MF / WL / fingerprint / GB certificates" [VERIFIED]
* WHY NOT FULLY TRACEABLE: no package script produces or checks these values (registry lists generate_tables.py, which only reads qml_external.json); the X1 graph/pair counts (40/79) are typed in generate_tables.py and the prose and are found only in analysis/S2/results/s2_final.json, which no package script reads
* REPAIR UPDATE (stored-result provenance; `DATA_PROVENANCE.md` §6.1): producing script `analysis/QML/scripts/qml_external.py` (writes `qml_external.json`, line 191). 40 graphs / 79 pairs are also stored in `qml_external.json` → `sets.X1A.<model>.{n_test_graphs,n_test_edges}` (the earlier note that they occur only in `s2_final.json` was incomplete). The certificate tuples agree with `analysis/QML/results/rest_run.log` line 40, and B0 4/0 agrees with `s2_final.json` → `external_methods.X1A` and `s2_x1_edges.csv`. No package script regenerates or re-checks them.
* CONFLICT C-3 (RESOLVED in the second repair): the formerly printed "8–14 heavy atoms" equals `qubits_x` {8, 14}, which `qml_external.py` (lines 102, 107, 167) computes over X1 ∪ X2. The stored X1 molecules (`analysis/S2/data/x1_molecules.csv`, 191 molecules) and the X1A edges have 10–14 heavy atoms; 8 comes from X2 (C8H8). The earlier audit marked this range as matching; that was incorrect. Second repair: the printed range was corrected to "10–14 heavy atoms" (§7.2, Table 6, `generate_tables.py:157`, registry E11).

**R09** — External set X2 (C8H8, W1-F12 reference): certificates (§7.2; origin: robustness analysis (external set X2)) — **PARTIALLY TRACEABLE**

* MANUSCRIPT CLAIM: "QGD-Δ certified 211 (1 incorrect) and B0 180 (2 incorrect), with MF 403 (8 incorrect), WL 552, fingerprint 535 and gradient boosting 531"
* TABLE / FIGURE: Table 6 (panel B)
* RESULT FILE: `analysis/QML/results/qml_external.json` → `sets.X2ALL.<model>.GM.{n_cert,n_wrong}` gives "QGD-Δ certified 211 (1 incorrect) and B0 180 (2 incorrect), with MF 403 (8 incorrect), WL 552, fingerprint 535 and gradient boosting 531"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/generate_tables.py (read-only)`
* FUNCTION / CODE BLOCK: `analysis/QML/scripts/qml_external.py:62`
* INPUT DATA: analysis/S2/data/x2_molecules.csv
* CONFIGURATION: `analysis/QML/scripts/qml_external.py:62`
* EXPERIMENT DEFINITION: package registry E11_external (`QGD_Delta_Reproducibility/config/experiment_registry.yaml:77`)
* EVIDENCE-REGISTRY ROW(S): "External X2 (C8H8): B0 / QGD-Δ certified (incorrect)" [VERIFIED]
* WHY NOT FULLY TRACEABLE: single recorded source (qml_external.json); no package script re-derives or checks it (registry row compares the file with itself)
* REPAIR UPDATE (stored-result provenance; `DATA_PROVENANCE.md` §6.2): producing script `analysis/QML/scripts/qml_external.py`; the same tuples are printed in `analysis/QML/results/rest_run.log` line 41; B0 180/2 agrees with `analysis/S2/results/s2_final.json` → `external_methods.X2ALL` and `s2_x2_edges.csv` (946 pairs, 1 graph). No discrepancy; no package script regenerates or re-checks the values.

**R10** — Low-data n = 4,000, validation-loss: QGD-Δ − MF (§7.3; origin: Stage-2 (pre-specified low-data E6)) — **VERIFIED**

* MANUSCRIPT CLAIM: "(-59.8 [-97, -22], Holm p = 0.032)"
* TABLE / FIGURE: Table 6c
* RESULT FILE: `QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json` → `lowdata.4000.MSE.Q-MF.{mean,ci95,p_holm}` gives "(-59.8 [-97, -22], Holm p = 0.032)"
* ORIGINAL RUN RECORD: `analysis/STAGE2/results/s2_summary.json` → `lowdata.4000.MSE.Q-MF` gives "(-59.8 [-97, -22], Holm p = 0.032)"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/extract_stage2_supplementary.py`
* FUNCTION / CODE BLOCK: `analysis/STAGE2/scripts/s2_lowdata.py`; `analysis/STAGE2/scripts/s2_common.py:34`; `analysis/STAGE2/scripts/s2_analysis.py:81`; `analysis/STAGE2/scripts/s2_analysis.py:52`; `analysis/STAGE2/scripts/s2_analysis.py:30`; `analysis/STAGE2/scripts/s2_analysis.py:36`; `analysis/STAGE2/scripts/s2_analysis.py:23`
* INPUT DATA: analysis/STAGE2/results/lowdata/nN_dNN_<rep>.json
* CONFIGURATION: `analysis/STAGE2/scripts/s2_common.py:34`; `analysis/STAGE2/scripts/s2_lowdata.py`
* EXPERIMENT DEFINITION: Stage-2 protocol §7.7 low-data regime ('Stage-2 E6' in STAGE2_RESULTS.md); package registry E16_stage2_low_data (added in the traceability repair) (`analysis/STAGE2/STAGE2_ENHANCEMENT_PROTOCOL.md:230`; `QGD_Delta_Reproducibility/config/experiment_registry.yaml:116`)
* EVIDENCE-REGISTRY ROW(S): "Low-data n = 4000, validation-loss: Q − MF CI and Holm p" [VERIFIED]

**R11** — Low-data: QGD-Δ − MF decisions over the six size × criterion combinations (§7.3; origin: Stage-2 (pre-specified low-data E6)) — **VERIFIED**

* MANUSCRIPT CLAIM: "inconclusive at five of the six size × criterion combinations and negative at n = 4,000 under validation-loss selection"
* TABLE / FIGURE: Table 6c
* RESULT FILE: `QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json` → `lowdata.<n>.<arm>.Q-MF.decision` gives "inconclusive at five of the six size × criterion combinations and negative at n = 4,000 under validation-loss selection"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/extract_stage2_supplementary.py`
* FUNCTION / CODE BLOCK: `analysis/STAGE2/scripts/s2_analysis.py:81`; `analysis/STAGE2/scripts/s2_analysis.py:52`; `analysis/STAGE2/scripts/s2_analysis.py:30`; `analysis/STAGE2/scripts/s2_analysis.py:36`; `analysis/STAGE2/scripts/s2_analysis.py:23`
* INPUT DATA: analysis/STAGE2/results/lowdata/
* CONFIGURATION: `analysis/STAGE2/scripts/s2_common.py:34`; `analysis/STAGE2/scripts/s2_lowdata.py`
* EXPERIMENT DEFINITION: Stage-2 protocol §7.7 low-data regime ('Stage-2 E6' in STAGE2_RESULTS.md); package registry E16_stage2_low_data (added in the traceability repair) (`analysis/STAGE2/STAGE2_ENHANCEMENT_PROTOCOL.md:230`; `QGD_Delta_Reproducibility/config/experiment_registry.yaml:116`)
* EVIDENCE-REGISTRY ROW(S): "Low-data n = 800, validation-loss: Q − MF mean; decision" [VERIFIED]

**R12** — Low-data: QGD-Δ − C11 supported at all sizes under decision-aligned selection (§7.3; origin: Stage-2 (pre-specified low-data E6)) — **VERIFIED**

* MANUSCRIPT CLAIM: "QGD-Δ - C11 was supported at all three sizes under decision-aligned selection"
* TABLE / FIGURE: Table 6c
* RESULT FILE: `QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json` → `lowdata.<n>.PD.Q-C11.decision` gives "QGD-Δ - C11 was supported at all three sizes under decision-aligned selection"
* ORIGINAL RUN RECORD: `analysis/STAGE2/results/s2_summary.json` → `lowdata.<n>.PD.Q-C11.decision` gives "QGD-Δ - C11 was supported at all three sizes under decision-aligned selection"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/extract_stage2_supplementary.py`
* FUNCTION / CODE BLOCK: `analysis/STAGE2/scripts/s2_analysis.py:81`; `analysis/STAGE2/scripts/s2_analysis.py:52`; `analysis/STAGE2/scripts/s2_analysis.py:30`; `analysis/STAGE2/scripts/s2_analysis.py:36`; `analysis/STAGE2/scripts/s2_analysis.py:23`
* INPUT DATA: analysis/STAGE2/results/lowdata/
* CONFIGURATION: `analysis/STAGE2/scripts/s2_common.py:34`; `analysis/STAGE2/scripts/s2_lowdata.py`
* EXPERIMENT DEFINITION: Stage-2 protocol §7.7 low-data regime ('Stage-2 E6' in STAGE2_RESULTS.md); package registry E16_stage2_low_data (added in the traceability repair) (`analysis/STAGE2/STAGE2_ENHANCEMENT_PROTOCOL.md:230`; `QGD_Delta_Reproducibility/config/experiment_registry.yaml:116`)
* EVIDENCE-REGISTRY ROW(S): "Low-data, decision-aligned: sizes with Q − C11 supported" [VERIFIED]

**R13** — Molecular strata: QGD-Δ − MF negative in every stratum; none supported (§7.3; origin: Stage-2 (pre-specified strata E7)) — **VERIFIED**

* MANUSCRIPT CLAIM: "the QGD-Δ - MF point estimate was negative in every stratum and no stratum met the pre-specified support criterion"
* TABLE / FIGURE: Table 6d
* RESULT FILE: `QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json` → `strata.<s>.{Q-MF.mean, *.supported}` gives "the QGD-Δ - MF point estimate was negative in every stratum and no stratum met the pre-specified support criterion"
* ORIGINAL RUN RECORD: `analysis/STAGE2/results/s2_summary.json` → `strata` gives "the QGD-Δ - MF point estimate was negative in every stratum and no stratum met the pre-specified support criterion"
* SCRIPT: `QGD_Delta_Reproducibility/scripts/extract_stage2_supplementary.py`
* FUNCTION / CODE BLOCK: `analysis/STAGE2/scripts/s2_analysis.py:210`
* INPUT DATA: analysis/STAGE2/results/main/dNN_<rep>.npz (per-edge certificates)
* CONFIGURATION: `analysis/STAGE2/scripts/s2_analysis.py:210`
* EXPERIMENT DEFINITION: Stage-2 protocol §7.8 molecular regime ('Stage-2 E7' in STAGE2_RESULTS.md); package registry E17_stage2_molecular_strata (added in the traceability repair) (`analysis/STAGE2/STAGE2_ENHANCEMENT_PROTOCOL.md:238`; `QGD_Delta_Reproducibility/config/experiment_registry.yaml:127`)
* EVIDENCE-REGISTRY ROW(S): "Molecular strata: Q − MF negative in all 5 strata; none supported" [VERIFIED]
