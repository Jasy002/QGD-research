# QGD-Delta — Stage 4.8: Ablation Table Cross-Reference Audit

**Project root:** `C:\AristotleProjects\drug000_full\output-final_aristotle\`
**Audit type:** READ-ONLY source-level verification
**Date:** 2026-11-15

---

## A. Current Manuscript Wording

### Source File: `QGD_Delta_Manuscript/01_FINAL_MANUSCRIPT.md`

| Location | Text | Lines |
|----------|------|-------|
| §4.4 Feature-block ablations | "In single-block ablations, the excitation-number (PN) block alone yielded 76 certified pairs for QGD-Δ compared with 230 for the mean-field model. With the element (EL) block, the corresponding counts were 349 and 302, while the bond-order (BO) block yielded 307 and 299, respectively. Thus, QGD-Δ exceeded its mean-field counterpart with the element and bond-order blocks but performed substantially worse with the excitation-number block alone. These are single-split comparisons without an inferential test (stored results: `results/controls/controls.json`, `stage1_controls.feature_blocks`)." | Lines 406-408 |

### Issue Identified

The manuscript states:

> "(stored results: `results/controls/controls.json`, `stage1_controls.feature_blocks`)"

This could be interpreted as:
1. **Correct interpretation:** The data is in `results/controls/controls.json`, under the key `stage1_controls.feature_blocks`. (CORRECT)
2. **Incorrect interpretation:** The data is in two separate sources: `results/controls/controls.json` AND `stage1_controls.feature_blocks` (as if they were separate files). (INCORRECT — `stage1_controls.feature_blocks` is a nested key within `controls.json`, not a separate file)

### Correct Interpretation

The ablation data is stored as a nested key within `results/controls/controls.json`, NOT as a separate file. The phrase "`results/controls/controls.json`, `stage1_controls.feature_blocks`" should be read as "the file `results/controls/controls.json`, key `stage1_controls.feature_blocks`".

---

## B. Source Verification

### Source File: `QGD_Delta_Reproducibility/results/controls/controls.json`

| JSON Path | QGD-Δ | Mean-field | Source |
|-----------|-------|------------|--------|
| `stage1_controls.feature_blocks.Q1_onlyPN.n_cert` | 76 | — | VERIFIED |
| `stage1_controls.feature_blocks.B5MF_onlyPN.n_cert` | — | 230 | VERIFIED |
| `stage1_controls.feature_blocks.Q1_onlyEL.n_cert` | 349 | — | VERIFIED |
| `stage1_controls.feature_blocks.B5MF_onlyEL.n_cert` | — | 302 | VERIFIED |
| `stage1_controls.feature_blocks.Q1_onlyBO.n_cert` | 307 | — | VERIFIED |
| `stage1_controls.feature_blocks.B5MF_onlyBO.n_cert` | — | 299 | VERIFIED |

### Cross-Check with Manuscript §4.4

| Manuscript Claim (§4.4 line 408) | controls.json Value | Match? |
|----------------------------------|---------------------|--------|
| "excitation-number (PN) block alone yielded 76 certified pairs for QGD-Δ" | `Q1_onlyPN.n_cert = 76` | VERIFIED |
| "compared with 230 for the mean-field model" | `B5MF_onlyPN.n_cert = 230` | VERIFIED |
| "With the element (EL) block, the corresponding counts were 349" | `Q1_onlyEL.n_cert = 349` | VERIFIED |
| "and 302" | `B5MF_onlyEL.n_cert = 302` | VERIFIED |
| "the bond-order (BO) block yielded 307" | `Q1_onlyBO.n_cert = 307` | VERIFIED |
| "and 299" | `B5MF_onlyBO.n_cert = 299` | VERIFIED |

All ablation counts are verified against `controls.json`.

---

## C. Feature Dimension Verification

### Source File: `analysis/QML/scripts/qgd.py`

| Item | Value | Source Location | Status |
|------|-------|-----------------|--------|
| Feature dimension per time | 18 | Line 18: `NFEAT_PER_T = KMAX + len(ELEMS) + len(BORDERS)` = 10 + 4 + 4 | VERIFIED |
| PN features per time | 10 | `KMAX = 10` (P(N=k), k=0..9) | VERIFIED |
| EL features per time | 4 | `len(ELEMS) = 4` (C, N, O, F) | VERIFIED |
| BO features per time | 4 | `len(BORDERS) = 4` (1, 1.5, 2, 3) | VERIFIED |
| Times | 8 | `TIMES = np.arange(1, 9) * 0.5` (t ∈ {0.5, ..., 4.0}) | VERIFIED |
| Total features | 144 | 18 × 8 = 144 | VERIFIED |

### Feature Block Dimensions

| Feature Block | Per Time | × 8 Times | Total | Source | Status |
|---------------|----------|-----------|-------|--------|--------|
| PN (excitation-number P(N=k)) | 10 | × 8 | 80 | `qgd.py` line 17: `KMAX = 10` | VERIFIED |
| EL (element-resolved mean) | 4 | × 8 | 32 | `qgd.py` line 16: `len(ELEMS) = 4` | VERIFIED |
| BO (bond-order-resolved mean) | 4 | × 8 | 32 | `qgd.py` line 16: `len(BORDERS) = 4` | VERIFIED |
| **Full feature vector** | **18** | **× 8** | **144** | `qgd.py` line 18: `NFEAT_PER_T = 18` | VERIFIED |

---

## D. Summary Status Table

| Claim | Status | Evidence |
|-------|--------|----------|
| Ablation counts (76/230, 349/302, 307/299) match `controls.json` | VERIFIED | `controls.json` `stage1_controls.feature_blocks` |
| Cross-reference to `results/controls/controls.json` is correct | VERIFIED | File exists, contains `stage1_controls.feature_blocks` |
| Cross-reference to `stage1_controls.feature_blocks` as separate source | PARTIALLY VERIFIED | It's a JSON key within `controls.json`, not a separate file |
| Table 6 Panel B contains ablation numbers | CONTRADICTED | Table 6 Panel B contains robustness analyses, not ablation results |
| Ablation results are single-split comparisons without inferential test | VERIFIED | §4.4 line 408: "These are single-split comparisons without an inferential test" |
| Feature dimensions (PN=80, EL=32, BO=32, Full=144) | VERIFIED | `qgd.py` lines 16-18 |

---

## E. Recommended Correction

**Location:** `QGD_Delta_Manuscript/01_FINAL_MANUSCRIPT.md`, line 408

**Current text:**
> "(stored results: `results/controls/controls.json`, `stage1_controls.feature_blocks`)."

**Recommended replacement:**
> "(stored results: `results/controls/controls.json`, key `stage1_controls.feature_blocks`)"

Or more concise:
> "(stored results: `results/controls/controls.json`)"

---

## E. Additional Check: Table 6 Panel B

The Stage 4 task description mentions checking whether Table 6 Panel B contains feature-block ablation numbers.

### Source File: `QGD_Delta_Manuscript/01_FINAL_MANUSCRIPT.md`

| Location | Text | Lines |
|----------|------|-------|
| Table 6 Panel B (Robustness analyses) | Contains rows for: 7 training subsamples, 200 CAL/TEST re-splits, calibration-graph bootstrap, External X1, External X2, GFN2-xTB level identity | Lines 789-798 |

### Finding

Table 6 Panel B does **NOT** contain feature-block ablation numbers. The ablation numbers (76/230, 349/302, 307/299) are only in the §4.4 narrative text and in `controls.json`. The manuscript's §4.4 cross-reference to `controls.json` is correct, but there is no cross-reference to Table 6 Panel B for ablation data — which is correct because Table 6 Panel B does not contain ablation data.

If the manuscript had cross-referenced Table 6 Panel B for ablation data, that would be incorrect. It does not — the cross-reference is only to `controls.json`.

---

## F. Summary Status Table

| Claim | Status | Evidence |
|-------|--------|----------|
| Ablation counts (76/230, 349/302, 307/299) match `controls.json` | VERIFIED | `controls.json` `stage1_controls.feature_blocks` |
| Cross-reference to `results/controls/controls.json` is correct | VERIFIED | File exists, contains `stage1_controls.feature_blocks` |
| Cross-reference to `stage1_controls.feature_blocks` as separate source | PARTIALLY VERIFIED | It's a JSON key within `controls.json`, not a separate file |
| Table 6 Panel B contains ablation numbers | CONTRADICTED | Table 6 Panel B contains robustness analyses, not ablation results |
| Ablation results are single-split comparisons without inferential test | VERIFIED | §4.4 line 408: "These are single-split comparisons without an inferential test" |
| Feature dimensions (PN=80, EL=32, BO=32, Full=144) | VERIFIED | `qgd.py` lines 16-18 |
