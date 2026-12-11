# QGD-Δ — Data provenance

> Documentation / provenance audit only. Every value in this file was read from committed evidence files;
> no experiment, model fit, feature computation or statistical test was run, and no manuscript, code,
> configuration or result file was modified.

> **Traceability repair (documentation only; see `../FINAL_TRACEABILITY_REPAIR_REPORT.md`).** §6 was added: provenance
> of the four reported values that are read from stored result files (F12, K09 WL row, X1 = R08, X2 = R09). The
> X1/X2 trace found one discrepancy in a descriptive value (C-3, X1 heavy-atom range); it was corrected to "10–14" in the second repair.

DATA SOURCE → DOWNLOAD IDENTIFIER → PREPARATION SCRIPT → DERIVED FILE (SHA-256) → CONSUMING CLAIMS.

## 1. Public sources (from `QGD_Delta_Reproducibility/data/README.md` and manuscript §12)

| Dataset | Identifier | Used for | Stored in project |
|---|---|---|---|
| MultiXC-QM9 (`molecules_qm9.csv`) | figshare article 20936530, file 37216291; md5 `6696711db58a450f17bb4d3071be54e0` | approximate-level energies (GFN2-xTB, PBE/SZ, PBE/DZP, B3LYP/TZP) | no (raw download) |
| QM9-G4(MP2) | DOI 10.6084/m9.figshare.7951892, file 15134663 | G4(MP2) 0 K atomisation energies and ZPE | no (raw download) |
| C8H8 isomers (external X2) | DOI 10.6084/m9.figshare.22976018 | W1-F12 reference energies | no (raw download) |

## 2. Recorded join / identity check (`analysis/STAGE1_AUDIT/results/a0_data_provenance.json`)

| Field | Recorded value |
|---|---|
| MultiXC md5 | `6696711db58a450f17bb4d3071be54e0` (matches figshare: True) |
| MultiXC rows / G4(MP2) rows / inner join / committed | 133,055 / 133,858 / 133,055 / 133,055 |
| Rows dropped by the join | 0 |
| max abs diff of ref_AE after rebuild | 4.55e-13 kcal/mol |
| max abs diff of the GFN2-xTB error after rebuild | 6.09e-05 kcal/mol (float32 storage) |

The raw downloads are not in the project, so this check could not be repeated offline (gap G-17). The manuscript value
133,055 molecules (D01) agrees with this record and with the package recount.

## 3. Derived files: SHA-256 re-verified by this audit

Every file in `QGD_Delta_Reproducibility/data/data_manifest.csv` was hashed (read-only) and compared with the manifest.
Status counts (after the traceability repair): VERIFIED: 20, PARTIALLY TRACEABLE: 6, NOT TRACEABLE: 0, CONFLICT: 0.
(PARTIALLY TRACEABLE: the manifest names a stage directory rather than a single producing script. The repair identified
the single producing script of `qml_external.json`; the manifest file itself was not changed.)

