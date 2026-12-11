# QGD-Delta — Stage 4.6 Source-Level Verification: Ablation Table

**Project root:** `C:\AristotleProjects\drug000_full\output-final_aristotle\`
**Audit type:** READ-ONLY source-level verification
**Date:** 2026-11-15

---

## A. Ablation Values — Source Verification

### Source File

`QGD_Delta_Reproducibility/results/controls/controls.json` — section `stage1_controls.feature_blocks` (lines 203-228 of the committed file).

### Verified Ablation Counts

| Ablation | QGD-Δ certified | QGD-Δ wrong | Mean-field certified | Mean-field wrong | Source JSON path | Verified? |
|----------|-----------------|-------------|---------------------|-----------------|------------------|-----------|
| Full model (Q1) | 352 | 0 | 358 | 0 | `stage1_controls` → `Q1` / `B5MF` | VERIFIED |
| PN block only | 76 | 0 | 230 | 0 | `stage1_controls.feature_blocks.Q1_onlyPN` / `B5MF_onlyPN` | VERIFIED |
| EL block only | 349 | 0 | 302 | 0 | `stage1_controls.feature_blocks.Q1_onlyEL` / `B5MF_onlyEL` | VERIFIED |
| BO block only | 307 | 0 | 299 | 1 | `stage1_controls.feature_blocks.Q1_onlyBO` / `B5MF_onlyBO` | VERIFIED |

### Cross-Check with Manuscript

| Manuscript claim (§4.4, line 408) | controls.json value | Match? |
|-----------------------------------|---------------------|--------|
| "excitation-number (PN) block alone yielded 76 certified pairs for QGD-Δ compared with 230 for the mean-field model" | Q1_onlyPN=76, B5MF_onlyPN=230 | VERIFIED |
| "With the element (EL) block, the corresponding counts were 349 and 302" | Q1_onlyEL=349, B5MF_onlyEL=302 | VERIFIED |
| "the bond-order (BO) block yielded 307 and 299" | Q1_onlyBO=307, B5MF_onlyBO=299 | VERIFIED |

**Note:** The manuscript states MF bond-order = 299 with no wrong count mentioned; controls.json shows `B5MF_onlyBO.n_wrong = 1`. The manuscript text does not state the wrong count for BO ablation, so no contradiction.

---

## B. Feature Dimensions — Source Verification

### Source File

`analysis/QML/scripts/qgd.py` — lines 17-18:

```python
KMAX = 10  # P(N = k), k = 0..9
NFEAT_PER_T = KMAX + len(ELEMS) + len(BORDERS)  # = 10 + 4 + 4 = 18
```

where `ELEMS = ["C", "N", "O", "F"]` (4 elements) and `BORDERS = [1.0, 1.5, 2.0, 3.0]` (4 bond orders), with `TIMES = np.arange(1, 9) * 0.5` (8 time points).

### Dimension Breakdown

| Feature block | Per time | × 8 times | Total | Verified? |
|---------------|----------|-----------|-------|-----------|
| PN (excitation-number P(N=k), k=0..9) | 10 | ×8 | 80 | VERIFIED (KMAX=10) |
| EL (element-resolved mean, C/N/O/F) | 4 | ×8 | 32 | VERIFIED (len(ELEMS)=4) |
| BO (bond-order-resolved mean, 1/1.5/2/3) | 4 | ×8 | 32 | VERIFIED (len(BORDERS)=4) |
| **Full feature vector** | **18** | **×8** | **144** | VERIFIED (NFEAT_PER_T=18, 8 times) |

---

## C. Pair Count — Shared Across All Ablations

### Source File

`QGD_Delta_Reproducibility/results/controls/controls.json` — line 280:

```json
"pair_pearson": 0.7257238576198053,
"n_pairs": 1534
```

All ablation models (Q1_onlyPN, Q1_onlyEL, Q1_onlyBO, B5MF_onlyPN, etc.) are evaluated on the same held-out TEST set of **1,534 isomer pairs** across **181 formula graphs**. This is confirmed by:
- `controls.json` line 280: `n_pairs: 1534`
- Table 2 header: "Certified pairs (of 1,534)"
- `qml_common.py`: test molecules `m_te` from `mainTEST` portion of the frozen split

### Certification Rule — Identical Across All Models

All ablation models use the same `evaluate()` function from `analysis/S1/scripts/s1_qm9.py` (lines 184-283), which applies the identical split-conformal B0 certification layer:
- Same calibration quantile `qGM` computed from CAL graph scores
- Same decision rule `certify iff |d̂_e| > b_e = q̂ · σ_e`
- Same scale model `σ_e = exp(θ̂ᵀψ_e)` fitted on TRAIN edges

**Conclusion:** All ablation values in §4.4 are verified against `controls.json`. All counts use the same 1,534 held-out pairs with identical certification rules.

---

## D. Scripts That Generated the Controls

The ablation results were produced by `analysis/QML/scripts/qml_main.py` (STAGE="models") using the `run_kernel()` function with the `QGD` representation and feature subsets. The feature subsets (PN-only, EL-only, BO-only) are derived from the full 144-dimensional QGD feature matrix by column selection, as implemented in `qgd.py` `features_from_probs()` (lines 88-103).

---

**Overall ablation verification: VERIFIED.** All reported ablation counts match `controls.json` exactly.