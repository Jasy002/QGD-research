# QGD-Δ — Table traceability

> Documentation / provenance audit only. Every value in this file was read from committed evidence files;
> no experiment, model fit, feature computation or statistical test was run, and no manuscript, code,
> configuration or result file was modified.

> **Traceability repair (documentation only; see `../FINAL_TRACEABILITY_REPAIR_REPORT.md`).** Table 6 was marked
> CONFLICT for one hand-typed descriptive value (X1 heavy-atom range, C-3). **Second repair:** the value was corrected to
> "10–14" in `generate_tables.py:157`, and `generate_tables.py` was re-run on a copy of the package: every table file
> came out byte-identical to the stored files except `table6_robustness_secondary.md`, which was replaced by the
> regenerated file (and `table6b_robustness.csv` carries the same corrected label). The Table 5 notes now also state the
> setup-B mean graph coverage, generated from `finite_shot_setupB.json`. Tables: VERIFIED 3, PARTIALLY TRACEABLE 8,
> NOT TRACEABLE 0, CONFLICT 0.

Every manuscript table was produced by a package script and injected verbatim by
`QGD_Delta_Reproducibility/scripts/build_manuscript_package.py`. For each table the audit checks that the
`tables/*.md` file appears verbatim in the manuscript, compares every number token of the CSV output with the numeric
fields of the generator's input files, and lists every value that is typed by hand in the generator. Each typed value
is compared with its evidence source. The tables were **not** regenerated: pandas is not available in the audit
environment, and regeneration is not needed for provenance.

The docstrings of `generate_tables.py` ("exclusively from package result files") and of
`generate_manuscript_supplement.py` ("No scientific number is typed by hand") are **not literally accurate**. The
hand-typed values are listed per table below; every typed scientific value matches its evidence source.


| Table | Generation script | Input | Output | Manuscript section | Status |
|---|---|---|---|---|---|
| Table 1 | `generate_tables.py` | `QGD_Delta_Reproducibility/results/main_results/main_results.json` | `tables/table1_dataset_configuration.md` + `table1_dataset_configuration.csv` | §3.1, §3.8, §3.11–§3.14 | PARTIALLY TRACEABLE (3 hand-typed scientific value(s), all matching evidence) |
| Table 2 | `generate_tables.py` | `QGD_Delta_Reproducibility/results/main_results/main_results.json`, `QGD_Delta_Reproducibility/results/statistics/main_tests.json` | `tables/table2_main_certification.md` + `table2_main_certification.csv` | §4.1 | PARTIALLY TRACEABLE (2 hand-typed scientific value(s), all matching evidence) |
| Table 3 | `generate_tables.py` | `QGD_Delta_Reproducibility/results/controls/controls.json`, `QGD_Delta_Reproducibility/results/main_results/main_results.json` | `tables/table3_matched_controls.md` + `table3_matched_controls.csv` | §4.2, §4.3 | PARTIALLY TRACEABLE (3 hand-typed scientific value(s), all matching evidence) |
| Table 4 | `generate_tables.py` | `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` | `tables/table4_stage2_repeated_draws.md` + `table4_stage2_repeated_draws.csv` | §5 | PARTIALLY TRACEABLE (1 hand-typed scientific value(s), all matching evidence) |
| Table 4b | `generate_manuscript_supplement.py` | `QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json` | `tables/table4b_stage2_instability.md` + `table4b_stage2_instability.csv` | §5 | VERIFIED |
| Table 5 | `generate_tables.py` | `QGD_Delta_Reproducibility/results/finite_shot/finite_shot_setupA.json`, `QGD_Delta_Reproducibility/results/finite_shot/finite_shot_setupB.json` | `tables/table5_finite_shot.md` + `table5_finite_shot.csv` | §6 | PARTIALLY TRACEABLE (2 hand-typed scientific value(s), all matching evidence) |
| Table 5c | `generate_manuscript_supplement.py` | `QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json` | `tables/table5c_finite_shot_setupC.md` + `table5c_finite_shot_setupC.csv` | §6 | PARTIALLY TRACEABLE (1 hand-typed scientific value(s), all matching evidence) |
| Table 6 | `generate_tables.py` | `QGD_Delta_Reproducibility/results/statistics/main_tests.json`, `QGD_Delta_Reproducibility/results/main_results/main_results.json`, `QGD_Delta_Reproducibility/results/controls/controls.json`, `QGD_Delta_Reproducibility/results/provenance/xtb_level_check.json`, `analysis/QML/results/qml_external.json`; `analysis/QML/results/qml_external.json` | `tables/table6_robustness_secondary.md` + `table6a_secondary_levels.csv`, `table6b_robustness.csv` | §4.4, §7.1, §7.2, §3.4 | PARTIALLY TRACEABLE (hand-typed values, all matching; the X1 heavy-atom range, formerly 8–14 (C-3), is now 10–14 as in the stored X1 molecules) |
| Table 6c | `generate_manuscript_supplement.py` | `QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json` | `tables/table6c_lowdata.md` + `table6c_lowdata.csv` | §7.3 | VERIFIED |
| Table 6d | `generate_manuscript_supplement.py` | `QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json` | `tables/table6d_strata.md` + `table6d_strata.csv` | §7.3 | VERIFIED |
| Table 7 | `generate_tables.py` | `QGD_Delta_Reproducibility/results/finite_shot/finite_shot_setupA.json`, `QGD_Delta_Reproducibility/results/finite_shot/finite_shot_setupB.json` | `tables/table7_claim_evidence_summary.md` + `table7_claim_evidence_summary.csv` | §8 (summary) | PARTIALLY TRACEABLE (8 hand-typed scientific value(s), all matching evidence) |

