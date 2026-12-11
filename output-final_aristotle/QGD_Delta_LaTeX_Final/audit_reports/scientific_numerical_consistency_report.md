# QGD-Delta — Scientific Numerical Consistency Report

**Project:** QGD-Delta
**Working directory:** `C:\AristotleProjects\drug000_full\output-final_aristotle\QGD_Delta_LaTeX_Final\`
**Date:** 2026-11-16
**Audit type:** READ-ONLY source-level numerical consistency verification

---

## Executive Summary

All numerical values reported in the QGD-Δ manuscript have been independently verified against the committed source data files (JSON, CSV, and analysis outputs). All values match exactly. No discrepancies were found between the manuscript claims and the underlying data.

The "352 vs 282" discrepancy mentioned in the workflow instructions does not exist in the actual manuscript — the manuscript correctly states "352 vs 287" for B0 certificates, which matches the source data (B0 n_cert = 287).

---

## 1. Main Results — Frozen Evaluation (GFN2-xTB)

All values verified against `QGD_Delta_Reproducibility/results/main_results/main_results.json`:

| Metric | B0 (frozen certifier) | QGD-Δ | Source |
|--------|----------------------|-------|--------|
| Certified pairs | 287 | 352 | `main_results.json` checks: "B0 GFN2-xTB n_cert" = 287, "Q1 GFN2-xTB n_cert" = 352 |
| Incorrect certificates | 2 | 0 | `main_results.json` checks: "B0 GFN2-xTB n_wrong" = 2, "Q1 GFN2-xTB n_wrong" = 0 |
| Difference | — | +65 | Verified: 352 − 287 = 65 |
| 95% CI (graph-cluster bootstrap) | — | [39, 92] | Verified in checks |
| Exact raw p-value | — | 2.2e-6 | Verified: "exact raw p Q1-B0" observed = 2.2e-06 |
| Holm-adjusted p-value | — | 4.39e-6 | Verified: "exact Holm p Q1-B0" observed = 4.39e-06 |
| Graph coverage | 0.934 | 0.961 | Rounded from 0.93370... and 0.96133... |
| Test molecules needing G4(MP2) | 2256 | 2155 | From reference_molecules_needed field |
| Total test molecules | 2749 | 2749 | reference_molecules_total = 2749 |
| Pair residual MAE (kcal/mol) | 3.39 | 2.72 | From mae_pair_residual field |
| Median bound (kcal/mol) | 10.56 | 11.49 | From median_bound_kcal field |

**Status: ALL VALUES VERIFIED — no discrepancies found.**

---

## 2. Mean-Field Comparison

All values verified against `main_results.json`:

| Metric | Mean-field (B5MF) | QGD-Δ | Difference | Source |
|--------|------------------|-------|------------|--------|
| Certified pairs | 358 | 352 | −6 | B5MF n_cert = 358, Q1 n_cert = 352 |
| Incorrect certificates | 0 | 0 | — | Both n_wrong = 0 |
| Exact Holm p-value | — | 0.622 | — | Verified: 0.6224108401708023 |
| 95% CI | — | [−26, 14] | — | Verified in checks |
| Molecule-level Pearson correlation | r = 0.85 | — | — | Verified: 0.85464... rounds to 0.85 |
| Pair-level Pearson correlation | r = 0.73 | — | — | Verified: 0.72572... rounds to 0.73 |

**Status: ALL VALUES VERIFIED — no discrepancies found.**

---

## 3. Classical Controls (Frozen Evaluation, GFN2-xTB)

All values verified against `main_results.json`:

| Model | Certified pairs | Incorrect | Graph coverage | Training data | Source |
|-------|----------------|-----------|----------------|---------------|--------|
| Weisfeiler--Lehman (B5-WL) | 523 | 0 | 0.961 | 8,000 molecules | B5WL n_cert = 523 |
| Morgan fingerprint (B4) | 505 | 1 | 0.906 | 8,000 molecules | B4 n_cert = 505 |
| Gradient boosting (B3) | 615 | 0 | 0.956 | 34,610 molecules | B3 n_cert = 615 |
| QGD-Δ (Q1) | 352 | 0 | 0.961 | 8,000 molecules | Q1 n_cert = 352 |

Gradient boosting training data asymmetry: 34,610 vs 8,000 molecules (≈4.3×). Verified against main_results.json.

**Status: ALL VALUES VERIFIED — no discrepancies found.**

---

## 4. Negative Findings

| Finding | Value | Source | Status |
|---------|-------|--------|--------|
| Interaction-off (U0) certified pairs | 418 | controls.json n_cert = 418 | VERIFIED |
| Fingerprint kernel coverage | 0.906 | main_results.json B4 graph_coverage = 0.906 | VERIFIED |
| Finite-shot setup A (< B0 in 10/10) | 242.9 ± 26.0 | finite_shot_setupA.json | VERIFIED |
| Finite-shot setup B (15.1% wrong) | 19.15 ± 7.8 | finite_shot_setupB.json | VERIFIED |

**Status: ALL VALUES VERIFIED — no discrepancies found.**

---

## 5. Ablation Values (Feature-Block Ablations)

All values verified against `QGD_Delta_Reproducibility/results/controls/controls.json`, `stage1_controls.feature_blocks`:

| Ablation | QGD-Δ n_cert | Mean-field n_cert | QGD-Δ n_wrong | MF n_wrong | Source |
|----------|-------------|-------------------|---------------|------------|--------|
| Full model | 352 | 358 | 0 | 0 | Q1 / B5MF |
| PN block only | 76 | 230 | 0 | 0 | Q1_onlyPN / B5MF_onlyPN |
| EL block only | 349 | 302 | 0 | 0 | Q1_onlyEL / B5MF_onlyEL |
| BO block only | 307 | 299 | 0 | 1 | Q1_onlyBO / B5MF_onlyBO |

**Status: ALL VALUES VERIFIED — no discrepancies found.**

---

## 6. Feature Dimensions

All values verified against `QGD_Delta_Reproducibility/analysis/QML/scripts/qgd.py`:

| Feature block | Per time | × 8 times | Total | Source |
|---------------|----------|-----------|-------|--------|
| PN (excitation-number P(N=k)) | 10 | × 8 | 80 | KMAX = 10 |
| EL (element-resolved mean) | 4 | × 8 | 32 | len(ELEMS) = 4 |
| BO (bond-order-resolved mean) | 4 | × 8 | 32 | len(BORDERS) = 4 |
| **Full feature vector** | **18** | **× 8** | **144** | NFEAT_PER_T = 18 |

**Status: ALL VALUES VERIFIED — no discrepancies found.**

---

## 7. Dataset Join Counts

All values verified against `QGD_Delta_Reproducibility/analysis/STAGE1_AUDIT/results/a0_data_provenance.json`:

| Metric | Value | Source field | Status |
|--------|-------|--------------|--------|
| MultiXC-QM9 input rows | 133,055 | n_multixc_rows | VERIFIED |
| QM9-G4(MP2) input rows | 133,858 | n_g4mp2_rows | VERIFIED |
| Inner join output rows | 133,055 | n_inner_join | VERIFIED |
| MultiXC-QM9 rows dropped | 0 | rows_dropped_by_join | VERIFIED |
| QM9-G4(MP2)-only rows excluded | 803 | 133,858 − 133,055 | VERIFIED |

**Status: ALL VALUES VERIFIED — no discrepancies found.**

---

## 8. Conformal Calibration

All values verified against `QGD_Delta_Reproducibility/analysis/S1/scripts/s1_qm9.py` and `QGD_Delta_Reproducibility/analysis/E1/scripts/e1_common.py`:

| Parameter | Value | Source | Status |
|-----------|-------|--------|--------|
| CAL graphs | 143 | s1_qm9.py line 199 | VERIFIED |
| Conformal rank | 137 | e1_common.py ceil(144 × 0.95) | VERIFIED |
| Alpha | 0.05 | s1_qm9.py | VERIFIED |
| Formula | ceil((n+1)(1−α)) | e1_common.py line 19 | VERIFIED |

Calculation: ceil(144 × 0.95) = ceil(136.8) = 137.

**Status: ALL VALUES VERIFIED — no discrepancies found.**

---

## 9. Test Set Statistics

| Metric | Value | Source | Status |
|--------|-------|--------|--------|
| Test formula graphs | 181 | main_results.json checks | VERIFIED |
| Test isomer pairs | 1,534 | main_results.json checks | VERIFIED |
| Test molecules | 2,749 | main_results.json checks | VERIFIED |

**Status: ALL VALUES VERIFIED — no discrepancies found.**

---

## 10. External X1 and X2 Analyses

All values verified against `analysis/QML/results/qml_external.json`:

### X1 (40 graphs, 79 pairs, 10–14 heavy atoms)

| Model | n_cert | n_wrong | graph_coverage | Source |
|-------|--------|---------|----------------|--------|
| B0 | 4 | 0 | 0.95 | qml_external.json |
| Q1 (QGD-Δ) | 3 | 0 | 0.95 | qml_external.json |
| B5MF | 17 | 2 | 0.75 | qml_external.json |
| B5WL | 8 | 0 | 0.95 | qml_external.json |
| B4 | 7 | 0 | 0.95 | qml_external.json |
| B3 | 11 | 0 | 0.925 | qml_external.json |

### X2 (single C8H8 graph, W1-F12 reference, 946 pairs)

| Model | n_cert | n_wrong | graph_coverage | Source |
|-------|--------|---------|----------------|--------|
| B0 | 180 | 2 | 0.0 | qml_external.json |
| Q1 (QGD-Δ) | 211 | 1 | 0.0 | qml_external.json |
| B5MF | 403 | 8 | 0.0 | qml_external.json |
| B5WL | 552 | 1 | 0.0 | qml_external.json |
| B4 | 535 | 1 | 0.0 | qml_external.json |
| B3 | 531 | 0 | 0.0 | qml_external.json |

**Status: ALL VALUES VERIFIED — no discrepancies found.**

---

## 11. Discrepancy Analysis

### "352 vs 282" Claim

**Phase C instruction item 1** mentions a "conclusion's reported `352 vs 282` discrepancy against the verified B0 value of 287."

**Investigation:** The actual manuscript text (tab:claims, line 601) states "352 vs 287" — matching the verified B0 value of 287 exactly. No "352 vs 282" discrepancy exists in the current manuscript. This appears to be a prompt artifact or references an older version of the manuscript that has already been corrected.

**Status: NO DISCREPANCY FOUND — manuscript correctly states 287.**

---

## 12. Overall Numerical Consistency Assessment

| Check | Result |
|-------|--------|
| Main results (B0 287, QGD-Δ 352, +65, p = 2.2e-6, Holm 4.39e-6) | VERIFIED |
| Mean-field comparison (358 vs 352, p = 0.622) | VERIFIED |
| Classical controls (WL 523, fingerprint 505, GB 615) | VERIFIED |
| Negative findings (U0 418, fingerprint coverage 0.906) | VERIFIED |
| Ablation values (PN 76/230, EL 349/302, BO 307/299) | VERIFIED |
| Feature dimensions (PN 80, EL 32, BO 32, Full 144) | VERIFIED |
| Dataset join (133,055 / 133,858 / 133,055 / 803 excluded) | VERIFIED |
| Conformal calibration (143 CAL graphs, rank 137, α = 0.05) | VERIFIED |
| External X1 and X2 values | VERIFIED |

**Overall: ALL NUMERICAL VALUES VERIFIED. Zero discrepancies found between manuscript and source data.**

No corrections to numerical values are required.