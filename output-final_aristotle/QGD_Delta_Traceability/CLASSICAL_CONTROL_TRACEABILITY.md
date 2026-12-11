# QGD-Δ — Classical control traceability

> Documentation / provenance audit only. Every value in this file was read from committed evidence files;
> no experiment, model fit, feature computation or statistical test was run, and no manuscript, code,
> configuration or result file was modified.

The four classical comparators of the frozen evaluation are traced independently below. The audit does **not**
assume that similarly named models share a pipeline. The frozen-evaluation models (model ids `B5MF`, `B5WL`, `B4`,
`B3`; script `analysis/QML/scripts/qml_main.py`) differ from:

* the Stage-2 'MF' and 'C11' representations (`analysis/STAGE2/scripts/s2_run.py`: extended grid, 20 draws, two
  selection criteria — `STAGE2_TRACEABILITY.md`);
* the Stage-1 C11 / U0 diagnostics (`analysis/STAGE1_AUDIT/scripts/a5_failure_first.py`, refits through
  `krr_runner.run_single`);
* the external-set predictions (`analysis/QML/scripts/qml_external.py::kernel_pred`).

All four frozen models share the certification layer, the test set and the calibration set:

* TEST: 181 formula graphs / 1,534 pairs (identical for every model)
* CAL: 143 graphs / 1,197 pairs; frozen σ-model fitted on 742 TRAIN pairs with cross-fitted predictions of the same model


## Mean-field (B5MF)

| Field | Trace |
|---|---|
| Role | matched control |
| Source script | `analysis/QML/scripts/qml_main.py --stage models` (original); package re-derivation `QGD_Delta_Reproducibility/scripts/reproduce_main_result.py` → `reproduce_controls.py` |
| Exact functions | `analysis/QML/scripts/qgd.py:123`; `analysis/QML/scripts/qgd.py:106`; `analysis/QML/scripts/compute_features.py:23`; `analysis/QML/scripts/qml_main.py:96`; `analysis/QML/scripts/qml_main.py:33`; `analysis/QML/scripts/krr.py:54` |
| Feature representation | 144 product-state features (same readout map as QGD) → standardised → RBF kernel |
| Training data | 8,000 TRAIN molecules (`controls.json` frozen_draw.B5MF.n_train; `preds_meta.json` n_train = 8000); the seeded 8,000-molecule subsample (seed 20260929) shared with QGD-Δ |
| Test data | TEST: 181 formula graphs / 1,534 pairs (identical for every model) |
| Calibration data | CAL: 143 graphs / 1,197 pairs; frozen σ-model fitted on 742 TRAIN pairs with cross-fitted predictions of the same model |
| Hyper-parameter procedure | MSE-CV over the frozen grid m ∈ {0.25,…,4}, λ ∈ {10⁻³,…,1}, 5 formula-grouped folds (identical to QGD-Δ) |
| Selected hyper-parameters (GFN2-xTB, PBE/SZ, PBE/DZP, B3LYP/TZP) | [[0.25, 0.001], [0.25, 0.001], [0.25, 1.0], [0.25, 0.01]] |
| Result | 358 certified, 0 incorrect, graph coverage 0.928 [CP 0.880, 0.961]; QGD-Δ − model -6 [-26, 14], exact Holm p 0.622 |
| Result files | `QGD_Delta_Reproducibility/results/controls/controls.json` → frozen_draw.B5MF; `QGD_Delta_Reproducibility/results/main_results/main_results.json` → models.B5MF; predictions `analysis/QML/data/preds_B5MF.npz`; original `analysis/QML/results/qml_results.json` → models.B5MF |
| Table / manuscript section | §3.9, §4.2; Table 3; Figure 3; Table 6 |
| Traced manuscript claims | M01: VERIFIED; M02: VERIFIED; M03: VERIFIED; M04: VERIFIED; M05: VERIFIED |

## Weisfeiler–Lehman kernel (B5WL)