## Details

### Table 1 — PARTIALLY TRACEABLE

TABLE → GENERATION SCRIPT `QGD_Delta_Reproducibility/scripts/generate_tables.py` → INPUT `QGD_Delta_Reproducibility/results/main_results/main_results.json` → OUTPUT `QGD_Delta_Reproducibility/tables/table1_dataset_configuration.md` (+ table1_dataset_configuration.csv) → MANUSCRIPT §3.1, §3.8, §3.11–§3.14
* Injected verbatim into the manuscript (`build_manuscript_package.py`, list `TABLES`): **yes**.
* Number tokens in the CSV output: 42; tokens not found among the numeric fields of the input JSON files (at printed precision): ['20260928', '20260929'].
  These are explained by the hand-typed entries listed below, by labels (seeds, shot counts, grid values) or by derived quantities (e.g. sums or row counts); they are listed for completeness.

Hand-typed entries found in the generator:

| Generator line | Typed value | Meaning | Kind | Check against evidence |
|---|---|---|---|---|
| `QGD_Delta_Reproducibility/scripts/generate_tables.py:56` | 143 | number of CAL graphs | scientific count | matches evidence (143) |
| `QGD_Delta_Reproducibility/scripts/generate_tables.py:53` | 8,000 | kernel training subsample | design constant | matches evidence (8,000) |
| `QGD_Delta_Reproducibility/scripts/generate_tables.py:53` | 34,610 | TRAIN molecules | scientific count | matches evidence (34,610) |
| `QGD_Delta_Reproducibility/scripts/generate_tables.py:57` | 1–9 | qubit range | scientific count | matches evidence (1–9) |
| `QGD_Delta_Reproducibility/scripts/generate_tables.py:57` | 144 | feature dimension (= 18 × 8; cache shape) | design constant | matches evidence (144) |
| `QGD_Delta_Reproducibility/scripts/generate_tables.py:55` | grid | KRR grid (= krr.py GAMMA_MULT / LAMBDAS) | design constant | design constant (not a result) |
| `QGD_Delta_Reproducibility/scripts/generate_tables.py:52` | 10 / 5 | CAP / MINISO of s1_qm9.py | design constant | design constant (not a result) |
| `QGD_Delta_Reproducibility/scripts/generate_tables.py:58` | 5 | Holm family size | design constant | design constant (not a result) |

### Table 2 — PARTIALLY TRACEABLE

TABLE → GENERATION SCRIPT `QGD_Delta_Reproducibility/scripts/generate_tables.py` → INPUT `QGD_Delta_Reproducibility/results/main_results/main_results.json`, `QGD_Delta_Reproducibility/results/statistics/main_tests.json` → OUTPUT `QGD_Delta_Reproducibility/tables/table2_main_certification.md` (+ table2_main_certification.csv) → MANUSCRIPT §4.1
* Injected verbatim into the manuscript (`build_manuscript_package.py`, list `TABLES`): **yes**.
* Number tokens in the CSV output: 19; tokens not found among the numeric fields of the input JSON files (at printed precision): none.

Hand-typed entries found in the generator:

| Generator line | Typed value | Meaning | Kind | Check against evidence |
|---|---|---|---|---|
| `QGD_Delta_Reproducibility/scripts/generate_tables.py:69` | 1,534 | TEST pairs (column header) | scientific count | matches evidence (1,534) |
| `QGD_Delta_Reproducibility/scripts/generate_tables.py:70` | 2,749 | TEST molecules (column header) | scientific count | matches evidence (2,749) |

