# QGD-Delta — Stage 4.4 Recommended Manuscript Outline

**Project root:** `C:\AristotleProjects\drug000_full\output-final_aristotle\`
**Authoritative manuscript:** `QGD_Delta_Manuscript/01_FINAL_MANUSCRIPT.md`
**Audit type:** READ-ONLY editorial recommendation
**Date:** 2026-11-15

---

## A. Current Manuscript Structure (Reference)

| # | Current Section | Lines |
|---|----------------|-------|
| 1 | Introduction | 37-93 |
| 2 | Related work | 95-126 |
| 3 | Methods | 127-353 |
| 3.1 | Dataset | 139-148 |
| 3.2 | Molecular graph representation | 150-156 |
| 3.3 | Reference electronic-structure calculations | 158-164 |
| 3.4 | GFN2-xTB error target | 166-176 |
| 3.5 | QGD representation | 178-183 |
| 3.6 | Hamiltonian and dynamics | 185-195 |
| 3.7 | Feature extraction | 197-204 |
| 3.8 | Δ-learning | 206-212 |
| 3.9 | Mean-field control | 214-230 |
| 3.10 | Classical baselines | 232-245 |
| 3.11 | Conformal certification | 247-264 |
| 3.12 | Data splitting | 266-273 |
| 3.13 | Hyperparameter selection | 275-289 |
| 3.14 | Statistical analysis | 291-318 |
| 3.15 | Finite-shot evaluation | 320-353 |
| 4 | Results | 355-408 |
| 4.1 | Primary certification results | 357-366 |
| 4.2 | Matched mean-field result | 368-382 |
| 4.3 | Classical controls | 384-404 |
| 4.4 | Feature-block ablations | 406-408 |
| 5 | Training-draw analysis | 410-443 |
| 6 | Finite-shot analysis | 445-468 |
| 7 | Robustness and secondary analyses | 470-512 |
| 7.1 | Secondary low-cost levels | 472-480 |
| 7.2 | Split and calibration resampling | 482-495 |
| 7.3 | Low-data regime and strata | 497-505 |
| 7.4 | Dataset and feature-map scope | 507-512 |
| 8 | Discussion | 514-564 |
| 9 | Limitations | 566-599 |
| 10 | Reproducibility | 601-615 |
| 11 | Conclusion | 617-625 |
| 12 | Data and code availability | 627-633 |
| 13 | References | 635-669 |

---

## B. Recommended Outline

### Option A — Current Structure (Recommended: KEEP)

The current structure is scientifically coherent and follows a logical progression:

| Proposed Section | Heading | Scientific Purpose | Current Location | Action | Content Change? | Author Approval? |
|------------------|---------|-------------------|-----------------|--------|-----------------|-----------------|
| 1 | Introduction | Problem, gap, objective, contributions | §1 | KEEP | No | No |
| 2 | Related work | Literature context, positioning | §2 | KEEP | Minor (add Kautish comparison) | Yes |
| 3 | Methods | Dataset, representation, quantum dynamics, learner, certification | §3 | KEEP | No | No |
| 4 | Results | Main findings, controls, ablations | §4 | KEEP | Minor (add ablation table) | Yes |
| 5 | Training-draw analysis | Draw dependence, variability | §5 | KEEP | No | No |
| 6 | Finite-shot analysis | Three setups | §6 | KEEP | No | No |
| 7 | Robustness and secondary analyses | Secondary levels, resampling, external sets | §7 | KEEP | No | No |
| 8 | Discussion | Interpretation of results | §8 | KEEP | No | No |
| 9 | Limitations | Study limitations | §9 | KEEP | No | No |
| 10 | Reproducibility | Reproducibility package, pinned versions | §10 | KEEP | No | No |
| 11 | Conclusion | Summary, contribution, future work | §11 | KEEP | Minor (add future work ref) | Yes |
| 12 | Data and code availability | Data sources, code location | §12 | KEEP | No | Yes (placeholders) |
| 13 | References | Bibliography | §13 | KEEP | No | No |

### Option B — Alternative Structure (Not Recommended)

If targeting a journal that prefers combined Results/Discussion:

| Proposed Section | Heading | Action |
|------------------|---------|--------|
| 1 | Introduction | KEEP |
| 2 | Related Work | KEEP |
| 3 | Methods | KEEP |
| 4 | Results and Discussion | MERGE §4 and §8 |
| 5 | Training-draw analysis | KEEP (could merge into Results) |
| 6 | Finite-shot analysis | KEEP (could merge into Results) |
| 7 | Robustness and secondary analyses | KEEP (could merge into Results) |
| 8 | Limitations | KEEP |
| 9 | Conclusion | KEEP |

**Recommendation:** Option A (current structure) is preferred. The current separation of Results (§4-7) from Discussion (§8) allows clear presentation of findings before interpretation. The separate Training-draw (§5) and Finite-shot (§6) sections are appropriate given their importance to the study's conclusions.

---

## C. Mapping Table: Proposed → Current

| Proposed Section | Current Source Section | Action | Scientific Content Change? | Author Approval Required? |
|------------------|----------------------|--------|---------------------------|---------------------------|
| 1. Introduction | §1 Introduction | KEEP | No | No |
| 2. Related work | §2 Related work | KEEP (minor addition: Kautish comparison) | Minor | Yes |
| 3. Methods | §3 Methods | KEEP | No | No |
| 3.1–3.15 | §3.1–3.15 subsections | KEEP | No | No |
| 4. Results | §4 Results | KEEP (minor addition: ablation table) | Minor | Yes |
| 4.1–4.4 | §4.1–4.4 subsections | KEEP | No | No |
| 5. Training-draw analysis | §5 Training-draw analysis | KEEP | No | No |
| 6. Finite-shot analysis | §6 Finite-shot analysis | KEEP | No | No |
| 7. Robustness and secondary analyses | §7 Robustness | KEEP | No | No |
| 8. Discussion | §8 Discussion | KEEP | No | No |
| 9. Limitations | §9 Limitations | KEEP | No | No |
| 10. Reproducibility | §10 Reproducibility | KEEP | No | No |
| 11. Conclusion | §11 Conclusion | KEEP (minor: future work reference) | Minor | Yes |
| 12. Data and code availability | §12 Data and code availability | KEEP | No | Yes (placeholders) |
| 13. References | §13 References | KEEP | No | No |

---

## D. Specific Section Recommendations

### Section 1 — Introduction (KEEP)
**Scientific purpose:** Establish problem, gap, objective, contributions.
**Current location:** Lines 37-93.
**Action:** KEEP.
**Minor additions:**
- Add paper-organization paragraph (1-2 sentences at end of section).
- Consider merging "Necessity of matched classical controls" with Related Work positioning to reduce redundancy.

### Section 2 — Related Work (KEEP)
**Scientific purpose:** Literature context and positioning.
**Current location:** Lines 95-126.
**Action:** KEEP with minor addition.
**Addition:** Brief comparative paragraph or table contrasting QGD-Δ with Kautish et al. (2026) on representation, target, certification, and controls.

### Section 3 — Methods (KEEP)
**Scientific purpose:** Complete methodology for reproduction.
**Current location:** Lines 127-353.
**Action:** KEEP.
**Minor addition:** Consider adding a notation table for symbols (d_ref,e, d̂_e, ε_e, σ_e, R_G, q̂, b_e, ĉ, g, θ̂, ψ_e).

### Section 4 — Results (KEEP)
**Scientific purpose:** Present findings without interpretation.
**Current location:** Lines 355-408.
**Action:** KEEP with minor addition.
**Addition:** Feature-block ablation results currently text-only (§4.4, line 408) — consider adding as a small table.

### Section 5 — Training-draw analysis (KEEP)
**Scientific purpose:** Assess draw dependence and variability.
**Current location:** Lines 410-443.
**Action:** KEEP.

### Section 6 — Finite-shot analysis (KEEP)
**Scientific purpose:** Assess finite-shot behaviour.
**Current location:** Lines 445-468.
**Action:** KEEP.

### Section 7 — Robustness and secondary analyses (KEEP)
**Scientific purpose:** Assess robustness across levels, resampling, external sets.
**Current location:** Lines 470-512.
**Action:** KEEP.

### Section 8 — Discussion (KEEP)
**Scientific purpose:** Interpret results, answer 8 questions.
**Current location:** Lines 514-564.
**Action:** KEEP.

### Section 9 — Limitations (KEEP)
**Scientific purpose:** Disclose study limitations.
**Current location:** Lines 566-599.
**Action:** KEEP.

### Section 10 — Reproducibility (KEEP)
**Scientific purpose:** Document reproducibility package and versioning.
**Current location:** Lines 601-615.
**Action:** KEEP.

### Section 11 — Conclusion (KEEP)
**Scientific purpose:** Summarize contribution and limitations.
**Current location:** Lines 617-625.
**Action:** KEEP with minor addition: one sentence referencing future experiment requirements from §8.8.

### Section 12 — Data and code availability (KEEP)
**Scientific purpose:** Document data sources and code location.
**Current location:** Lines 627-633.
**Action:** KEEP.
**Author action needed:** Fill in placeholders ([Author Name(s)], [Affiliation(s)], [e-mail address], [Repository URL / archive DOI]).

### Section 13 — References (KEEP)
**Scientific purpose:** Bibliography.
**Current location:** Lines 635-669.
**Action:** KEEP.

---

## E. Sections Requiring Author Approval

| Section | Reason | Type of Change |
|---------|--------|----------------|
| §2 Related work | Adding Kautish et al. (2026) comparison | Scientific content |
| §4 Results | Adding feature-block ablation table | Scientific content (presentation only) |
| §11 Conclusion | Adding future work reference | Scientific content (minor) |
| §12 Data and code availability | Filling author placeholders | Administrative |
| §1 Title | Resolving "Ranking" vs "Ordering" wording | Administrative |

---

## F. Sections That Should Remain Unchanged

| Section | Reason |
|---------|--------|
| §1 Introduction | Logical flow, clear contributions, honest scope disclaimers |
| §3 Methods | Complete methodology, clear component separation |
| §5 Training-draw analysis | Comprehensive draw dependence analysis |
| §6 Finite-shot analysis | Honest reporting of negative findings |
| §7 Robustness | Comprehensive secondary analyses |
| §8 Discussion | Well-structured interpretive questions |
| §9 Limitations | Comprehensive and honest |
| §10 Reproducibility | Complete reproducibility documentation |
| §13 References | Complete 30-entry bibliography |

---

## G. Priority of Changes

| Priority | Change | Section | Effort |
|----------|--------|---------|--------|
| CRITICAL | Fill author placeholders (§12) | §12 | Low (author action) |
| CRITICAL | Resolve "Ranking" vs "Ordering" title wording | §1 | Low (author action) |
| HIGH | Add Kautish et al. (2026) comparison | §2 | Medium (author action) |
| HIGH | Add feature-block ablation table | §4 | Low (presentation only) |
| MEDIUM | Add paper-organization paragraph | §1 | Low (editorial) |
| MEDIUM | Add notation table | §3 | Medium (editorial) |
| LOW | Add conclusion future work reference | §11 | Low (editorial) |
| LOW | Add computational cost estimates | §10 | Medium (may require new data) |

---

**End of recommended outline. No actions performed; all recommendations are for author consideration.**