| File | Bytes | SHA-256 vs manifest | Role | Produced by | Distributable | Consuming claims (Part A) | Status |
|---|---|---|---|---|---|---|---|
| `analysis/E0/data/qm9_molecules.csv` | 48109010 | match | per-molecule QM9 table: SMILES, formula, electronic G4(MP2) reference AE, approximate-level errors (GFN2-xTB, PBE/SZ, PBE/DZP, B3LYP/TZP) | `analysis/E0/scripts/prep_qm9.py from MultiXC-QM9 (figshare 20936530) + QM9-G4(MP2) (figshare 7951892)` | derived from public CC-BY data; see data/README.md | D01, D02, D03CA, D03TE, D03TR, D04, D05, D06, D07, D08, F01, F02, F08, F09, F10, F11, F13, K01, K02, K08, M01, M05, M07, M08, R01, R02, R03, R04, R05 | VERIFIED |
| `analysis/S2/data/qm9_xtb_tblite.csv` | 4546349 | match | independent GFN2-xTB recomputation (tblite) used only for the 0.0016 kcal/mol level-identity check | `analysis/S2 classical stage` (directory / stage, not a single script) | yes | D08 | PARTIALLY TRACEABLE |
| `analysis/QML/data/features_ideal.npz` | 105861799 | match | exact (statevector) QGD and mean-field features, 144-d per molecule | `analysis/QML/scripts/compute_features.py` | yes (regenerable) | F01, F02, F08, F09, F10, F11, F13, FS-A1, K01, K02, K08, M01, M05, M08, M09, M10, R01, R02, R03, R04, R05 | VERIFIED |
| `analysis/QML/data/features_noise.npz` | 13324434 | match | finite-shot / noise feature cache (historical setup-A arm) | `analysis/QML/scripts/compute_features.py` | yes (regenerable except salted-hash seed) | FS-A1, FS-H | VERIFIED |
| `analysis/QML/data/preds_meta.json` | 22112 | match | selected hyper-parameters and metadata of every stored Δ-model | `analysis/QML/scripts/qml_main.py` | yes | K06, K07, K10 | VERIFIED |
| `analysis/QML/data/preds_B3.npz` | 1995161 | match | stored per-molecule Δ-predictions of model B3 (all four levels) | `analysis/QML/scripts/qml_main.py` | yes (regenerable) | F01, F02, F08, F09, F10, F11, F13, K01, K02, K08, K09, M01, M05, M08, R01, R02, R03, R04, R05, R06 | VERIFIED |
| `analysis/QML/data/preds_B4.npz` | 1990568 | match | stored per-molecule Δ-predictions of model B4 (all four levels) | `analysis/QML/scripts/qml_main.py` | yes (regenerable) | F01, F02, F08, F09, F10, F11, F13, K01, K02, K08, K09, M01, M05, M08, R01, R02, R03, R04, R05, R06 | VERIFIED |
| `analysis/QML/data/preds_B5MF.npz` | 1908497 | match | stored per-molecule Δ-predictions of model B5MF (all four levels) | `analysis/QML/scripts/qml_main.py` | yes (regenerable) | F01, F02, F08, F09, F10, F11, F13, K01, K02, K08, K09, M01, M03, M04, M05, M08, R01, R02, R03, R04, R05, R06 | VERIFIED |
| `analysis/QML/data/preds_B5WL.npz` | 1961059 | match | stored per-molecule Δ-predictions of model B5WL (all four levels) | `analysis/QML/scripts/qml_main.py` | yes (regenerable) | F01, F02, F08, F09, F10, F11, F13, K01, K02, K08, K09, M01, M05, M08, R01, R02, R03, R04, R05, R06 | VERIFIED |
| `analysis/QML/data/preds_CTRL_randfeat.npz` | 1963194 | match | stored per-molecule Δ-predictions of model CTRL_randfeat (all four levels) | `analysis/QML/scripts/qml_main.py` | yes (regenerable) | F01, F02, F08, F09, F10, F11, F13, K01, K02, K08, K09, M01, M05, M08, R01, R02, R03, R04, R05, R06 | VERIFIED |
| `analysis/QML/data/preds_CTRL_shuffled.npz` | 1943174 | match | stored per-molecule Δ-predictions of model CTRL_shuffled (all four levels) | `analysis/QML/scripts/qml_main.py` | yes (regenerable) | F01, F02, F08, F09, F10, F11, F13, K01, K02, K08, K09, M01, M05, M08, R01, R02, R03, R04, R05, R06 | VERIFIED |
| `analysis/QML/data/preds_Q1.npz` | 1950432 | match | stored per-molecule Δ-predictions of model Q1 (all four levels) | `analysis/QML/scripts/qml_main.py` | yes (regenerable) | F01, F02, F08, F09, F10, F11, F13, K01, K02, K08, K09, M01, M03, M04, M05, M08, R01, R02, R03, R04, R05, R06 | VERIFIED |
| `analysis/QML/data/preds_Q1_shots1000.npz` | 1960698 | match | stored per-molecule Δ-predictions of model Q1_shots1000 (all four levels) | `analysis/QML/scripts/qml_main.py` | yes (regenerable) | F01, F02, F08, F09, F10, F11, F13, FS-H, K01, K02, K08, K09, M01, M05, M08, R01, R02, R03, R04, R05, R06 | VERIFIED |
| `analysis/QML/results/qml_results.json` | 162102 | match | recorded frozen evaluation (reference for all main-result checks) | `analysis/QML/scripts/qml_eval.py` | yes | F01, F02, F03, F06, F07, F08, F09, F10, F11, FS-H, K01, K02, K03, K05, K08, K10, M01, M05, M08, R01, R02, R03, R04, R05 | VERIFIED |
| `analysis/QML/results/qml_external.json` | 6153 | match | recorded external X1/X2 evaluation | `analysis/QML/scripts/qml_external.py` (identified in the repair: docstring '-> results/qml_external.json', `json.dump` at line 191; the manifest names only the directory) | yes | R08, R09 | VERIFIED (producer identified; stored-result provenance, see §6) |
| `analysis/S1/results/s1_qm9_final.json` | 473900 | match | recorded frozen certifier output | `analysis/S1/scripts/s1_qm9.py` | yes | via derived caches | VERIFIED |
| `analysis/STAGE1_AUDIT/results/a2_independent_certification.json` | 7954 | match | independent decision-layer re-implementation | `analysis/STAGE1_AUDIT/scripts/a2_independent_certification.py` | yes | via derived caches | VERIFIED |
| `analysis/STAGE1_AUDIT/results/a3_statistics.json` | 4500 | match | high-resolution tests (1e6 sign flips, 1e5 bootstrap) | `analysis/STAGE1_AUDIT/scripts/a3_statistics.py` | yes | F12, M02, M03, M04, R07 | VERIFIED |
| `analysis/STAGE1_AUDIT/results/a3b_resplit.json` | 2749 | match | 200 CAL/TEST re-splits | `analysis/STAGE1_AUDIT/scripts/a3b_resplit.py` | yes | K05, K09, R06 | VERIFIED |
| `analysis/STAGE1_AUDIT/results/a4_finite_shot_repeats.json` | 2415 | match | finite-shot setup A (10 seeded runs) | `analysis/STAGE1_AUDIT/scripts/a4_finite_shot_repeats.py` | yes | FS-A1, FS-ALL, FS-H | VERIFIED |
| `analysis/STAGE1_AUDIT/results/a5c_subsample_summary.json` | 2393 | match | 7 training-subsample redraws | `analysis/STAGE1_AUDIT/scripts/a5c_subsample_summary.py` | yes | S14 | VERIFIED |
| `analysis/STAGE2/results/s2_summary.json` | 154194 | match | 20-draw Stage-2 summary | `analysis/STAGE2/scripts` (directory / stage, not a single script) | yes | FS-B1, FS-C1, R10, R12, R13, S01, S02, S03, S04, S05, S06, S07, S08, S09, S10, S11, S12, S13, S15 | PARTIALLY TRACEABLE |
| `analysis/STAGE2/results/s2_fs1_recorded_model_shots.json` | 20293 | match | finite-shot setup B | `analysis/STAGE2/scripts` (directory / stage, not a single script) | yes | FS-ALL, FS-B1, FS-B2 | PARTIALLY TRACEABLE |
| `analysis/STAGE2/cache/features_s2.npz` | 168636960 | match | Stage-2 feature cache (Q, MF, U0, ND24, C11) | `analysis/STAGE2/scripts` (directory / stage, not a single script) | yes (regenerable) | via derived caches | PARTIALLY TRACEABLE |
| `analysis/STAGE2/cache/exactP_edge.npy` | 205881472 | match | Stage-2 exact outcome distributions for edge molecules (setup B input) | `analysis/STAGE2/scripts` (directory / stage, not a single script) | yes (regenerable) | FS-B1 | PARTIALLY TRACEABLE |
| `analysis/STAGE2/cache/exactP_edge_idx.npy` | 50392 | match | index of the above | `analysis/STAGE2/scripts` (directory / stage, not a single script) | yes (regenerable) | via derived caches | PARTIALLY TRACEABLE |