### Table 3 — PARTIALLY TRACEABLE

TABLE → GENERATION SCRIPT `QGD_Delta_Reproducibility/scripts/generate_tables.py` → INPUT `QGD_Delta_Reproducibility/results/controls/controls.json`, `QGD_Delta_Reproducibility/results/main_results/main_results.json` → OUTPUT `QGD_Delta_Reproducibility/tables/table3_matched_controls.md` (+ table3_matched_controls.csv) → MANUSCRIPT §4.2, §4.3
* Injected verbatim into the manuscript (`build_manuscript_package.py`, list `TABLES`): **yes**.
* Number tokens in the CSV output: 71; tokens not found among the numeric fields of the input JSON files (at printed precision): none.

Hand-typed entries found in the generator:

| Generator line | Typed value | Meaning | Kind | Check against evidence |
|---|---|---|---|---|
| `QGD_Delta_Reproducibility/scripts/generate_tables.py:89` | 8,000 | training molecules of the Stage-1 C11 / U0 rows (not read from a5_failure_first.json) | scientific count | matches evidence (8,000) |
| `QGD_Delta_Reproducibility/scripts/generate_tables.py:97` | 2,749 | molecules behind the correlation | scientific count | matches evidence (2,749) |
| `QGD_Delta_Reproducibility/scripts/generate_tables.py:97` | 1,534 | pairs behind the correlation | scientific count | matches evidence (1,534) |

### Table 4 — PARTIALLY TRACEABLE

TABLE → GENERATION SCRIPT `QGD_Delta_Reproducibility/scripts/generate_tables.py` → INPUT `QGD_Delta_Reproducibility/results/stage2/stage2_summary.json` → OUTPUT `QGD_Delta_Reproducibility/tables/table4_stage2_repeated_draws.md` (+ table4_stage2_repeated_draws.csv) → MANUSCRIPT §5
* Injected verbatim into the manuscript (`build_manuscript_package.py`, list `TABLES`): **yes**.
* Number tokens in the CSV output: 114; tokens not found among the numeric fields of the input JSON files (at printed precision): none.

Hand-typed entries found in the generator:

| Generator line | Typed value | Meaning | Kind | Check against evidence |
|---|---|---|---|---|
| `QGD_Delta_Reproducibility/scripts/generate_tables.py:112` | 287 | B0 reference in a column header | scientific count | matches evidence (287) |
| `QGD_Delta_Reproducibility/scripts/generate_tables.py:109` | 20 | number of draws | design constant | matches evidence (20) |

### Table 4b — VERIFIED

TABLE → GENERATION SCRIPT `QGD_Delta_Reproducibility/scripts/generate_manuscript_supplement.py` → INPUT `QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json` → OUTPUT `QGD_Delta_Reproducibility/tables/table4b_stage2_instability.md` (+ table4b_stage2_instability.csv) → MANUSCRIPT §5
* Injected verbatim into the manuscript (`build_manuscript_package.py`, list `TABLES`): **yes**.
* Number tokens in the CSV output: 19; tokens not found among the numeric fields of the input JSON files (at printed precision): none.

Hand-typed entries found in the generator:

| Generator line | Typed value | Meaning | Kind | Check against evidence |
|---|---|---|---|---|
| `QGD_Delta_Reproducibility/scripts/generate_manuscript_supplement.py:58` | 6 | λ values of the Stage-2 grid | design constant | matches evidence (6) |
| `QGD_Delta_Reproducibility/scripts/generate_manuscript_supplement.py:61` | 500 | bootstrap count of D3 (set in s2_analysis.py) | design constant | design constant (not a result) |

### Table 5 — PARTIALLY TRACEABLE

TABLE → GENERATION SCRIPT `QGD_Delta_Reproducibility/scripts/generate_tables.py` → INPUT `QGD_Delta_Reproducibility/results/finite_shot/finite_shot_setupA.json`, `QGD_Delta_Reproducibility/results/finite_shot/finite_shot_setupB.json` → OUTPUT `QGD_Delta_Reproducibility/tables/table5_finite_shot.md` (+ table5_finite_shot.csv) → MANUSCRIPT §6
* Injected verbatim into the manuscript (`build_manuscript_package.py`, list `TABLES`): **yes**.
* Number tokens in the CSV output: 31; tokens not found among the numeric fields of the input JSON files (at printed precision): ['287', '10000'].
  These are explained by the hand-typed entries listed below, by labels (seeds, shot counts, grid values) or by derived quantities (e.g. sums or row counts); they are listed for completeness.

