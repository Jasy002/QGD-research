# SCIENTIFIC_QUALITY_REVIEW

**Date:** 2026-11-04  
**Document reviewed:** `QGD_DELTA_CONSOLIDATED_REVIEW_DRAFT.docx`  
**Constraints used:** `CLAIM_EVIDENCE_MATRIX.md`, `END_TO_END_REPRODUCIBILITY_AUDIT.md`, `B0_CERTIFICATE_FORENSIC_AUDIT.md`  
**Purpose:** Identify substantive problems that could lead to reviewer rejection. Read-only; no files modified.

---

## Summary

The draft accurately reports the frozen-evaluation results (QGD-Δ 352 vs B0 287, +65, Holm p = 4.39 × 10⁻⁶) and correctly states that the quantum-specific attribution is not supported (Q1 − MF = −6, p = 0.62). The limitations section is comprehensive and precise. However, five substantive issues could lead to reviewer rejection:

---

## Issue 1: Abstract presents decision-aligned results as an improvement without flagging the validity-gate failure

| Attribute | Detail |
|---|---|
| **Section** | Abstract (paragraph 7) |
| **Problem** | The abstract states QGD-Δ certified "382.9 ± 25.8 under a decision-aligned selection rule that improved the matched controls similarly" without clearly stating that the same rule raised the mean-field control to 377.95 ± 58.6 with mean graph coverage 0.9218 (< 0.95 nominal), failing the coverage gate and invalidating the comparison. A reviewer would flag this as overstating the decision-aligned result. |
| **Evidence** | `END_TO_END_REPRODUCIBILITY_AUDIT.md` §3.2: "MF PD-CV mean graph coverage = 0.9218 (< 0.95 nominal) — FAILS coverage gate"; `CLAIM_EVIDENCE_MATRIX.md` Claim 10: "decision-aligned comparison is therefore not valid." |
| **Proposed correction** | Revise the abstract sentence to: "under a decision-aligned selection rule QGD-Δ certified 382.9 ± 25.8 pairs (above B0 in 20 of 20 draws), but the same rule raised the mean-field control to 377.9 ± 58.6 with graph coverage 0.922 below the 0.95 validity gate, invalidating that comparison." |

---

## Issue 2: Dangling and wrong table/figure references

| Attribute | Detail |
|---|---|
| **Section** | §7.1 Training-draw analysis; §7.4 Finite-shot results |
| **Problem** | §7.1 references "Table 4, Table 4b, Figure 4" but the draft only contains Tables 1–5 (primary certification, matched controls, finite-shot, approximate levels, claim-evidence map). Table 4 in the draft is the approximate-levels table, not training-draw analysis. Figure 4/4b/5 do not exist in the draft. §7.4 states "Table 5 and Figure 5 report the two setups separately" but Table 5 in the draft is the claim-evidence map, not finite-shot results; the finite-shot table is Table 3. These are broken references that a reviewer would flag. |
| **Evidence** | Draft §7.1 paragraph 112: "Four analyses of training-draw dependence are distinguished (Table 4, Table 4b, Figure 4)"; Draft §7.4 paragraph 99: "Table 5 and Figure 5 report the two setups separately." Draft contains only Tables 1–5; Table 5 = claim-evidence map, Table 3 = finite-shot. |
| **Proposed correction** | Either (a) add the missing tables/figures from the reproducibility package outputs, or (b) remove/replace all references to non-existent tables/figures (Table 4b, Figure 4, Figure 5) and correct §7.1 to reference the training-draw table correctly and §7.4 to reference Table 3 (finite-shot) instead of Table 5. |

---

## Issue 3: Bootstrap CI interpretation — graph-level CI excludes zero but calibration bootstrap includes zero; not clearly reconciled

| Attribute | Detail |
|---|---|
| **Section** | Abstract; §7 Results; §9 Limitations |
| **Problem** | The draft reports the graph-cluster bootstrap CI [39, 92] (excludes zero) as the primary uncertainty for the +65 difference but does not clearly reconcile it with the calibration-bootstrap result (QGD-Δ − B0 +93 [−25, 244], frac_le_0 = 0.1405, which includes zero). The limitations mention "calibration variance" but do not state explicitly that 14% of CAL/TEST resplit replicates show QGD-Δ − B0 ≤ 0. A reviewer could treat the unqualified [39, 92] CI as overstated given the calibration bootstrap includes zero. |
| **Evidence** | `END_TO_END_REPRODUCIBILITY_AUDIT.md` §2.4: "calibration bootstrap (resampling CAL/TEST splits) has q025 = −25.0, q975 = 244.25, frac_le_0 = 0.1405"; `CLAIM_EVIDENCE_MATRIX.md` Claim 1: calibration bootstrap q025 = −25.0 includes zero. |
| **Proposed correction** | Add a sentence to §7 and §9: "The graph-cluster bootstrap CI [39, 92] excludes zero, but a calibration bootstrap over CAL/TEST resplits (200 splits) gives +93 [−25, 244] with 14% of replicates at or below zero, indicating that the +65 advantage is sensitive to the calibration split." |