| Field | Trace |
|---|---|
| Role | classical baseline |
| Source script | `analysis/QML/scripts/qml_main.py --stage models` (original); package re-derivation `QGD_Delta_Reproducibility/scripts/reproduce_main_result.py` → `reproduce_controls.py` |
| Exact functions | `analysis/QML/scripts/compute_features.py:37`; `analysis/QML/scripts/qml_common.py:48`; `analysis/QML/scripts/qml_main.py:95`; `analysis/QML/scripts/qml_main.py:33`; `analysis/QML/scripts/krr.py:54` |
| Feature representation | WL subtree label counts (h = 3) of the same labelled, bond-weighted heavy-atom graph, labels kept if present in ≥ 5 subsample molecules → standardised → RBF |
| Training data | 8,000 TRAIN molecules (`controls.json` frozen_draw.B5WL.n_train; `preds_meta.json` n_train = 8000); the seeded 8,000-molecule subsample (seed 20260929) shared with QGD-Δ |
| Test data | TEST: 181 formula graphs / 1,534 pairs (identical for every model) |
| Calibration data | CAL: 143 graphs / 1,197 pairs; frozen σ-model fitted on 742 TRAIN pairs with cross-fitted predictions of the same model |
| Hyper-parameter procedure | MSE-CV, same grid and folds as QGD-Δ |
| Selected hyper-parameters (GFN2-xTB, PBE/SZ, PBE/DZP, B3LYP/TZP) | [[0.25, 0.01], [0.25, 0.01], [0.25, 0.1], [0.25, 0.1]] |
| Result | 523 certified, 0 incorrect, graph coverage 0.961 [CP 0.922, 0.984]; QGD-Δ − model -171 [-201, -141], exact Holm p 1.26e-23 |
| Result files | `QGD_Delta_Reproducibility/results/controls/controls.json` → frozen_draw.B5WL; `QGD_Delta_Reproducibility/results/main_results/main_results.json` → models.B5WL; predictions `analysis/QML/data/preds_B5WL.npz`; original `analysis/QML/results/qml_results.json` → models.B5WL |
| Table / manuscript section | §3.10, §4.3; Table 3; Figure 3 |
| Traced manuscript claims | K01: VERIFIED; K02: VERIFIED; K03: VERIFIED; K04: VERIFIED; K08: VERIFIED; K09: PARTIALLY TRACEABLE |

## Fingerprint kernel (B4)

| Field | Trace |
|---|---|
| Role | classical baseline |
| Source script | `analysis/QML/scripts/qml_main.py --stage models` (original); package re-derivation `QGD_Delta_Reproducibility/scripts/reproduce_main_result.py` → `reproduce_controls.py` |
| Exact functions | `analysis/S1/scripts/s1_qm9.py:64`; `analysis/QML/scripts/qml_main.py:96`; `analysis/QML/scripts/krr.py:10`; `analysis/QML/scripts/krr.py:7`; `analysis/QML/scripts/krr.py:54` |
| Feature representation | Morgan radius-2, 2,048-bit fingerprints of the QM9 `smiles` column → Tanimoto similarity T, kernel Tᵖ (no standardisation) |
| Training data | 8,000 TRAIN molecules (`controls.json` frozen_draw.B4.n_train; `preds_meta.json` n_train = 8000); the seeded 8,000-molecule subsample (seed 20260929) shared with QGD-Δ |
| Test data | TEST: 181 formula graphs / 1,534 pairs (identical for every model) |
| Calibration data | CAL: 143 graphs / 1,197 pairs; frozen σ-model fitted on 742 TRAIN pairs with cross-fitted predictions of the same model |
| Hyper-parameter procedure | MSE-CV over p ∈ {1, 2, 3, 4, 6} (plays the role of m) and the same λ grid / folds |
| Selected hyper-parameters (GFN2-xTB, PBE/SZ, PBE/DZP, B3LYP/TZP) | [[1.0, 0.001], [1.0, 0.001], [1.0, 0.001], [1.0, 0.1]] |
| Result | 505 certified, 1 incorrect, graph coverage 0.906 [CP 0.854, 0.944]; QGD-Δ − model -153 [-181, -124], exact Holm p 2.07e-20 |
| Result files | `QGD_Delta_Reproducibility/results/controls/controls.json` → frozen_draw.B4; `QGD_Delta_Reproducibility/results/main_results/main_results.json` → models.B4; predictions `analysis/QML/data/preds_B4.npz`; original `analysis/QML/results/qml_results.json` → models.B4 |
| Table / manuscript section | §3.10, §4.3; Table 3; Figure 3 |
| Traced manuscript claims | K01: VERIFIED; K02: VERIFIED; K03: VERIFIED; K04: VERIFIED; K05: VERIFIED |