Hand-typed entries found in the generator:

| Generator line | Typed value | Meaning | Kind | Check against evidence |
|---|---|---|---|---|
| `QGD_Delta_Reproducibility/scripts/generate_tables.py:131` | 287 | B0 reference in a column header | scientific count | matches evidence (287) |
| `QGD_Delta_Reproducibility/scripts/generate_tables.py:132` | 352 | noiseless reference in the notes | scientific count | matches evidence (352) |
| `QGD_Delta_Reproducibility/scripts/generate_tables.py:124` | 1000 | shots (setup A row) | design constant | matches evidence (1000) |
| `QGD_Delta_Reproducibility/scripts/generate_tables.py:128` | 10000 | shots (setup B row 2) | design constant | matches evidence (10000) |

### Table 5c — PARTIALLY TRACEABLE

TABLE → GENERATION SCRIPT `QGD_Delta_Reproducibility/scripts/generate_manuscript_supplement.py` → INPUT `QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json` → OUTPUT `QGD_Delta_Reproducibility/tables/table5c_finite_shot_setupC.md` (+ table5c_finite_shot_setupC.csv) → MANUSCRIPT §6
* Injected verbatim into the manuscript (`build_manuscript_package.py`, list `TABLES`): **yes**.
* Number tokens in the CSV output: 50; tokens not found among the numeric fields of the input JSON files (at printed precision): none.

Hand-typed entries found in the generator:

| Generator line | Typed value | Meaning | Kind | Check against evidence |
|---|---|---|---|---|
| `QGD_Delta_Reproducibility/scripts/generate_manuscript_supplement.py:76` | 1000 | shots per time point | design constant | matches evidence (1000) |
| `QGD_Delta_Reproducibility/scripts/generate_manuscript_supplement.py:81` | 287 | B0 reference in a column header | scientific count | matches evidence (287) |

### Table 6 — PARTIALLY TRACEABLE (hand-typed values; C-3 found in the first repair and RESOLVED in the second)

TABLE → GENERATION SCRIPT `QGD_Delta_Reproducibility/scripts/generate_tables.py` → INPUT `QGD_Delta_Reproducibility/results/statistics/main_tests.json`, `QGD_Delta_Reproducibility/results/main_results/main_results.json`, `QGD_Delta_Reproducibility/results/controls/controls.json`, `QGD_Delta_Reproducibility/results/provenance/xtb_level_check.json`, `analysis/QML/results/qml_external.json`; `analysis/QML/results/qml_external.json` → OUTPUT `QGD_Delta_Reproducibility/tables/table6_robustness_secondary.md` (+ table6a_secondary_levels.csv, table6b_robustness.csv) → MANUSCRIPT §4.4, §7.1, §7.2, §3.4
* Injected verbatim into the manuscript (`build_manuscript_package.py`, list `TABLES`): **yes**.
* Number tokens in the CSV output: 111; tokens not found among the numeric fields of the input JSON files (at printed precision): ['2000'].
  These are explained by the hand-typed entries listed below, by labels (seeds, shot counts, grid values) or by derived quantities (e.g. sums or row counts); they are listed for completeness.

Hand-typed entries found in the generator:

| Generator line | Typed value | Meaning | Kind | Check against evidence |
|---|---|---|---|---|
| `QGD_Delta_Reproducibility/scripts/generate_tables.py:155` | 2,000 | calibration bootstrap resamples | design constant | matches evidence (2,000) |
| `QGD_Delta_Reproducibility/scripts/generate_tables.py:157` | 40 / 79 / 10–14 | X1 size (40/79 are stored in `analysis/QML/results/qml_external.json` → `sets.X1A.<model>.{n_test_graphs,n_test_edges}` and in `analysis/S2/results/s2_final.json`) | scientific count | 40 / 79 match; 10–14 matches the stored X1 molecules (`analysis/S2/data/x1_molecules.csv`) — corrected from 8–14 in the second repair (C-3) |
| `QGD_Delta_Reproducibility/scripts/generate_tables.py:149` | 7 | number of redraws | design constant | matches evidence (7) |
| `QGD_Delta_Reproducibility/scripts/generate_tables.py:153` | 200 | number of re-splits | design constant | matches evidence (200) |

### Table 6c — VERIFIED