## 4. Reference-energy and preparation code

| Item | Code location |
|---|---|
| ref_AE definition `[AE_G4(MP2), 0 K + 0.9854 × ZPE] × 627.5095` | `analysis/E0/scripts/prep_qm9.py:21` |
| eV → kcal/mol factor 23.0605 and Hartree factor 627.5095 | `analysis/E0/scripts/prep_qm9.py:14` |
| inner join on the QM9 index | `analysis/E0/scripts/prep_qm9.py:20` |
| provenance re-check script | `analysis/STAGE1_AUDIT/scripts/a0_data_provenance.py` |
| manifest generator / verifier | `QGD_Delta_Reproducibility/scripts/make_data_manifest.py` |

## 5. Split provenance

The frozen evaluation uses the seeded formula-level split computed in `analysis/S1/scripts/s1_qm9.py`
(sha256(`20260928|S1|<formula>`)[0] mod 8: TRAIN < 2, CAL < 5, else TEST). The `split` column stored inside
`qm9_molecules.csv` comes from an earlier stage (`prep_qm9.py`, seed 20260927) and is **not** used by the frozen
evaluation (METHOD_TO_CODE_MAP.md item 3). Leakage checks: `results/main_results/main_results.json` → leakage.

## 6. Stored-result provenance (values read from stored result files, not regenerated by a package script)

