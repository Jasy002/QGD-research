# SCIENTIFIC_CORRECTION_LOG

**Date:** 2026-11-04  
**Source file:** `QGD_DELTA_CONSOLIDATED_REVIEW_DRAFT.docx` (preserved unchanged)  
**Output file:** `QGD_DELTA_CORRECTED_REVIEW_DRAFT.docx`  
**Purpose:** Apply five corrections identified in `SCIENTIFIC_QUALITY_REVIEW.md`

---

## Correction 1: Abstract — MF coverage-gate disclosure

| Attribute | Detail |
|---|---|
| **Location** | Paragraph 7 (Abstract) |
| **Change** | Added disclosure that the decision-aligned selection rule raised MF to 377.9 ± 58.6 with mean graph coverage 0.922 (< 0.95 validity gate), invalidating that comparison |
| **Before:** "...and 382.9 ± 25.8 under a decision-aligned selection rule that improved the matched controls similarly." |
| **After:** "...and 382.9 ± 25.8 under a decision-aligned selection rule; however, the same rule raised MF to 377.9 ± 58.6 with mean graph coverage 0.922 (< 0.95 validity gate), invalidating that comparison." |
| **Evidence** | `END_TO_END_REPRODUCIBILITY_AUDIT.md` §3.2; `CLAIM_EVIDENCE_MATRIX.md` Claim 10 |

---

## Correction 2a: Table reference in §7.1

| Attribute | Detail |
|---|---|
| **Location** | Paragraph 91 (§7.1 Frozen main evaluation) |
| **Change** | "Table 2 and Figure 3 give the frozen evaluation" → "Table 1 gives the frozen evaluation" |
| **Evidence** | Table 1 in the draft is the primary certification results table; Table 2 is the matched-classical-controls table; no Figure 3 exists in the draft |

---

## Correction 2b: Table reference in §7.3

| Attribute | Detail |
|---|---|
| **Location** | Paragraph 98 (§7.3 Stage-2 repeated-draw analysis) |
| **Change** | "Table 4 and Figure 4 report 20 training draws" → "Table 4 reports 20 training draws" |
| **Evidence** | No Figure 4 exists in the draft; Table 4 is the approximate-levels table |

---

## Correction 2c: Table reference in §7.4

| Attribute | Detail |
|---|---|
| **Location** | Paragraph 101 (§7.4 Finite-shot results) |
| **Change** | "Table 5 and Figure 5 report the two setups separately." → "Table 3 reports the two setups separately." |
| **Evidence** | Table 5 in the draft is the claim-evidence map; Table 3 is the finite-shot analysis table; no Figure 5 exists |

---

## Correction 3: Bootstrap CI distinction

| Attribute | Detail |
|---|---|
| **Location** | New paragraph inserted after paragraph 91 (§7.1 Frozen main evaluation) |
| **Change** | Added paragraph distinguishing the graph-cluster bootstrap CI [39, 92] from the calibration-resplit interval [−25, 244], explaining they measure different uncertainty sources and neither invalidates nor replaces the other |
| **Text added:** "The graph-cluster bootstrap CI [39, 92] resamples formula graphs and bounds the frozen-evaluation difference. A separate calibration-bootstrap over CAL/TEST re-splits gives QGD-Δ − B0 = +93 [−25, 244], which includes zero (14% of re-split replicates at or below zero). These intervals measure different uncertainty sources: the former conditions on the observed CAL/TEST split, the latter propagates calibration-split variability; neither invalidates nor replaces the other." |
| **Evidence** | `END_TO_END_REPRODUCIBILITY_AUDIT.md` §2.4 |

---

## Correction 5: Baseline p-values with caveats

| Attribute | Detail |
|---|---|
| **Location** | Paragraph 95 (§7.2 Matched-control comparison) |
| **Change** | Integrated B4 under-coverage and B3 training-data asymmetry caveats into the same sentence as the Holm p < 10⁻¹⁹ claim |
| **Before:** "...each difference from QGD-Δ had an exact Holm p < 10⁻¹⁹. Two caveats apply. The fingerprint kernel under-covered on this split... Gradient boosting was trained on 34,610 molecules..." |
| **After:** "...fingerprint kernel 505 (1 incorrect; under-covered on this split: graph coverage 0.906, Clopper–Pearson upper limit 0.944 < 0.95; mean over 200 CAL/TEST re-splits 0.952), and gradient boosting 615 (0 incorrect; trained on 34,610 molecules, ~4.3× the 8,000 of the kernel models); each difference from QGD-Δ had an exact Holm p < 10⁻¹⁹, but the fingerprint comparison is not at the nominal validity level on this split and the gradient-boosting comparison is not data-matched." |
| **Evidence** | `END_TO_END_REPRODUCIBILITY_AUDIT.md` §7.2–7.3 |

---

## Verification results

| Check | Result |
|---|---|
| Abstract MF coverage-gate disclosure | Verified |
| Para 91 table reference corrected | Verified |
| Para 98 table reference corrected | Verified |
| Para 101 table reference corrected | Verified |
| CI distinction paragraph inserted | Verified |
| Baseline caveats integrated | Verified |
| No unsupported quantum advantage claim | Verified |
| No unsupported robustness claim | Verified |
| No classical superiority claim | Verified |
| Frozen +65 result preserved | Verified |
| Holm p = 4.39 × 10⁻⁶ preserved | Verified |
| Q1 − MF = −6 preserved | Verified |
| B0 = 287 preserved | Verified |
| Q1 = 352 preserved | Verified |
| Document opens successfully | Verified |
| Tables preserved (5 tables) | Verified |

---

## Files

| File | Path | Status |
|---|---|---|
| Source draft (unchanged) | `QGD_DELTA_CONSOLIDATED_REVIEW_DRAFT.docx` | Preserved |
| Corrected draft | `QGD_DELTA_CORRECTED_REVIEW_DRAFT.docx` | Created |
| This log | `SCIENTIFIC_CORRECTION_LOG.md` | Created |
