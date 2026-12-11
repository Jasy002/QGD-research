# QGD-Delta — Statistical and Methodological Audit

**Project:** QGD-Delta
**Working directory:** `C:\AristotleProjects\drug000_full\output-final_aristotle\QGD_Delta_LaTeX_Final\`
**Date:** 2026-11-16
**Audit type:** READ-ONLY source-level statistical and methodological verification

---

## 1. Conformal Calibration

### Parameters Verified

| Parameter | Value | Source | Status |
|-----------|-------|--------|--------|
| CAL graphs | 143 | `analysis/S1/scripts/s1_qm9.py` line 199 | VERIFIED |
| Conformal rank | 137 | `analysis/E1/scripts/e1_common.py` line 19 | VERIFIED |
| Alpha | 0.05 | `s1_qm9.py` | VERIFIED |
| Formula | ceil((n+1)(1−α)) | `e1_common.py` | VERIFIED |

### Calculation

```
k = ceil((143 + 1) × (1 − 0.05) − 1e-12)
  = ceil(144 × 0.95 − 1e-12)
  = ceil(136.7999...)
  = 137
```

The manuscript states rank ⌈144 × 0.95⌉ = 137 of 143 CAL graphs. This matches the source implementation exactly.

### Calibration/Test Separation

- CAL graphs are drawn from QM9 formula-level CAL split (143 graphs)
- TEST graphs are drawn from QM9 formula-level TEST split (181 graphs)
- Training data (TRAIN split, 88 graphs) is used for σ-model fitting
- No data leakage between TRAIN/CAL/TEST splits

**Status: VERIFIED — proper train/cal/test separation confirmed.**

---

## 2. Graph Coverage Definition

### Mathematical Definition

graph_coverage = fraction of TEST graphs where **every edge** satisfies |εₑ| ≤ bₑ

Where:
- εₑ = corrected gap − reference gap
- bₑ = graph-calibrated bound (σₑ × q_GM)

### Source Code Verification

From `analysis/S1/scripts/s1_qm9.py` lines 238-248:

```python
cov = st <= dt                                       # |bc[i] - bc[k]| <= sigma * qGM
gcov = np.bincount(ginv, weights=(~cov).astype(float), minlength=ng) == 0
gc = int(gcov.sum())
```

A graph counts as covered only if ALL edges satisfy the bound inequality.

### Critical Distinction

| Metric | Definition | Relationship |
|--------|-----------|--------------|
| graph_coverage | Graphs where ALL edges satisfy |εₑ| ≤ bₑ | Graph-level bound compliance |
| Certificate correctness | |ε̂ₑ| > σₑ·q_GM AND sign wrong | Edge-level error detection |
| n_wrong | Certified edges with wrong sign | Subset of certificates |

**graph_coverage does NOT measure certificate correctness.** A graph can have graph_coverage < 1.0 even when all certificates are correct (e.g., B3 on X2 has 0 wrong certificates but graph_coverage = 0.0).

**Status: VERIFIED — definition correctly understood and implemented.**

---

## 3. Multiple-Comparison Correction

### Holm Procedure

- 5 comparators: B5MF, B5WL, B4, B3, B0 (or subsets)
- Holm adjustment applied to exact sign-flip p-values
- Manuscript states "Holm-adjusted over five comparators p = 4.39e-6"

### Verification

From `main_results.json` checks:
- "exact Holm p Q1-B0" observed = 4.39e-06
- All 193 consistency checks pass

**Status: VERIFIED — Holm procedure correctly applied.**

---

## 4. Fairness of Classical Comparisons

### Training Data Asymmetries

| Model | Training molecules | Notes |
|-------|-------------------|-------|
| QGD-Δ | 8,000 | Kernel models all use 8,000 |
| Mean-field (B5MF) | 8,000 | Data-matched |
| WL kernel (B5-WL) | 8,000 | Data-matched |
| Fingerprint (B4) | 8,000 | Data-matched |
| Gradient boosting (B3) | 34,610 | ≈4.3× more than kernel models |

The manuscript explicitly discloses this asymmetry: "gradient boosting B3 used 34,610 training molecules versus 8,000 for every kernel model (≈4.3×)."

**Status: VERIFIED — asymmetry disclosed and acknowledged.**

---

## 5. External X1/X2 Coverage Interpretation

### X1 (40 graphs, 79 pairs)

Uses QM9 CAL graphs for calibration. Exchangeability between QM9 CAL and X1 TEST is not established — different chemical domain. Results should be presented as external empirical evaluation, not formal conformal validation.

### X2 (single C8H8 graph, 946 pairs)

- Single graph — coverage is either 0.0 or 1.0
- Different chemical domain from QM9
- No separate X2 CAL graphs
- graph_coverage = 0.0 for ALL models (including B3 with 0 wrong certificates)

**Status: VERIFIED — limitations correctly identified in manuscript.**

---

## 6. Limitations Preserved

The manuscript appropriately includes:

| Limitation | Location | Status |
|------------|----------|--------|
| Single training subsample | §Results | PRESERVED |
| No quantum advantage claimed | §Conclusion | PRESERVED |
| No quantum hardware used | §Methods | PRESERVED |
| Finite-shot failure below B0 | §Results | PRESERVED |
| Classical baselines outperform QGD-Δ | §Results | PRESERVED |
| U0 interaction-off not conclusive | §Results | PRESERVED |
| X1/X2 not formal conformal validation | §Results | PRESERVED |

**Status: ALL LIMITATIONS PRESERVED — no overclaiming detected.**

---

## 7. Missing Elements

| Element | Status | Notes |
|---------|--------|-------|
| Runtime measurements | NOT PRESENT | Not in source data; not required by manuscript scope |
| Hardware noise model | NOT APPLICABLE | Exact classical simulation used |
| Computational resource requirements | PARTIAL | Qubit counts (1–9) mentioned; no wall-clock times |
| RDKit version | 2026.3.6 | Pinned in reproducibility summary |

**Status: No statistical methodology errors found.**

---

## Overall Statistical Assessment

The manuscript's statistical methodology is sound:
- Conformal calibration properly implemented with train/cal/test separation
- Holm multiple-comparison correction correctly applied
- Graph coverage correctly defined as graph-level bound compliance
- Training data asymmetries properly disclosed
- X1/X2 external evaluation appropriately qualified
- All negative findings included
- No overclaiming of quantum advantage or conformal guarantees

No corrections to statistical explanations are required.