Added in the documentation-only traceability repair. Nothing was recomputed: each value below was read back from the
stored files named, and no reproduction procedure is claimed for it. Status label **STORED-RESULT PROVENANCE**: the
value traces to a stored result file and the original script that wrote it, but no package script regenerates or
independently re-checks it.

### 6.1 External set X1 (manuscript §7.2; Table 6 panel B; claim R08; registry REG-100)

| Link | Evidence (read-only) |
|---|---|
| Producing script | `analysis/QML/scripts/qml_external.py` (docstring: `python3 scripts/qml_external.py -> results/qml_external.json`; `json.dump(OUT, …"qml_external.json")` at line 191). It rebuilds the frozen Stage-2 external rows verbatim from `analysis/S2/scripts/s2_main.py` §4 and evaluates every Δ-model with the unchanged QM9 calibration. |
| Inputs | `analysis/S2/data/x1_molecules.csv` (191 molecules = `n_x1`), frozen QM9 data and stored Δ-models |
| Stored result | `analysis/QML/results/qml_external.json` → `sets.X1A.<model>.GM.{n_cert,n_wrong,graph_coverage}`: B0 4/0 (0.95), Q1 3/0 (0.95), B5MF 17/2 (0.75), B5WL 8/0 (0.95), B4 7/0 (0.95), B3 11/0 (0.925); `sets.X1A.<model>.{n_test_graphs,n_test_edges}` = 40 / 79 |
| Independent stored record of the same run | `analysis/QML/results/rest_run.log` line 40 prints the same (n_cert, n_wrong, coverage) tuples for all six models |
| Independent stored record of B0 (classical S2 stage) | `analysis/S2/results/s2_final.json` → `external_methods.X1A`: GM n_cert 4, n_wrong 0, graph coverage 38/40 = 0.95; n_test_graphs 40, n_test_edges 79. Per-edge file `analysis/S2/results/s2_x1_edges.csv`: 79 X1A rows in 40 graphs, 4 with `cert_GM` = True, 0 of them with wrong sign. `qml_external.json` records `b0_reproduces_frozen_S2: true`. |
| Package handling | `QGD_Delta_Reproducibility/scripts/generate_tables.py` reads `qml_external.json` only (Table 6); the evidence registry compares the file with itself (REG-100) |
| Status | Certificate counts, coverage and 40 graphs / 79 pairs: **STORED-RESULT PROVENANCE, consistent across the stored records listed** (no package re-check). Heavy-atom range: CONFLICT C-3, **RESOLVED** in the second repair (below). |

