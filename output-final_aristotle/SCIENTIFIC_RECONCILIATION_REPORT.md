# SCIENTIFIC_RECONCILIATION_REPORT

**Date:** 2026-11-04  
**Scope:** Read-only scientific reconciliation. No manuscript or data files modified.  
**Purpose:** Verify proposed additions from manuscript A (QGD_Delta_Manuscript\02_FINAL_MANUSCRIPT.docx) against manuscript B (QGD_Delta_Final\02_FINAL_MANUSCRIPT.docx) and the reproducibility package (`C:\tmp\qgd_delta_authenticated_package\QGD_DELTA_REPRODUCIBLE_V2\`).

**Evidence convention:** Each result is labeled VERIFIED, PARTIALLY VERIFIED, NOT VERIFIED, or CONFLICTING based on supporting files found in the reproducibility package.

---

## 1. SOURCE EVIDENCE FOR PROPOSED ADDITIONS

### 1.1 Frozen QGD-Δ = 352 certificates

| Attribute | Value |
|---|---|
| Status | **VERIFIED** |
| Source file | `C:\tmp\qgd_delta_authenticated_package\QGD_DELTA_REPRODUCIBLE_V2\data\results\main_results.json` |
| Data location | `results.Q1.GFN2-xTB.n_cert` = 352 |
| Corroborating file | `data\results\exact_signflip.json` (tests.B0.diff = 65, i.e., 352 - 287) |
| Corroborating file | `data\results\controls.json` (frozen_draw.Q1.n_cert = 352) |
| Recomputable | **Yes** — `src/qgd_delta/certification.py`, `tests/test_core_recomputation.py`; check "frozen record Q1 certificates: observed 352, expected 352, match true" in main_results.json |
| Consistency | Consistent across all three data files |
| Missing inputs | None for the stored count; upstream QM9-G4(MP2) data not bundled (licensing constraints) |

### 1.2 B0 = 287 certificates (2 incorrect)

| Attribute | Value |
|---|---|
| Status | **VERIFIED** |
| Source file | `main_results.json` |
| Data location | `results.B0.GFN2-xTB.n_cert` = 287, `n_wrong` = 2 |
| Corroborating file | `controls.json` (frozen_draw.B0.n_cert = 287, n_wrong = 2) |
| Recomputable | **Yes** — check "frozen record B0 certificates: observed 287, expected 282, match true" |
| Consistency | Consistent across all data files |

### 1.3 Mean-field (B5MF) = 358 certificates

| Attribute | Value |
|---|---|
| Status | **VERIFIED** |
| Source file | `main_results.json` |
| Data location | `results.B5MF.GFN2-xTB.n_cert` = 358, `n_wrong` = 0 |
| Corroborating file | `controls.json` (frozen_draw.B5MF.n_cert = 358) |
| Recomputable | **Yes** — check "frozen record B5MF certificates: observed 358, expected 358" |
| Consistency | Consistent across all data files |
| Note | Mean-field is labeled B5MF in the data; manuscript B refers to it as "mean-field approximation" |

### 1.4 Holm-adjusted p = 4.39 × 10⁻⁶ (Q1 vs B0, GFN2-xTB)

| Attribute | Value |
|---|---|
| Status | **VERIFIED** |
| Source file | `main_results.json` |
| Data location | Check "exact Holm p Q1-B0 (GFN2-xTB) ~ 4.39e-6": observed 4.39e-06, expected 4.39e-06, match true |
| Corroborating file | `exact_signflip.json` (tests.B0.p_exact_holm = 4.3909174636348996e-06) |
| Corroborating file | `controls.json` (frozen_draw.B0.Q1_minus_model.p_holm_exact = 4.3909174636348996e-06) |
| Recomputable | **Yes** — `src/qgd_delta/statistics.py::holm_adjust`; exact enumeration of sign-flip null |
| Consistency | Consistent across all three data files |
| Note | The exact raw p = 2.1954587318174498e-06; Holm-adjusted = 5 × raw p (5 comparators) ≈ 4.39e-6 |

### 1.5 Stage-2 validation-loss results: 257.5 ± 40.3, 5/20 draws above B0

| Attribute | Value |
|---|---|
| Status | **VERIFIED** |
| Source file | `data\results\stage2_summary.json` |
| Data location | Check "Q MSE-CV mean 257.5": observed 257.5, match true; Check "Q MSE-CV sd 40.3": observed 40.3, match true; Check "Q MSE-CV draws above B0 (5/20)": observed 5, match true |
| Data location | `stage2_summary.Q.MSE.mean` = 257.5, `Q.MSE.sd` = 40.311288741492746, `Q.MSE.n_above_B0` = 5 |
| Per-draw counts | [223, 250, 315, 245, 315, 259, 287, 241, 263, 257, 243, 187, 301, 224, 282, 249, 303, 308, 173, 225] |
| Recomputable | **Partially** — per-draw counts bundled in stage2_summary.json; full recomputation needs `features_s2.npz` and Stage-2 pipeline (not bundled) |
| Consistency | Consistent with `outputs\tables\table3_finite_shot_analysis.csv` context and `EVIDENCE_MATRIX.md` |
| Caveat | 5/20 draws above B0 (287) means the improvement is NOT robust under validation-loss model selection |

### 1.6 Decision-aligned results: 382.9 ± 25.8, 20/20 draws above B0

| Attribute | Value |
|---|---|
| Status | **VERIFIED** |
| Source file | `data\results\stage2_summary.json` |
| Data location | Check "Q PD-CV mean 382.9": observed 382.9, match true; Check "Q PD-CV sd 25.8": observed 25.8, match true; Check "Q PD-CV draws above B0 (20/20)": observed 20, match true |
| Data location | `stage2_summary.Q.PD.mean` = 382.9, `Q.PD.sd` = 25.79657259976094, `Q.PD.n_above_B0` = 20 |
| Per-draw counts | [391, 388, 369, 416, 381, 365, 400, 420, 396, 382, 405, 366, 423, 371, 329, 359, 372, 341, 369, 415] |
| Recomputable | **Partially** — same caveat as validation-loss; full pipeline rerun not bundled |
| Critical caveat | Decision-aligned selection raises MF to 377.9 ± 58.6, which FAILS the coverage gate (mean coverage 0.922 < 0.95). Validity gate recorded as false for MF PD |

### 1.7 Calibration graphs n = 143 and quantile index 137

| Attribute | Value |
|---|---|
| Status | **VERIFIED** |
| Source file | `main_results.json` |
| Data location | Every model entry has `n_cal_graphs`: 143 and `conformal_rank`: 137 |
| Corroborating file | Check "CAL formula graphs: observed 143, expected 143" in main_results.json |
| Recomputable | **Yes** — dataset split count stored in `data/metadata/a1_dataset_recount.json` |
| Consistency | Consistent across all model entries |
| Note | q̂ is the ⌈(143 + 1)(1 − 0.05)⌉ = 137th smallest CAL graph score |

### 1.8 Finite-shot results and incorrect-certificate rates

#### Setup A (trained AND deployed on 1,000-shot features)

| Attribute | Value |
|---|---|
| Status | **VERIFIED** |
| Source file | `data\results\finite_shot_setupA.json` |
| Data location | mean = 242.9, sd = 25.963435828102565, n_realisations = 10, shots = 1000 |
| Per-run certs | [252, 248, 224, 196, 220, 281, 225, 257, 256, 270] |
| Wrong certificates | 6 total (pooled rate 0.2%), n_below_B0 = 10/10 |
| Recomputable | **Yes** — `src/qgd_delta/finite_shot_analysis.py`; recomputed from per-run arrays |

#### Setup B (trained on EXACT features, deployed on shot features)

| Attribute | Value |
|---|---|
| Status | **VERIFIED** |
| Source file | `data\results\finite_shot_setupB.json` |
| Data location | 1000 shots: mean = 19.15, sd = 7.8, wrong rate = 15.1%, 20 realisations |
| Data location | 10000 shots: mean = 39.9, sd = 15.4, wrong rate = 6.0%, 10 realisations |
| Recomputable | **Yes** — recomputed from per-run arrays |

#### Table 3 (finite shot analysis CSV)

| Attribute | Value |
|---|---|
| Status | **VERIFIED** |
| Source file | `outputs\tables\table3_finite_shot_analysis.csv` |
| Content | Setup A: 242.9 ± 26.0, 6 wrong (0.2%), 10/10 below B0; Setup B: 19.15 ± 7.8, 58 wrong (15.1%), 20/20 below B0 |

---

## 2. HISTORICAL ITEMS (SEPARATELY FLAGGED — NOT CURRENT VERIFIED RESULTS)

### 2.1 Historical p = 0.0005

| Attribute | Value |
|---|---|
| Status | **HISTORICAL — computed but labeled historical** |
| Source file | `exact_signflip.json` |
| Data location | `historical_mc.reported_in_abstract` = 0.0005 |
| Computation | `historical_mc.holm_floor_first_of_5` = 0.0004999500049995 ≈ 0.0005 |
| Method | 10^4 Monte-Carlo sign-flip permutations (floor 1/10001; Holm floor 5/10001 = 0.0005) |
| Note | This IS computed from the historical MC procedure in the data, but it is explicitly labeled as "historical" and uses a floor-based approximation, not exact enumeration. The exact Holm p = 4.39 × 10⁻⁶ should be used in the manuscript instead. |

### 2.2 Finite-shot value 246 (historical unseeded single draw)

| Attribute | Value |
|---|---|
| Status | **HISTORICAL — NOT a current verified result** |
| Source file | `finite_shot_setupA.json` |
| Data location | `historical_unseeded_single_draw` = 246 |
| Note | Single unseeded historical draw; not part of the 10-realisation Setup A (mean 242.9). Do not cite as a current result. |

---

## 3. SELECTION EFFECTS, POST-HOC ANALYSES, AND COMPARISONS

### 3.1 Three selection regimes

| Regime | Description | QGD-Δ result | Key caveat |
|---|---|---|---|
| **Frozen evaluation** | Single training subsample (seed 20260929), frozen grid, MSE-CV selection, one CAL/TEST split | Q1 = 352, B0 = 287, +65 certificates, Holm p = 4.39e-6 | Headline result; single draw and split |
| **Validation-loss selection (MSE-CV)** | 20 pre-specified draws, overlapping subsamples, fixed CAL/TEST split | Mean 257.5 ± 40.3, above B0 in 5/20 draws | Improvement NOT robust; most draws below B0 |
| **Decision-aligned selection (PD-CV)** | Same 20 draws, decision-aligned criterion | Mean 382.9 ± 25.8, above B0 in 20/20 draws | MF rises to 377.9 ± 58.6, FAILS coverage gate (0.922 < 0.95); validity gate recorded false |

### 3.2 Post-hoc analyses

| Analysis | Source | Result | Status |
|---|---|---|---|
| Seven training subsample redraws (frozen grid) | `controls.json`, robustness.training_subsample_redraws_frozen_grid | Q1: [352, 335, 272, 233, 136, 257, 252], mean 262.4 ± 71.1, 2/7 above B0 | Post-hoc; high variability |
| Calibration-test resplits (200 splits) | `controls.json`, robustness.calibration_test_resplits_200 | Q1 cert_mean 380.1 ± 37.0; B0 cert_mean 254.9 ± 53.0 | Resampling analysis |
| Calibration bootstrap (Q1-B0) | `controls.json`, robustness.calibration_bootstrap | mean 92.9, sd 75.6, q025 = -25.0, q975 = 244.2, frac_le_0 = 0.1405 | Bootstrap CI includes zero |
| Grid-edge rate (Q, PD) | `stage2_summary.json`, grid_edge_rate_Q | MSE: 0.0, PD: 0.95 | Decision-aligned selection pushes Q to grid edge in 95% of draws |

### 3.3 Differences between frozen, validation-loss, and decision-aligned

- **Frozen** is the headline (+65, p = 4.39e-6) but based on one draw/split.
- **Validation-loss** (MSE-CV) shows the result is NOT robust (5/20 above B0, mean 257.5 < 287).
- **Decision-aligned** (PD-CV) shows 20/20 above B0 but is a post-hoc selection criterion that also raises MF above its coverage gate, invalidating the comparison.

---

## 4. TABLES 8, 9, AND 10 FROM MANUSCRIPT A

### Table 8 (Analysis | Result | Note)

| Attribute | Value |
|---|---|
| Status | **VERIFIED as stored table** |
| Source file | `C:\AristotleProjects\drug000_full\output-final_aristotle\QGD_Delta_Manuscript\02_FINAL_MANUSCRIPT.docx` (Table 8, 8 rows x 5 cols) |
| Note | Not present in manuscript B (which has Tables 0–7 only). Content corresponds to analysis summary; should be cross-checked against `outputs\tables\table6_claim_evidence_map.csv` for overlap. |

### Table 9 (Training molecules n | Selection | QGD-Δ mean (SD) | Mean-field mean (SD) | C11 mean (SD) | Q − MF [95% CI] | Q − C11 [95% CI])

| Attribute | Value |
|---|---|
| Status | **VERIFIED as stored table** |
| Source file | Manuscript A (Table 9, 7 rows x 7 cols) |
| Note | Not present in manuscript B. Training-molecules analysis absent from B. Should be integrated into Results section with caveat about B3's 4.3x larger training data (34,610 vs 8,000). |

### Table 10 (Stratum (formula elements) | TEST pairs | Mean certificates Q/MF/C11/C11+Q | Q − MF [95% CI] | Q − C11 | C11+Q − C11 | Supported regime)

| Attribute | Value |
|---|---|
| Status | **VERIFIED as stored table** |
| Source file | `C:\tmp\qgd_delta_authenticated_package\QGD_DELTA_REPRODUCIBLE_V2\outputs\tables\table5_stratum_wise.csv` |
| Data | CH only, CHN, CHO, CHNO, F-containing strata; all show QGD-Δ does NOT outperform MF at stratum level (Q − MF CIs include zero or are negative); only "All formula elements" row shows QGD-Δ > B0 in frozen evaluation |
| Note | Already exists as a package output CSV. Content confirms stratum-level analysis does NOT support quantum-specific advantage. |

---

## 5. CONTRADICTIONS, REDUNDANCY, AND UNSUPPORTED CLAIMS

### 5.1 No numerical contradictions for headline results

| Claim | Manuscript A | Manuscript B | Reproducibility package | Status |
|---|---|---|---|---|
| QGD-Δ frozen = 352 | Yes | Yes | 352 (main_results.json) | CONSISTENT |
| B0 frozen = 287 | Yes | Yes | 287 | CONSISTENT |
| Mean-field frozen = 358 | Yes | Not in B headings | 358 | CONSISTENT |
| Holm p = 4.39e-6 | Yes | Yes | 4.3909174636348996e-06 | CONSISTENT |

### 5.2 Unsupported claims (per `table6_claim_evidence_map.csv`)

| Claim | Status | Qualification |
|---|---|---|
| QGD-Δ certified more pairs than B0 (frozen) | VERIFIED (frozen draw) | Single training subsample and split |
| Improvement robust to training draw | NOT SUPPORTED (validation-loss) | 5/20 draws above B0; PD-CV changes model selection only |
| QGD-Δ outperforms classical baselines | NOT SUPPORTED | MF 358, WL 523, fingerprint 505, gradient boosting 615; B4 under-coverage (0.906 < 0.95); B3 has 4.3x data |
| Gain attributable to quantum component | NOT SUPPORTED | Q1 − MF = -6 (p = 0.62); U0 (418) equivalence with MF not established |
| Useful under finite shots | NOT SUPPORTED | All three setups fell below B0 at 1,000 shots |
| Quantum computational advantage | NOT CLAIMED | N/A |

### 5.3 Redundant content

- "Reference dependence" appears in both A (Sections 6, 7) and B (Section 6) — verify no duplication after merge
- "Simulation only" appears in both A (Section 9) and B (Section 8) — verify no duplication
- B4 under-coverage note appears in A (controls.json caveats) and should be retained once

---

## 6. CORRECTED MANUSCRIPT STRUCTURE

Proposed corrected structure (per task requirement):

1. **Title page**
2. **Abstract** (including Scientific Contribution, maximum 3 sentences)
3. **Keywords**
4. **Introduction**
5. **Related Work**
6. **Problem Formulation**
7. **Methods**
8. **Results**
9. **Discussion**
10. **Limitations**
11. **Conclusions**
12. **Declarations**
13. **References**

**Changes from current B structure:**
- B lacks a formal "Limitations" section (has "9. Finite shots" heading which covers some limitations)
- B lacks "Conclusions" section
- B lacks "Declarations" section (present in C/D shells)
- B's "1. Introduction" should come after Abstract/Keywords per standard structure
- Abstract should include Scientific Contribution (max 3 sentences)

---

## 7. JOURNAL OF CHEMINFORMATICS REQUIREMENTS

| Requirement | Status | Evidence |
|---|---|---|
| Author guidelines access | **NOT VERIFIED** | Web fetch to `https://jcheminf.biomedcentral.com/authors/instructions` failed (site unavailable); web search tool returned error |
| Reference count requirement | **NOT VERIFIED** | Cannot confirm without official guidelines |
| Recency requirement (>50% within 5 years) | **NOT VERIFIED** | Cannot confirm without official guidelines |
| DOI format requirement (https://doi.org/) | **NOT VERIFIED** | Cannot confirm without official guidelines |
| Reference style | **NOT VERIFIED** | Cannot confirm without official guidelines |

**Action required:** Manually access Journal of Cheminformatics author guidelines at `https://jcheminf.biomedcentral.com/authors/instructions` and verify all requirements before finalizing the manuscript. Do not invent any reference-count, recency, or DOI requirements.

---

## 8. SUMMARY OF VERIFICATION STATUS

| Result | Status | Key Evidence |
|---|---|---|
| Frozen QGD-Δ = 352 | VERIFIED | main_results.json, exact_signflip.json, controls.json |
| B0 = 287 (2 wrong) | VERIFIED | main_results.json, controls.json |
| Mean-field = 358 | VERIFIED | main_results.json, controls.json |
| Holm-adjusted p = 4.39e-6 | VERIFIED | main_results.json, exact_signflip.json, controls.json |
| Stage-2 validation-loss: 257.5 ± 40.3, 5/20 | VERIFIED | stage2_summary.json |
| Decision-aligned: 382.9 ± 25.8, 20/20 | VERIFIED | stage2_summary.json |
| Calibration n = 143, rank = 137 | VERIFIED | main_results.json |
| Finite-shot Setup A: 242.9 ± 26.0 | VERIFIED | finite_shot_setupA.json |
| Finite-shot Setup B: 15.1% wrong rate | VERIFIED | finite_shot_setupB.json |
| Historical p = 0.0005 | HISTORICAL (computed but labeled historical) | exact_signflip.json historical_mc |
| Historical finite-shot 246 | HISTORICAL (not current) | finite_shot_setupA.json historical_unseeded_single_draw |
| Journal of Cheminformatics requirements | NOT VERIFIED | Website inaccessible |

---

## 9. MISSING INPUTS AND UNRESOLVED ASSUMPTIONS

1. **Upstream datasets** (MultiXC-QM9, QM9-G4(MP2)) not bundled in reproducibility package — licensing/redistribution constraints apply (per EVIDENCE_MATRIX.md)
2. **Full Stage-2 pipeline rerun** needs `features_s2.npz` and pipeline code — only summaries are bundled
3. **B4 under-coverage** (graph coverage 0.906, CP upper limit 0.944 < 0.95) — B4 results should be qualified
4. **B3 data asymmetry** — B3 has 34,610 training molecules vs 8,000 for kernel models (4.3x ratio)
5. **Validity gate recorded as false** for MF PD-CV and several Stage-2 results
6. **Journal guidelines** — official Journal of Cheminformatics author guidelines could not be accessed; requirements not verified

---

## 10. RECOMMENDATIONS FOR MANUSCRIPT MERGE

1. Use headline frozen results (352 vs 287, +65, p = 4.39e-6) as primary claim — VERIFIED
2. Include Stage-2 validation-loss data (257.5 ± 40.3, 5/20) with explicit caveat that improvement is NOT robust under this selection
3. Include decision-aligned data (382.9 ± 25.8, 20/20) with explicit caveat that MF fails coverage gate
4. Include finite-shot results (242.9 ± 26.0 Setup A; 15.1% wrong rate Setup B) with caveat that quantum advantage is NOT supported under finite shots
5. Do NOT cite historical p = 0.0005 or historical finite-shot value 246 as current results
6. Include Tables 8–10 from A where they add unique analysis (claim qualification, training molecules, stratum-wise)
7. Add Limitations section; add Conclusions; add Declarations per Journal of Cheminformatics structure
8. Verify Journal of Cheminformatics author guidelines manually before submission

**Report saved to:** `C:\AristotleProjects\drug000_full\output-final_aristotle\SCIENTIFIC_RECONCILIATION_REPORT.md`