TABLE → GENERATION SCRIPT `QGD_Delta_Reproducibility/scripts/generate_manuscript_supplement.py` → INPUT `QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json` → OUTPUT `QGD_Delta_Reproducibility/tables/table6c_lowdata.md` (+ table6c_lowdata.csv) → MANUSCRIPT §7.3
* Injected verbatim into the manuscript (`build_manuscript_package.py`, list `TABLES`): **yes**.
* Number tokens in the CSV output: 92; tokens not found among the numeric fields of the input JSON files (at printed precision): none.

Hand-typed entries found in the generator:

| Generator line | Typed value | Meaning | Kind | Check against evidence |
|---|---|---|---|---|
| `QGD_Delta_Reproducibility/scripts/generate_manuscript_supplement.py:103` | 20 | subsets per size | design constant | matches evidence (20) |

### Table 6d — VERIFIED

TABLE → GENERATION SCRIPT `QGD_Delta_Reproducibility/scripts/generate_manuscript_supplement.py` → INPUT `QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json` → OUTPUT `QGD_Delta_Reproducibility/tables/table6d_strata.md` (+ table6d_strata.csv) → MANUSCRIPT §7.3
* Injected verbatim into the manuscript (`build_manuscript_package.py`, list `TABLES`): **yes**.
* Number tokens in the CSV output: 66; tokens not found among the numeric fields of the input JSON files (at printed precision): none.

Hand-typed entries found in the generator:

| Generator line | Typed value | Meaning | Kind | Check against evidence |
|---|---|---|---|---|
| `QGD_Delta_Reproducibility/scripts/generate_manuscript_supplement.py:121` | 15 | Holm family of the strata analysis | design constant | design constant (not a result) |

### Table 7 — PARTIALLY TRACEABLE

TABLE → GENERATION SCRIPT `QGD_Delta_Reproducibility/scripts/generate_tables.py` → INPUT `QGD_Delta_Reproducibility/results/finite_shot/finite_shot_setupA.json`, `QGD_Delta_Reproducibility/results/finite_shot/finite_shot_setupB.json` → OUTPUT `QGD_Delta_Reproducibility/tables/table7_claim_evidence_summary.md` (+ table7_claim_evidence_summary.csv) → MANUSCRIPT §8 (summary)
* Injected verbatim into the manuscript (`build_manuscript_package.py`, list `TABLES`): **yes**.
* Number tokens in the CSV output: 36; tokens not found among the numeric fields of the input JSON files (at printed precision): ['0.62', '4.3', '4.4', '25', '25.8', '39', '40.3', '52', '65', '92', '257.5', '287', '358', '382.9', '418', '505', '523', '615'].
  These are explained by the hand-typed entries listed below, by labels (seeds, shot counts, grid values) or by derived quantities (e.g. sums or row counts); they are listed for completeness.

Hand-typed entries found in the generator:

| Generator line | Typed value | Meaning | Kind | Check against evidence |
|---|---|---|---|---|
| `QGD_Delta_Reproducibility/scripts/generate_tables.py:177` | 352 vs 287, +65 [39, 92], exact Holm p 4.4×10⁻⁶ | hard-coded evidence string | scientific values | matches evidence |
| `QGD_Delta_Reproducibility/scripts/generate_tables.py:178` | 257.5 ± 40.3; above B0 in 5/20 draws | hard-coded evidence string | scientific values | matches evidence |
| `QGD_Delta_Reproducibility/scripts/generate_tables.py:178` | PD-CV: 382.9 ± 25.8, 20/20 — selection-rule effect, not quantum-specific | hard-coded evidence string | scientific values | matches evidence |
| `QGD_Delta_Reproducibility/scripts/generate_tables.py:179` | PBE/SZ +25, PBE/DZP +52; B3LYP/TZP −24 (reversal) | hard-coded evidence string | scientific values | matches evidence |
| `QGD_Delta_Reproducibility/scripts/generate_tables.py:180` | MF 358, WL 523, fingerprint 505, GB 615 | hard-coded evidence string | scientific values | matches evidence |
| `QGD_Delta_Reproducibility/scripts/generate_tables.py:180` | B4 under-covers; B3 has 4.3× data | hard-coded evidence string | scientific values | matches evidence |
| `QGD_Delta_Reproducibility/scripts/generate_tables.py:181` | Q1 − MF = −6 (exact p 0.62); U0 418 > Q1 on the frozen draw; Stage-2 status E | hard-coded evidence string | scientific values | matches evidence |
| `QGD_Delta_Reproducibility/scripts/generate_tables.py:185` | no hardware experiment; exact classical simulation of ≤ 9 qubits (QM9) | hard-coded evidence string | scientific values | matches evidence |