**C-3 (found in the first repair; RESOLVED in the second repair).** The manuscript (§7.2, Table 6 panel B) and
`config/experiment_registry.yaml` E11 describe X1 as having "8–14 heavy atoms". The stored X1 molecule file gives 10–14
(`x1_molecules.csv`, columns `heavy` and `nheavy_pub`: 80 / 43 / 31 / 24 / 13 molecules with 10 / 11 / 12 / 13 / 14 heavy
atoms), the X1A edge file gives 10–14, and the `qml_external.py` docstring says "X1: PDS 10-14 heavy atoms". The value
8–14 matches `qml_external.json → qubits_x {min 8, max 14}`, which `qml_external.py` (lines 102, 107, 167) computes over
**all** external molecules X1 ∪ X2; the minimum 8 comes from X2 (C8H8). The existing evidence therefore contradicts the
attribution of "8–14" to X1. Because the user instruction for this repair forbids changing reported numbers, and because
the typed value also lives in `generate_tables.py` (code) and the generated Table 6, the first repair did **not** alter it.
The second repair corrected it to "10–14 heavy atoms" in §7.2, Table 6 (generator and generated files) and registry E11.
No certificate count, coverage or other X1 result is affected.

### 6.2 External set X2 (manuscript §7.2; Table 6 panel B; claim R09; registry REG-101)

| Link | Evidence (read-only) |
|---|---|
| Producing script | `analysis/QML/scripts/qml_external.py` (as above) |
| Inputs | `analysis/S2/data/x2_molecules.csv` (44 molecules = `n_x2`; C8H8 isomers with W1-F12 reference, figshare DOI 10.6084/m9.figshare.22976018) |
| Stored result | `qml_external.json` → `sets.X2ALL.<model>.GM.{n_cert,n_wrong}`: B0 180/2, Q1 211/1, B5MF 403/8, B5WL 552/1, B4 535/1, B3 531/0; one graph, 946 pairs |
| Independent stored record of the same run | `analysis/QML/results/rest_run.log` line 41 prints the same tuples |
| Independent stored record of B0 | `analysis/S2/results/s2_final.json` → `external_methods.X2ALL`: GM n_cert 180, n_wrong 2, 946 test edges, 1 graph; `analysis/S2/results/s2_x2_edges.csv`: 946 X2ALL rows, 180 certified, 2 of them with wrong sign |
| Status | **STORED-RESULT PROVENANCE, consistent across the stored records listed** (no package re-check). No discrepancy. |

### 6.3 The other two stored values

| Value | Stored result | Producing script | Status |
|---|---|---|---|
| Descriptive exact binomial p = 0.5 for 0 vs 2 incorrect certificates (§3.14; F12; REG-031) | `analysis/STAGE1_AUDIT/results/a3_statistics.json` → `wrong_certificates.exact_binomial_p_2_vs_0` | `analysis/STAGE1_AUDIT/scripts/a3_statistics.py` (line 100) | STORED-RESULT PROVENANCE (single recorded source) |
| WL mean certificates / incorrect over 200 CAL/TEST re-splits, 536.6 / 0.005 (§4.3; K09 WL row; REG-051) | `analysis/STAGE1_AUDIT/results/a3b_resplit.json` → `models.B5WL.{cert_mean,wrong_mean}` | `analysis/STAGE1_AUDIT/scripts/a3b_resplit.py` (line 50) | STORED-RESULT PROVENANCE (single recorded source; the GB and fingerprint means of the same sentence are also copied into `controls.json`) |

These four items (6.1–6.3) are the values that the manuscript §10, the package README §6 and
`05_FINAL_REPRODUCIBILITY_SUMMARY.md` now describe as read from stored result files rather than regenerated.