## Gradient boosting (B3)

| Field | Trace |
|---|---|
| Role | classical baseline |
| Source script | `analysis/QML/scripts/qml_main.py --stage models` (original); package re-derivation `QGD_Delta_Reproducibility/scripts/reproduce_main_result.py` → `reproduce_controls.py` |
| Exact functions | `analysis/QML/scripts/compute_features.py:52`; `analysis/QML/scripts/qml_main.py:56`; `QGD_Delta_Reproducibility/src/classical_baselines.py:15` |
| Feature representation | 217 RDKit 2-D descriptors + 1,024 Morgan count bits of the `can` SMILES (1,241 columns) |
| Training data | 34,610 TRAIN molecules (`controls.json` frozen_draw.B3.n_train; `preds_meta.json` n_train = 34610); ALL TRAIN molecules |
| Test data | TEST: 181 formula graphs / 1,534 pairs (identical for every model) |
| Calibration data | CAL: 143 graphs / 1,197 pairs; frozen σ-model fitted on 742 TRAIN pairs with cross-fitted predictions of the same model |
| Hyper-parameter procedure | NOT tuned: fixed HistGradientBoostingRegressor(max_iter=600, learning_rate=0.1, max_leaf_nodes=63, early_stopping=True, validation_fraction=0.1, random_state=20260929) |
| Selected hyper-parameters (GFN2-xTB, PBE/SZ, PBE/DZP, B3LYP/TZP) | — (no tuning) |
| Result | 615 certified, 0 incorrect, graph coverage 0.956 [CP 0.915, 0.981]; QGD-Δ − model -263 [-298, -229], exact Holm p 3.05e-35 |
| Result files | `QGD_Delta_Reproducibility/results/controls/controls.json` → frozen_draw.B3; `QGD_Delta_Reproducibility/results/main_results/main_results.json` → models.B3; predictions `analysis/QML/data/preds_B3.npz`; original `analysis/QML/results/qml_results.json` → models.B3 |
| Table / manuscript section | §3.10, §4.3; Table 3; Figure 3 |
| Traced manuscript claims | K01: VERIFIED; K02: VERIFIED; K03: VERIFIED; K04: VERIFIED; K06: VERIFIED; K07: VERIFIED |

## Documented asymmetries (recorded, not corrected)

| Asymmetry | Recorded fact (read at generation) | Source | Manuscript |
|---|---|---|---|
| Training-data size | B3 uses 34,610 molecules vs 8,000 for every kernel model (ratio 4.33) | `QGD_Delta_Reproducibility/results/controls/controls.json` → caveats.B3_data_budget | §3.10, §4.3, Abstract (K06, K07) |
| Fingerprint coverage | B4 graph coverage 0.906, CP [0.854, 0.944] (upper limit < 0.95); mean over 200 CAL/TEST re-splits 0.952 | `QGD_Delta_Reproducibility/results/controls/controls.json` → caveats.B4_undercoverage | §4.3, Abstract (K05) |
| Tuning limitation | B3 not tuned (fixed settings); kernel models tuned on a small grid | `analysis/QML/scripts/qml_main.py::run_b3`; `krr.py` grids | §3.10, §3.13 |
| Hyper-parameter-grid limitation | every frozen RBF bandwidth (QGD-Δ, MF, WL) = 0.25 and the fingerprint exponent p = 1, i.e. the lower grid edge (`preds_meta.json`: Q1 [0.25, 0.01], B5MF [0.25, 0.001], B5WL [0.25, 0.01], B4 [1.0, 0.001]); an exploratory extended-grid refit (`qml_main.py --stage gridcheck`, entries `*_gridx` in `preds_meta.json`) exists but is not reported in the manuscript | `analysis/QML/data/preds_meta.json` | §3.13, §9 (K10) |
| WL vocabulary filter | WL labels restricted to those present in ≥ 5 subsample molecules (recorded computational deviation) | `analysis/QML/scripts/qml_common.py:45` | §3.10 |
| Input SMILES column | QGD, MF, WL and B3 features are computed from the `can` column; the fingerprint kernel uses the QM9 `smiles` column | `analysis/S1/scripts/s1_qm9.py:64`; `analysis/QML/scripts/compute_features.py:15` | not stated in the manuscript (MINOR) |
