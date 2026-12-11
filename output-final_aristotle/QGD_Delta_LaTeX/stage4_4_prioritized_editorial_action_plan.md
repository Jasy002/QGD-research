# QGD-Delta — Stage 4.4 Prioritized Editorial Action Plan

**Project root:** `C:\AristotleProjects\drug000_full\output-final_aristotle\`
**Authoritative manuscript:** `QGD_Delta_Manuscript/01_FINAL_MANUSCRIPT.md`
**Audit type:** READ-ONLY editorial audit
**Date:** 2026-11-15

---

## Critical Priority Issues

These issues could undermine scientific interpretation, reproducibility, or reviewer confidence if not addressed before submission.

### CRITICAL-1: Author Placeholders Unfilled

| Element | Location | Current Value | Required Action |
|---------|----------|---------------|-----------------|
| Author names | Line 4 | [Author Name(s)] | Replace with confirmed author names |
| Affiliations | Line 4 | [Affiliation(s)] | Replace with confirmed affiliations |
| Corresponding author e-mail | Line 4 | [e-mail address] | Replace with confirmed e-mail |
| Repository URL / archive DOI | Line 633 (§12) | [Repository URL / archive DOI to be added.] | Replace with confirmed URL/DOI |
| Software licence | Not chosen | Not stated in manuscript | Choose licence (CITATION.cff says "LicenseRef-To-Be-Chosen-By-Authors") |

**Impact:** Without these, the manuscript cannot be submitted. These are administrative, not scientific.

**Type:** Administrative / Declarations

---

### CRITICAL-2: Title Wording Unresolved

| Element | Location | Current Value | Required Action |
|---------|----------|---------------|-----------------|
| Working title wording | Lines 6-8 | "Ordering" (manuscript) vs "Ranking" (historical draft) | Authors must reconcile and choose wording |

**Impact:** Title inconsistency could cause confusion during submission and indexing.

**Type:** Administrative / Title

---

## High Priority Issues

These issues affect logical flow, research gap clarity, methodology clarity, related-work comparison, or interpretation.

### HIGH-1: Missing Paper-Organization Paragraph

| Element | Location | Current State | Required Action |
|---------|----------|---------------|-----------------|
| Paper-organization paragraph | End of §1 (line 93) | Absent | Add 1-2 sentences outlining section structure |

**Impact:** Readers (and reviewers) may appreciate a roadmap. Common in computational chemistry journals.

**Type:** Editorial correction

---

### HIGH-2: Kautish et al. (2026) Not Dimensionally Compared

| Element | Location | Current State | Required Action |
|---------|----------|---------------|-----------------|
| Kautish et al. (2026) comparison | §2 line 117 | Cited but not dimensionally compared | Add brief comparison on representation, target, certification, controls |

**Impact:** Kautish et al. is the most directly related prior work (quantum-kernel Δ-learning). A explicit comparison strengthens the positioning argument.

**Type:** Scientific content change (addition only, no existing content modified)

**Author approval required:** Yes

---

### HIGH-3: Feature-Block Ablations in Text Only

| Element | Location | Current State | Required Action |
|---------|----------|---------------|-----------------|
| Feature-block ablation results | §4.4 line 408 | Text only (PN/EL/BO counts) | Consider adding as small table |

**Impact:** Text-only results are less citable and harder to verify at a glance.

**Type:** Presentation change (no scientific content change)

**Author approval required:** Yes (minor)

---

### HIGH-4: Equation Numbering Absent

| Element | Location | Current State | Required Action |
|---------|----------|---------------|-----------------|
| Equation numbering | §3 (lines 131-257) | Equations not numbered | Consider adding numbers for key equations |

**Impact:** Without equation numbers, precise cross-referencing (e.g., "Equation 1") is not possible. Some journals require numbered equations.

**Type:** Formatting change

---

## Medium Priority Issues

These are editorial improvements, heading consistency, transitions, redundancy, and stylistic refinement.

### MEDIUM-1: Redundancy Between Introduction and Related Work

| Element | Location | Current State | Required Action |
|---------|----------|---------------|-----------------|
| "Necessity of matched classical controls" | §1 lines 66-71 | Overlaps with Related Work positioning §2 lines 119-125 | Consider cross-referencing or merging |

**Impact:** Same three references ([9], [10], [11]) and same argument appear in both sections.

**Type:** Editorial correction

---

### MEDIUM-2: Abrupt Transition from Research Question to Contributions

| Element | Location | Current State | Required Action |
|---------|----------|---------------|-----------------|
| Transition §1 | Lines 78-80 | Research question ends at line 78; contributions begin at line 80 with no connecting sentence | Add 1 sentence bridging question to contributions |

**Impact:** Minor flow issue.

**Type:** Editorial correction

---

### MEDIUM-3: Notation Table Absent

| Element | Location | Current State | Required Action |
|---------|----------|---------------|-----------------|
| Symbol definitions | §3 (lines 129-264) | Symbols defined inline where used | Consider adding notation table |

**Impact:** Symbols (d_ref,e, d̂_e, ε_e, σ_e, R_G, q̂, b_e, ĉ, g, θ̂, ψ_e) are scattered across §3. A table would improve readability.

**Type:** Editorial correction

---

### MEDIUM-4: Computational Cost Not Reported

| Element | Location | Current State | Required Action |
|---------|----------|---------------|-----------------|
| Runtime/memory/energy estimates | Not present | No computational cost data in manuscript | Consider adding to §10 or §3.13 |

**Impact:** Reproducibility and resource planning would benefit from cost estimates.

**Type:** Scientific content addition (may require new measurements)

---

### MEDIUM-5: Conclusion Lacks Future Work Reference

| Element | Location | Current State | Required Action |
|---------|----------|---------------|-----------------|
| Conclusion future work | §11 lines 617-625 | Future experiment requirements discussed in §8.8 but not referenced in conclusion | Consider adding 1 sentence |

**Impact:** Minor. §8.8 already covers future work comprehensively.

**Type:** Editorial correction

---

## Low Priority Issues

These are minor stylistic refinements.

### LOW-1: Figure/Table Placement at End of Manuscript

| Element | Location | Current State | Required Action |
|---------|----------|---------------|-----------------|
| Figures | Lines 842-884 | Placed at end, after Tables | Individual journals may require different placement |
| Tables | Lines 671-838 | Placed at end, before Figures | Individual journals may require different placement |

**Impact:** Journal-dependent. Not a scientific issue.

**Type:** Journal-specific formatting

---

### LOW-2: Citation Keys Not Visible in Markdown

| Element | Location | Current State | Required Action |
|---------|----------|---------------|-----------------|
| Citation keys | §1-§13 | Numeric [1]-[30] in Markdown; keys [@key] in LaTeX template | LaTeX build resolves correctly |

**Impact:** None. This is expected behavior for Pandoc → LaTeX conversion.

**Type:** No action needed

---

## C. Action Plan Summary by Category

### Purely Editorial Corrections (No Scientific Content Change)

| # | Action | Section | Priority | Author Approval? |
|---|--------|---------|----------|-----------------|
| E-1 | Add paper-organization paragraph | §1 | MEDIUM | No |
| E-2 | Add bridging sentence (research question → contributions) | §1 | MEDIUM | No |
| E-3 | Cross-reference or merge matched-controls redundancy | §1 vs §2 | MEDIUM | No |
| E-4 | Add notation table | §3 | MEDIUM | No |
| E-5 | Add equation numbers | §3 | MEDIUM | No |
| E-6 | Add conclusion future work reference | §11 | LOW | Yes (minor) |

### Structural Changes (Reordering, Merging, Splitting)

| # | Action | Section | Priority | Author Approval? |
|---|--------|---------|----------|-----------------|
| S-1 | None required | — | — | — |

The current structure is scientifically coherent. No structural changes recommended.

### Scientific Content Changes (New Content, No Existing Content Modified)

| # | Action | Section | Priority | Author Approval? |
|---|--------|---------|----------|-----------------|
| SC-1 | Add Kautish et al. (2026) dimensional comparison | §2 | HIGH | Yes |
| SC-2 | Add feature-block ablation table | §4 | HIGH | Yes |
| SC-3 | Add computational cost estimates | §10 | MEDIUM | May require new data |

### Additional Experiments or Evidence Required

| # | Action | Section | Priority | Status |
|---|--------|---------|----------|--------|
| EX-1 | None identified | — | — | All experiments reported; limitations honestly disclosed |

### Journal-Specific Changes (Must Wait Until Journal Selection)

| # | Action | Section | Priority |
|---|--------|---------|----------|
| JS-1 | Figure/table placement (end of manuscript vs. inline) | §Figures, §Tables | LOW |
| JS-2 | Equation numbering style | §3 | MEDIUM |
| JS-3 | Author contributions statement | End matter | HIGH (journal-dependent) |
| JS-4 | Funding statement | End matter | HIGH (journal-dependent) |
| JS-5 | Conflict of interest statement | End matter | HIGH (journal-dependent) |
| JS-6 | Acknowledgements | End matter | LOW (journal-dependent) |

---

## D. Sections Requiring Author Approval

| Section | Reason | Type of Change | Priority |
|---------|--------|----------------|----------|
| §1 Title | Resolve "Ranking" vs "Ordering" wording | Administrative | CRITICAL |
| §1 Introduction | Paper-organization paragraph, bridging sentence | Editorial | MEDIUM |
| §2 Related work | Kautish et al. (2026) comparison | Scientific content | HIGH |
| §4 Results | Feature-block ablation table | Presentation | HIGH |
| §11 Conclusion | Future work reference | Editorial (minor) | LOW |
| §12 Data and code availability | Fill author placeholders, repository URL/DOI | Administrative | CRITICAL |
| End matter | Author contributions, funding, conflict of interest, acknowledgements | Administrative | HIGH (journal-dependent) |
| Software licence | Choose licence | Administrative | CRITICAL |

---

## E. Sections That Should Remain Unchanged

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

## F. Recommended Order of Operations

1. **Week 1:** Author fills §12 placeholders, resolves title wording (§1), chooses software licence.
2. **Week 1-2:** Author adds Kautish et al. (2026) comparison (§2), feature-block ablation table (§4).
3. **Week 2:** Editorial corrections (paper-organization paragraph, bridging sentence, notation table).
4. **Week 2-3:** Journal selection; prepare end matter (author contributions, funding, conflict of interest, acknowledgements).
5. **Week 3:** Format figures/tables/equations per journal requirements; build LaTeX package.

---

**End of action plan. No actions performed; all recommendations are for author consideration.**