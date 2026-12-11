# QGD_DELTA_REFORMED_REPRODUCTION_STATUS

**Date:** 2026-11-04  
**Notebook:** `QGD_DELTA_COMPLETE_REPRODUCTION.ipynb`  
**Package:** `QGD_DELTA_REPRODUCIBLE_V2/`  
**Purpose:** End-to-end reproduction of the QGD-Delta reproducibility package core workflow.

## Notebook structure

| Cell type | Count |
|---|---|
| Markdown cells | 17 |
| Code cells | 16 |
| Total cells | 33 |

## What the notebook reproduces

| Result | Value | Status |
|---|---|---|
| B0 certified pairs | 287 | Independently recomputed from `a2_cert_B0.npz` |
| B0 wrong certificates | 2 | Independently recomputed |
| Q1 certified pairs | 352 | Independently recomputed from `a2_cert_Q1.npz` |
| Q1 wrong certificates | 0 | Independently recomputed |
| Q1 − B0 difference | +65 | Independently recomputed |
| Exact sign-flip p (Q1 vs B0) | 2.1954587318174498e-06 | Independently recomputed |
| Holm-adjusted p (Q1 vs B0) | 4.3909174636348996e-06 | Independently recomputed |
| Q1 − MF difference | −6 | Independently recomputed |
| Q1 − MF p-value | 0.6224108401708023 | Independently recomputed |
| Finite-shot Setup A mean | 242.9 | Independently recomputed |
| Finite-shot Setup B (1000 shots) mean | 19.15 | Independently recomputed |
| Finite-shot Setup B (10000 shots) mean | 39.9 | Independently recomputed |
| All 193 checks in `main_results.json` | All pass | Verified via `reproduce_all.py` |

## Cannot reproduce from bundled data (blockers)

| Blocker | Reason |
|---|---|
| Raw QM9/MultiXC-QM9 CSV datasets | Not bundled; figshare 20936530/37216291 (MultiXC-QM9), figshare 7951892/15134663 (QM9-G4(MP2)) |
| Full model refitting | Requires per-molecule predictions, feature tables, frozen code paths |
| Bound derivation (`bound = sigma * q`) | Requires per-molecule predictions, feature tables, frozen code paths, calibration data |
| Stage 2 full pipeline rerun | Needs `features_s2.npz` not bundled |
| Full manuscript/figure regeneration | May require files outside the package tree |

## Execution instructions

### Google Colab
1. Open https://colab.research.google.com
2. Upload `QGD_DELTA_COMPLETE_REPRODUCTION.ipynb`
3. Upload the `QGD_DELTA_REPRODUCIBLE_V2/` folder to Colab
4. Update `PACKAGE_ROOT` to `/content/QGD_DELTA_REPRODUCIBLE_V2`
5. Run all cells

### Local Python
1. Install dependencies: `pip install numpy pandas scipy scikit-learn pytest python-docx`
2. Place notebook alongside `QGD_DELTA_REPRODUCIBLE_V2/` or update `PACKAGE_ROOT`
3. Run: `jupyter notebook QGD_DELTA_COMPLETE_REPRODUCTION.ipynb`

## Files preserved

- All source files in `src/qgd_delta/` are unchanged
- All data files in `data/` are unchanged
- No p-values, differences, or confidence intervals are invented
- No new data created; all results computed from bundled observations

## Files created

| File | Path |
|---|---|
| Notebook | `QGD_DELTA_COMPLETE_REPRODUCTION.ipynb` |
| Status | `ONE_NOTEBOOK_REPRODUCTION_STATUS.md` |