---

## Issue 4: Table 1 caption/placement ambiguity — "Table 1" in draft is B's original Table 1 but text references may not match

| Attribute | Detail |
|---|---|
| **Section** | §7 Results (paragraph 91) |
| **Problem** | §7.1 states "Table 2 and Figure 3 give the frozen evaluation at GFN2-xTB" but Table 2 in the draft is the matched-classical-controls table (10 rows × 8 cols), not the primary certification table. Table 1 in the draft is the primary certification table (3 rows × 7 cols). The text says "Table 2" but means Table 1. Similarly Figure 3 does not exist in the draft. |
| **Evidence** | Draft §7.1 paragraph 91: "Table 2 and Figure 3 give the frozen evaluation at GFN2-xTB." Draft Table 1 = primary certification; Draft Table 2 = matched controls. Figure 3 does not exist. |
| **Proposed correction** | Change "Table 2 and Figure 3" to "Table 1" and remove the Figure 3 reference (or add the figure from the package outputs). Ensure all table references match the draft's actual table numbering (Table 1 = primary certification, Table 2 = matched controls, Table 3 = finite-shot, Table 4 = approximate levels, Table 5 = claim-evidence map). |

---

## Issue 5: "Each difference from QGD-Δ had an exact Holm p < 10⁻¹⁹" overstates classical-baseline comparisons without caveats in the same sentence

| Attribute | Detail |
|---|---|
| **Section** | §7.2 Matched-control comparison (paragraph 94) |
| **Problem** | The draft states WL 523, fingerprint 505, gradient boosting 615 each differ from QGD-Δ with "exact Holm p < 10⁻¹⁹" but the two caveats (B4 fingerprint under-coverage 0.906 < 0.95; B3 gradient boosting used ~4.3× more training data) appear in the *next* paragraph rather than qualifying the claim immediately. A reviewer could treat the unqualified p < 10⁻¹⁹ statement as misleading because the comparisons are not data-matched (B3) and one baseline is invalid at nominal coverage (B4). |
| **Evidence** | `END_TO_END_REPRODUCIBILITY_AUDIT.md` §7.2–7.3: B4 graph coverage 0.906 (CP upper limit 0.944 < 0.95); B3 n_train 34,610 vs 8,000 kernel models (4.33×). Draft §7.2 paragraphs 94–95 separate the claim from the caveats. |
| **Proposed correction** | Move the caveats into the same sentence or immediately adjacent: "WL 523, fingerprint kernel 505 (under-covered: graph coverage 0.906, 95% CP upper limit 0.944 < 0.95), and gradient boosting 615 (used ~4.3× more training data: 34,610 vs 8,000) each differed from QGD-Δ with exact Holm p < 10⁻¹⁹, but these comparisons are not all data-matched or coverage-valid." |

---

## Secondary observations (not sufficient alone for rejection, but should be fixed)

| Section | Issue | Evidence |
|---|---|---|
| §7.5 Robustness | "interaction-off models certified more pairs than QGD-Δ (Q − U0: −180.25 and −46.2)" — correct per `controls.json` (U0 = 418, Q1 = 352, diff = 66; the −180.25 and −46.2 appear to be Stage-2 values, not frozen). Mixing frozen and Stage-2 values without clear labeling could confuse. | `controls.json` frozen_draw: Q1 352, U0 418; `stage2_summary.json`: interaction-off contrasts vary by selection. |
| §9 Limitations | Item 12 "Conditional inference and test reuse" is present but does not quantify the conditional-inference problem explicitly. | Acceptable as-is; could be strengthened with the calibration-bootstrap frac_le_0 = 0.1405 figure. |
| References | Beaulieu missing author Anh Pham; Holm DOI Crossref 404 discrepancy; four arXiv-only references. Flagged as `[MANUAL REVIEW REQUIRED]` already. | `CLAIM_EVIDENCE_MATRIX.md`, `B0_CERTIFICATE_FORENSIC_AUDIT.md`. |

---

## Overall assessment

The draft is scientifically honest about the negative quantum-attribution result and the limitations of robustness. The five issues above are substantive: Issue 1 (abstract overstatement), Issue 2 (broken table/figure references), Issue 3 (unreconciled bootstrap CIs), Issue 4 (wrong table number in text), and Issue 5 (uncaveated baseline p-values). None require new experiments; all are correctable by text edits and table-reference fixes.

**Report saved to:** `C:\AristotleProjects\drug000_full\output-final_aristotle\SCIENTIFIC_QUALITY_REVIEW.md`
