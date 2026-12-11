# QGD-Delta — Stage 4.4 Introduction and Related Work Audit

**Project root:** `C:\AristotleProjects\drug000_full\output-final_aristotle\`
**Authoritative manuscript:** `QGD_Delta_Manuscript/01_FINAL_MANUSCRIPT.md`
**Audit type:** READ-ONLY editorial audit
**Date:** 2026-11-15

---

## A. Introduction Audit (§1, Lines 37-93)

### Logical Flow Assessment

| Step | Element | Present? | Lines | Quality |
|------|---------|----------|-------|---------|
| 1 | Broad scientific background | Yes | 39-41 | Molecular screening decisions; expensive reference calculations |
| 2 | Importance of target problem | Yes | 39-41 | High-accuracy methods too expensive for uniform library screening |
| 3 | Specific molecular/computational challenge | Yes | 43-45 | GFN2-xTB errors same order as isomer energy gaps |
| 4 | Existing classical methods | Yes | 47-56 | Split conformal prediction, Δ-learning |
| 5 | Limitations of existing methods | Yes | 43-45 | Low-cost errors can be same order as gaps |
| 6 | Quantum computing/QML motivation | Yes | 58-64 | Graph-dynamics feature maps proposed as molecular representations |
| 7 | Relevant previous research | Yes | 43-71 | Citations [1]-[11] cover all relevant areas |
| 8 | Precisely defined research gap | Yes | 73-78 | Two falsifiable parts explicitly stated |
| 9 | Research objective | Yes | 73-78 | Improve certification + attribute to quantum component |
| 10 | Main contributions | Yes | 80-90 | Four numbered contributions |
| 11 | Scope and limitations | Yes | 92-93 | Explicitly disclaims quantum advantage, hardware, superiority |
| 12 | Paper-organization paragraph | Missing | N/A | No paragraph outlining section structure |

### Repetitive Background

**Issue 1:** Overlap between Introduction §1 and Related Work §2.

| Introduction Passage | Related Work Passage | Similarity |
|---------------------|---------------------|------------|
| Lines 66-71: "Necessity of matched classical controls" — classical learners can emulate quantum models [9], quantum kernel concentration [10], systematic benchmark [11] | Lines 110-118: "Graph-dynamics quantum feature maps" — same citations [9], [10], [11] | High redundancy |

**Impact:** Medium. The same three references ([9], [10], [11]) and the same argument (need for matched controls) appear in both sections.

**Recommendation:** Merge the "Necessity of matched classical controls" content into Related Work positioning, or cross-reference rather than repeat.

### Abrupt Transitions

**Issue 2:** Transition from "Research question" (lines 73-78) to "Contributions" (lines 80-90) is abrupt — no connecting sentence.

**Recommendation:** Add one sentence bridging the research question to the four contributions (e.g., "To address these questions, this paper makes the following contributions:").

### Unsupported Statements

None detected. All claims are appropriately qualified.

### Missing Logical Links

None detected beyond the missing paper-organization paragraph.

### Reader Comprehension Check

| Question | Answerable? | Evidence |
|----------|-------------|----------|
| What problem is addressed? | Yes | Isomer energy ordering with expensive reference calculations (lines 39-45) |
| Why does it matter? | Yes | Screening decisions require reliable comparisons (lines 39-41) |
| What has been done? | Yes | Conformal prediction, Δ-learning, QML representations cited (lines 47-71) |
| What remains unresolved? | Yes | Quantum attribution gap, two falsifiable questions (lines 73-78) |
| What does this manuscript contribute? | Yes | Four numbered contributions (lines 80-90) |
| What is not being claimed? | Yes | No quantum advantage, hardware, or superiority (lines 92-93) |

---

## B. Related Work Audit (§2, Lines 95-126)

### Section Structure

| Aspect | Assessment | Evidence |
|--------|-----------|----------|
| Separate section | Yes | Lines 95-126 |
| Thematic organization | Yes | Four thematic paragraphs |
| Not mere listing | Yes | Each paragraph synthesizes multiple citations |

### Thematic Paragraphs

| Paragraph | Topic | Citations | Lines |
|-----------|-------|-----------|-------|
| 1 | Δ-learning and reference data | [6], [12], [13], [14], [1], [15] | 97-101 |
| 2 | Uncertainty quantification and conformal prediction | [16,17], [2], [3,4,5], [18] | 103-108 |
| 3 | Graph-dynamics quantum feature maps | [7], [8], [19], [20], [21,22], [9], [10], [11], [23] | 110-118 |
| 4 | Positioning | None new (synthesis) | 119-125 |

### Kautish et al. (2026) — Directly Related Prior Work

**Citation:** Reference [23], line 117: "A quantum-kernel Δ-learning correction of a semiempirical method has also been reported [23]."

**Bibliographic details:**
- Kautish A., Sivakumar A., Prasad V.
- "Quantum kernel-based delta (Δ)-learning for correcting a semiempirical method in the prediction of reaction barrier heights"
- The Journal of Chemical Physics 165, 034110 (2026)
- DOI: 10.1063/5.0336022
- Verification: METADATA VERIFIED (claim NOT full-text verified)

**Comparison dimensions (NOT addressed in manuscript):**

| Dimension | QGD-Δ (this manuscript) | Kautish et al. (2026) | Manuscript comparison? |
|-----------|------------------------|----------------------|------------------------|
| Feature representation | Graph-dynamics Hamiltonian evolution + measurement statistics (144 features) | Quantum kernel | No explicit comparison |
| Learning architecture | Kernel ridge Δ-model | Quantum kernel Δ-model | No explicit comparison |
| Prediction target | GFN2-xTB error vs G4(MP2) reference | Semiempirical (PM7) reaction barrier correction | Not explicitly contrasted |
| Certification | Split-conformal (B0), graph-level guarantee | Not described in citation | Not compared |
| Controls | Mean-field, interaction-off, C11, shuffled-label, random-feature | Not described | Not compared |
| Evaluation metric | Certified pairs, incorrect certificates, coverage | Not described | Not compared |

**Manuscript's own positioning (lines 119-125):**
> "QGD-Δ combines known components: a graph-dynamics feature map of the kind above, a classical kernel ridge Δ-model and an existing conformal certification layer. The contribution claimed here is limited to the evaluation design — the decision-level endpoint, the matched mean-field and interaction-off controls passed through an identical pipeline, and the separation of pipeline improvement from quantum attribution — and not to the feature map, the learner or the certification procedure."

**Assessment:** The positioning is appropriate and appropriately modest. The manuscript explicitly disclaims novelty in the feature map, learner, or certification procedure — focusing on evaluation design. This is scientifically honest.

**Gap:** No explicit comparison table or paragraph contrasting QGD-Δ with Kautish et al. (2026) on the dimensions listed above. The manuscript states Kautish's work exists but does not dimensionally compare.

**Recommendation:** Add a brief comparative sentence or small table in Related Work §2 contrasting QGD-Δ with Kautish et al. (2026) on representation, target, certification, and controls. This is the most directly related prior work and deserves explicit comparison.

### Citation Appropriateness

| Citation | Claim Supported? | Verification Level | Notes |
|----------|-----------------|-------------------|-------|
| [1] bannwarth2019 | GFN2-xTB definition | METADATA VERIFIED | Appropriate |
| [2] vovk2005 | Conformal prediction monograph | METADATA VERIFIED | Appropriate |
| [3] papadopoulos2002 | Inductive conformal regression | METADATA VERIFIED | Appropriate |
| [4] lei2018 | Split conformal coverage | FULL-TEXT (keyword) | Appropriate |
| [5] angelopoulos2023 | Conformal tutorial, quantile | FULL-TEXT (keyword) | Appropriate |
| [6] ramakrishnan2015 | Δ-learning definition | FULL-TEXT (keyword) | Appropriate |
| [7] henry2021qek | Graph-dynamics feature maps | FULL-TEXT (keyword) | Appropriate |
| [8] albrecht2023 | Neutral-atom graph features | FULL-TEXT (keyword) | Appropriate |
| [9] huang2021power | Classical emulation of quantum models | FULL-TEXT (keyword) | Appropriate |
| [10] thanasilp2024 | Quantum kernel concentration | FULL-TEXT (keyword) | Appropriate |
| [11] bowles2024 | Classical baselines not outperformed | FULL-TEXT (keyword) | Appropriate |
| [12] ramakrishnan2014 | QM9 dataset | FULL-TEXT (keyword) | Appropriate |
| [13] narayanan2019chemsci | G4(MP2) energies | METADATA VERIFIED | Appropriate |
| [14] curtiss2007g4mp2 | G4(MP2) definition | METADATA VERIFIED | Appropriate |
| [15] nandi2023 | MultiXC-QM9 dataset | FULL-TEXT (keyword) | Appropriate |
| [16] hirschfeld2020 | UQ for molecular properties | FULL-TEXT (keyword) | Appropriate |
| [17] pernot2022 | Calibrated uncertainty | FULL-TEXT (keyword) | Appropriate |
| [18] dunn2023 | Grouped conformal prediction | METADATA VERIFIED | Appropriate |
| [19] rydbergattr2025 | Local detunings | FULL-TEXT (keyword) | Appropriate |
| [20] qrc2024 | Quantum reservoir computing | FULL-TEXT (keyword) | Appropriate |
| [21] schuld2019 | Quantum states as feature maps | FULL-TEXT (keyword) | Appropriate |
| [22] havlicek2019 | Quantum-enhanced feature spaces | FULL-TEXT (keyword) | Appropriate |
| [23] kautish2026 | Quantum-kernel Δ-learning | METADATA VERIFIED | Appropriate but under-compared |

### Citation Stacking

No excessive citation stacking detected. Citations are appropriately placed at sentence level.

### Unsupported Generalizations

None detected. All claims are appropriately scoped.

### First-Mention of Key Concepts

| Concept | First Introduced | Location | Cited? |
|---------|-----------------|----------|--------|
| QGD-Δ | Abstract line 15 | Yes | — |
| Graph-dynamics feature map | §1 line 58 | Yes | [7,8] |
| Split-conformal certification | §1 line 50 | Yes | [2,3,4,5] |
| Δ-learning | §1 line 54 | Yes | [6] |
| Matched classical controls | §1 line 66 | Yes | [9],[10],[11] |

---

## Summary

**Strengths:**
1. Logical flow from background → methods → gap → objective → contributions → scope
2. Two falsifiable research questions explicitly stated
3. Four numbered contributions clearly enumerated
4. Honest scope disclaimers (no quantum advantage, hardware, superiority claims)
5. Related Work thematically organized, not just a list
6. Appropriate and modest positioning statement

**Weaknesses:**
1. Missing paper-organization paragraph at end of Introduction
2. Redundancy between Introduction "matched controls" paragraph and Related Work positioning
3. Abrupt transition from research question to contributions
4. Kautish et al. (2026) cited but not dimensionally compared (most directly related prior work)
5. No explicit comparison table for quantum Δ-learning prior work

**Overall:** Introduction and Related Work are scientifically sound. Improvements are editorial, not substantive.