# QGD-Delta — Stage 4.4 Structure Audit

**Project root:** `C:\AristotleProjects\drug000_full\output-final_aristotle\`
**Authoritative manuscript:** `QGD_Delta_Manuscript/01_FINAL_MANUSCRIPT.md`
**Audit type:** READ-ONLY structural and journal-neutral editorial audit
**Date:** 2026-11-15

---

## A. Title

| Aspect | Assessment | Evidence | Location |
|--------|-----------|----------|----------|
| Scientific accuracy | Accurate | Title describes QGD-Δ (quantum graph-dynamics Δ-learning) for certified isomer energy ordering | Line 2 |
| Clarity | Clear but dense | 14 words, two-part title with subtitle | Line 2 |
| Specificity | Specific | Names the method (QGD-Δ), the task (certified isomer energy ordering), and the approach (matched-control empirical evaluation) | Line 2 |
| Length | Moderate | 14 words; acceptable for computational chemistry | Line 2 |
| Represents actual contribution | Yes | The manuscript studies QGD-Δ as a matched-control empirical evaluation | Lines 37-93 |
| Overstates novelty | No | Title does not claim novelty or advantage; subtitle says "matched-control empirical evaluation" | Line 2 |
| QGD-Δ introduced appropriately | Yes | Term appears in title and is defined in Abstract line 15 | Lines 2, 15 |
| Working title conflict | UNRESOLVED | Line 6-8: "Ranking" vs "Ordering" wording not reconciled; authors must choose | Lines 6-8 |

**Editorial recommendation:** The title is appropriate and does not overstate claims. The "Ranking" vs "Ordering" wording conflict (lines 6-8) requires author decision before submission.

---

## B. Abstract

| Criterion | Assessment | Evidence | Location |
|-----------|-----------|----------|----------|
| Scientific background | Present | Hybrid quantum-classical screening context | Lines 12-14 |
| Research problem | Present | Energy ordering of two isomers; quantum interaction component attribution | Lines 13-15 |
| Existing limitation | Present | Expensive reference calculation needed for all molecules | Lines 12-13 |
| Research objective | Present | Whether quantum-derived representation improves certification | Lines 13-15 |
| Methodology | Present | QGD-Δ feature map, kernel Δ-model, split-conformal certification | Lines 15-20 |
| Dataset/design | Present | QM9, 181 formula groups, 1,534 pairs, GFN2-xTB → G4(MP2) | Lines 20-21 |
| Main quantitative findings | Present | B0 287/2 vs QGD-Δ 352/0, +65 [39,92], p = 4.39×10⁻⁶ | Lines 21-23 |
| Statistical/certification findings | Present | Exact sign-flip test, Holm-adjusted p, graph coverage | Lines 22-23 |
| Quantum attribution | Present | "Gain was not attributable to the quantum component" | Lines 23-24 |
| Classical baselines | Present | WL 523, fingerprint 505, GB 615 | Lines 25-26 |
| Training variability | Present | 257.5 ± 40.3 vs 382.9 ± 25.8 | Lines 27-28 |
| Finite-shot findings | Present | Fell below B0 in all three setups; B3LYP/TZP reversal | Lines 29-30 |
| Conclusion | Present | No evidence of quantum-specific contribution; classical baselines better | Lines 30-32 |
| Numerical agreement with Results | Verified | All numbers match §4 Results exactly | Cross-check §4.1-4.3 |
| Unsupported superiority claims | None | Explicitly states classical baselines certified more pairs | Lines 25-32 |
| Quantum advantage claimed | No | Explicitly disclaimed | Lines 30-32 |
| Limitations represented | Honest | Single draw, finite-shot failure, level dependence | Lines 27-30 |
| Standalone understandable | Yes | Self-contained, no external references needed | Lines 10-35 |

**Editorial recommendation:** Abstract is strong, balanced, and accurately reflects the Results section. No unsupported claims detected.

---

## C. Keywords

| Keyword | Supported by Manuscript? | Relevance |
|---------|-------------------------|-----------|
| quantum machine learning | Yes | Core method | Line 34 |
| matched classical control | Yes | Central contribution | Line 34 |
| Δ-learning | Yes | Core method | Line 34 |
| split conformal prediction | Yes | Certification layer | Line 34 |
| isomer energy ordering | Yes | Target task | Line 34 |
| selective escalation | Yes | Decision context | Line 35 |

**Editorial recommendation:** All six keywords are appropriate and supported by the manuscript content. No additional keywords needed.

---

## D. Introduction

| Element | Present? | Quality | Location |
|---------|----------|---------|----------|
| Broad scientific background | Yes | Molecular screening, electronic-structure methods | Lines 39-41 |
| Importance of target problem | Yes | Expensive reference calculations vs low-cost approximations | Lines 39-45 |
| Specific molecular/computational challenge | Yes | Isomer energy ordering, GFN2-xTB error vs gaps | Lines 43-45 |
| Existing classical methods | Yes | Split conformal prediction, Δ-learning | Lines 47-56 |
| Limitations of existing methods | Yes | Errors same order as gaps; need attribution | Lines 43-45, 66-71 |
| Quantum computing/QML motivation | Yes | Graph-dynamics feature maps | Lines 58-64 |
| Relevant previous research | Yes | Citations [1]-[11] | Lines 43-71 |
| Precisely defined research gap | Yes | Two falsifiable parts stated | Lines 73-78 |
| Research objective | Yes | Improve certification + attribute to quantum component | Lines 73-78 |
| Main contributions | Yes | Four numbered contributions | Lines 80-90 |
| Scope and limitations | Yes | "No claim of quantum advantage, hardware, or superiority" | Lines 92-93 |
| Paper organization paragraph | Missing | No paragraph outlining section structure | N/A |

**Logical flow assessment:**
1. ✅ Broad background → molecular screening decisions
2. ✅ Importance → expensive reference calculations
3. ✅ Specific challenge → isomer energy gaps vs GFN2-xTB error
4. ✅ Existing methods → conformal prediction, Δ-learning
5. ✅ Limitations → errors same order as gaps
6. ✅ QML motivation → graph-dynamics feature maps
7. ✅ Previous research → citations [1]-[11]
8. ✅ Research gap → two falsifiable attribution questions
9. ✅ Research objective → improve + attribute
10. ✅ Contributions → four numbered items
11. ✅ Scope → no quantum advantage/hardware/superiority claims
12. ❌ Paper-organization paragraph → MISSING

**Repetitive background:** The "Necessity of matched classical controls" paragraph (lines 66-71) overlaps with Related Work positioning (lines 119-125). Both discuss classical emulation of quantum models and the need for controls.

**Editorial recommendation:**
1. Add a brief paper-organization paragraph at end of Introduction (standard in computational chemistry journals).
2. Consider merging the "Necessity of matched classical controls" paragraph with Related Work positioning to reduce redundancy.

---

## E. Related Work

**Structure:** Separate section (§2, lines 95-126). Not integrated into Introduction.

**Thematic organization:** Thematically organized into four paragraphs:
1. Δ-learning and reference data (lines 97-101)
2. Uncertainty quantification and conformal prediction (lines 103-108)
3. Graph-dynamics quantum feature maps (lines 110-118)
4. Positioning (lines 119-125)

**Coverage assessment:**

| Category | Covered? | Citations | Assessment |
|----------|----------|-----------|------------|
| Classical molecular Δ-learning | Yes | [6], [12] | Ramakrishnan 2015 (Δ-learning definition), Ramakrishnan 2014 (QM9) |
| Semiempirical molecular methods | Yes | [1], [13], [14], [15] | GFN2-xTB, G4(MP2), MultiXC-QM9 |
| Molecular graph learning | Yes | [26] | Weisfeiler-Lehman graph kernels |
| Quantum kernels | Yes | [7], [8], [9], [10], [21,22] | Henry 2021, Albrecht 2023, Huang 2021, Thanasilp 2024, Schuld 2019, Havlíček 2019 |
| Quantum graph representations | Yes | [7], [8], [19], [20] | Henry 2021, Albrecht 2023, Djellabi 2025, Beaulieu 2024 |
| Quantum computing for molecular prediction | Yes | [8], [20] | Neutral-atom processor, reservoir computing |
| Conformal prediction | Yes | [2], [3,4,5], [18] | Vovk 2005, Papadopoulos 2002, Lei 2018, Angelopoulos 2023, Dunn 2023 |
| Statistical uncertainty/certification | Yes | [16,17], [29], [30] | Hirschfeld 2020, Pernot 2022, Clopper 1934, Holm 1979 |
| Directly related quantum Δ-learning | Yes | [23] | Kautish 2026 |

**Kautish et al. (2026) comparison:**
- Cited at line 117 as reference [23]
- Described as "quantum-kernel Δ-learning correction of a semiempirical method"
- Manuscript does NOT provide a detailed comparison of methods (representation, architecture, target, evaluation, guarantees)
- The manuscript's Positioning paragraph (lines 119-125) states the contribution is limited to evaluation design, not the feature map or learner
- **Gap:** No explicit comparison table or paragraph contrasting QGD-Δ's graph-dynamics approach vs Kautish's quantum-kernel approach on specific dimensions (feature map, learner, certification, controls)

**Similarities/differences not explicitly detailed:**
- QGD-Δ uses graph-dynamics Hamiltonian evolution; Kautish uses quantum kernel (representation difference)
- QGD-Δ targets isomer ordering (GFN2-xTB → G4(MP2)); Kautish targets reaction barriers (PM7 correction) (target difference)
- QGD-Δ includes split-conformal certification; Kautish's certification approach not compared (certification difference)
- QGD-Δ includes matched mean-field and interaction-off controls; Kautish's controls not compared (controls difference)

**Editorial recommendation:**
1. Add a brief comparative paragraph or table contrasting QGD-Δ with Kautish et al. (2026) on representation, target, certification, and controls — this is the most directly related prior work.
2. The positioning paragraph (lines 119-125) is strong but could be strengthened with explicit dimensional comparison.

---

## F. Methodology / Materials and Methods

| Element | Status | Adequacy | Location |
|---------|--------|----------|----------|
| Dataset description | PRESENT AND ADEQUATE | QM9, MultiXC-QM9, G4(MP2), 133,055 molecules | §3.1 (lines 139-148) |
| Data sources and provenance | PRESENT AND ADEQUATE | Figshare DOIs, join on QM9 index | §3.1, §3.3, §12 |
| Molecular preprocessing | PRESENT BUT INSUFFICIENTLY DESCRIBED | RDKit SMILES, stereo-aware, stereo-agnostic correction noted | §3.1, §3.2 |
| Molecular graph construction | PRESENT AND ADEQUATE | Heavy-atom graph, bond weights by order | §3.2 (lines 150-156) |
| Molecular feature representation | PRESENT AND ADEQUATE | 144 features, 8 times, 3 blocks | §3.5-3.7 (lines 178-204) |
| Quantum graph-dynamics formulation | PRESENT AND ADEQUATE | Hamiltonian H(x), detuning, parameters | §3.5-3.6 (lines 178-195) |
| Hamiltonian specification | PRESENT AND ADEQUATE | Full equation with all parameters | §3.6 (line 189) |
| Quantum feature-map construction | PRESENT AND ADEQUATE | 18 features × 8 times = 144 | §3.7 (lines 197-204) |
| Quantum measurement | PRESENT AND ADEQUATE | Z-basis readout, Born distribution | §3.5, §3.7 |
| Delta-learning formulation | PRESENT AND ADEQUATE | KRR of bond-corrected error | §3.8 (lines 206-212) |
| Kernel construction | PRESENT AND ADEQUATE | RBF, γ formula, grid | §3.8, §3.13 |
| Classical baselines | PRESENT AND ADEQUATE | B0, WL, fingerprint, gradient boosting | §3.10 (lines 232-245) |
| Training procedure | PRESENT AND ADEQUATE | 8,000 subsample, seed 20260929 | §3.8, §3.13 |
| Train/cal/test splitting | PRESENT AND ADEQUATE | Formula-level, seed 20260928 | §3.12 (lines 266-273) |
| Hyperparameter selection | PRESENT AND ADEQUATE | MSE-CV, grid, Stage 2 extended grid | §3.13 (lines 275-289) |
| Conformal certification | PRESENT AND ADEQUATE | B0, graph-maximum, α=0.05 | §3.11 (lines 247-264) |
| Statistical testing | PRESENT AND ADEQUATE | Sign-flip, Holm, bootstrap | §3.14 (lines 291-318) |
| Computational environment | PRESENT | Python 3.11.14, package versions | §10 (lines 601-615) |
| Software versions | PRESENT | Pinned versions listed | §10 (lines 607-608) |
| Reproducibility details | PRESENT AND ADEQUATE | Evidence registry, deep re-executions | §10 (lines 601-615) |

**Symbol definition order:**
- ✅ H(x) defined at line 189 (§3.6) before use in §3.5 (line 180) — actually §3.5 references H implicitly; equation at 189 comes after
- ⚠️ d_ref,e defined at line 131 (§3) before Hamiltonian equation at 189 — acceptable as problem formulation
- ⚠️ δ_u parameters defined inline at line 191; no separate notation list

**Distinction between components:**
- ✅ Classical preprocessing (RDKit graph, bond weights) clearly separated in §3.2
- ✅ Quantum representation (Hamiltonian, simulation, features) clearly separated in §3.5-3.7
- ✅ Classical learning (KRR) clearly separated in §3.8
- ✅ Statistical certification (B0, conformal) clearly separated in §3.11

**Reproducibility:** A researcher can reproduce the complete workflow from the methodology section, given access to the reproducibility package and data. The methodology references stored result files and scripts.

**Editorial recommendation:**
1. Add a notation table or list defining all symbols (d_ref,e, d̂_e, ε_e, σ_e, R_G, q̂, b_e, ĉ, g, θ̂, ψ_e) — currently scattered across §3.
2. The stereochemistry note at lines 143-146 is important and correctly placed.

---

## G. Experimental Design

| Element | Assessment | Evidence | Location |
|---------|-----------|----------|----------|
| Dataset selection | Present | QM9 inner-joined with G4(MP2), 133,055 molecules | §3.1 |
| Inclusion/exclusion criteria | Present | Formulas with ≥5 molecules, ≤10 anchors, stereo-aware | §3.1 |
| Target variables | Present | Atomisation energy error, GFN2-xTB → G4(MP2) | §3.4 |
| Baseline selection | Present | B0, WL, fingerprint, gradient boosting + controls | §3.10 |
| Fair comparison conditions | Partially | Gradient boosting uses 4.3× more data (disclosed asymmetry) | §3.10, §4.3 |
| Data leakage prevention | Present | Formula-level split, no molecule in multiple partitions | §3.12 |
| Calibration procedure | Present | Graph-maximum split-conformal, α=0.05 | §3.11 |
| Hyperparameter tuning | Present | MSE-CV, frozen and extended grids | §3.13 |
| Evaluation metrics | Present | Certified pairs, incorrect certificates, coverage, MAE | §4 |
| Repeated runs/seeds | Present | Seeds 20260928, 20260929, Stage 2 seeds | §3.12-3.13 |
| Statistical significance | Present | Exact sign-flip, Holm, bootstrap | §3.14 |
| Computational cost | Partially | Not explicitly quantified | Not found |

**Missing controls/potential confounders:**
1. Gradient boosting uses ~4.3× more training data (34,610 vs 8,000) — disclosed but not remediated (§3.10, §4.3)
2. Fingerprint kernel under-covers on this split (0.906 < 0.95) — disclosed (§4.3)
3. Classical baselines not re-run over 20 Stage-2 training draws — disclosed (§4.3)
4. Test split used by earlier project stages — disclosed (§3.12, §9)

**Editorial recommendation:**
1. The experimental design is sound and limitations are transparently disclosed. No missing controls that invalidate the study.
2. Consider adding a brief "computational cost" paragraph to §10 or §3.13.

---

## H. Results

| Result Category | Present? | Supporting Table/Figure | Units/Metrics | Narrative matches data? |
|-----------------|----------|------------------------|---------------|------------------------|
| Dataset summary | Yes | Table 1 | Counts, seeds | Yes |
| Main predictive results | Yes | Table 2, Figure 3 | Certified pairs, wrong certificates, coverage, MAE, bound | Yes |
| Baseline comparison | Yes | Table 3, Figure 3 | All models vs QGD-Δ | Yes |
| Quantum vs classical | Yes | Table 3, Figure 3 | MF 358 vs QGD-Δ 352 | Yes |
| Ablation studies | Yes | §4.4 (text only) | PN/EL/BO block counts | Yes (no inferential test, disclosed) |
| Sensitivity/robustness | Yes | Table 6, §7 | Secondary levels, re-splits, bootstrap | Yes |
| Uncertainty estimation | Yes | CIs throughout | Bootstrap CI, exact p-values | Yes |
| Statistical testing | Yes | §3.14, Tables 2-3 | Sign-flip, Holm, bootstrap | Yes |
| Certification performance | Yes | Table 2 | 287 vs 352, coverage 0.934 vs 0.961 | Yes |
| Failure cases/negative findings | Yes | §4.2, §4.3, §6 | U0 > QGD-Δ, classical baselines better, finite-shot failure | Yes |

**Results not mixed with speculation:** Results section (§4) reports findings; interpretation deferred to §8 Discussion. Appropriate separation.

**Editorial recommendation:**
1. Feature-block ablations (§4.4, line 408) are reported in text only, not in a table. Consider adding to Table 6 Panel B or as a supplementary table for completeness.

---

## I. Discussion

| Discussion Element | Present? | Quality | Location |
|-------------------|----------|---------|----------|
| What results mean | Yes | Pipeline improvement, no quantum attribution | §8.1 (line 516) |
| Why results occurred | Yes | Mean-field correlation r=0.85, controls matched/exceeded | §8.3 (line 526) |
| Comparison with prior studies | Implicit | Kautish 2026 cited in Related Work, not discussed here | §2 |
| Objectives achieved | Yes | Partially (pipeline improvement yes, quantum attribution no) | §8.1-8.2 |
| Quantum component contribution | Yes | Not supported | §8.2-8.3 |
| Classical component contribution | Yes | Classical baselines certified more | §8.4 (line 534) |
| Statistical certification establishes | Yes | Graph-level guarantee, coverage rates | §3.11, §8 |
| Experiments do not establish | Yes | Explicitly listed | §8.2 (line 521) |
| Implications | Yes | Evaluation template, negative attribution is main finding | §8.7 (line 553) |
| Limitations | Yes | 13 limitations in §9 | §9 |

**Discussion does not merely repeat Results:** The Discussion synthesizes findings into 8 questions, providing interpretation beyond restatement.

**Unsupported explanations:** None detected. All claims are qualified.

**Editorial recommendation:**
1. Consider briefly referencing Kautish et al. (2026) in Discussion §8 to contextualize the quantum Δ-learning contribution relative to the most directly related prior work.

---

## J. Limitations

| Limitation | Author-acknowledged? | Supported by project? | Location |
|-------------|---------------------|----------------------|----------|
| Single frozen draw | Yes | §5, Table 4 | §9.1 (line 568) |
| Selection-rule dependence | Yes | §5, Table 4 | §9.2 (line 570) |
| Calibration variance | Yes | Table 4b | §9.3 (line 573) |
| No quantum-specific attribution | Yes | §4.2, Table 3 | §9.4 (line 575) |
| Classical baselines stronger | Yes | §4.3, Table 3 | §9.5 (line 577) |
| Secondary-level reversal | Yes | §7.1, Table 6 | §9.6 (line 580) |
| Reference dependence | Yes | §3.3 | §9.7 (line 581) |
| Dataset scope (9 heavy atoms) | Yes | §3.1, §7.4 | §9.8 (line 583) |
| Simulation only, fixed feature map | Yes | §3.5, §7.4 | §9.9 (line 585) |
| Finite shots | Yes | §6 | §9.10 (line 588) |
| Protocol verification | Yes | §3.14 | §9.11 (line 590) |
| Conditional inference/test reuse | Yes | §3.14 | §9.12 (line 592) |
| Historical values | Yes | §3.14, §6 | §9.13 (line 595) |

**Reviewer-identified concerns not in author list:** None identified that are not already covered.

**Editorial recommendation:** Limitations section is comprehensive and honest. All 13 limitations are supported by the project evidence.

---

## K. Conclusion

| Criterion | Assessment | Evidence | Location |
|-----------|-----------|----------|----------|
| Answers research objective | Yes | Pipeline improvement yes, quantum attribution no | Line 619 |
| Summarizes demonstrated findings | Yes | 352 vs 287, no incorrect certificate | Lines 619-620 |
| Reflects actual results | Yes | All numbers match Results | Lines 619-625 |
| No new experimental claims | Yes | No new claims | Lines 619-625 |
| No unsupported quantum advantage | Yes | Explicitly disclaimed | Lines 619-622 |
| Precise contribution | Yes | Evaluation template, matched controls | Lines 623-625 |
| Acknowledges limitations | Yes | Training draw, selection rule, level, finite-shot, classical baselines | Lines 621-622 |
| Realistic future directions | Implied | §8.8 discusses required experiment | §8.8 |

**Editorial recommendation:** Conclusion is well-balanced and accurately reflects the manuscript's findings without overstatement.

---

## L. Declarations and End Matter

| Element | Status | Location | Notes |
|---------|--------|----------|-------|
| Data availability | PRESENT | §12 (lines 627-633) | Figshare DOIs, reproducibility package |
| Code availability | PRESENT | §12 (line 632) | "Complete analysis code are in the reproducibility package" |
| Supplementary information | OUTLINE ONLY | §Supplementary (lines 886-900) | S1-S10 listed, S2/S4/S8 no dedicated document |
| Author contributions | MISSING | Not present | Required by most journals |
| Funding | MISSING | Not present | Journal-dependent |
| Conflict of interest | MISSING | Not present | Journal-dependent |
| Acknowledgements | MISSING | Not present | Journal-dependent |
| Ethics statement | NOT APPLICABLE | N/A | Computational study, no human/animal subjects |
| Software licence | MISSING | Not chosen | Line 632, line 632 of §12 |

**Editorial recommendation:**
1. Author contributions, funding, conflict of interest, and acknowledgements are journal-dependent but should be prepared before submission.
2. Software licence needs to be chosen (noted as placeholder in §12 and CITATION.cff).

---

## Final Structural Assessment

The manuscript follows a logical, journal-neutral structure:
- Introduction → Related Work → Methods → Results → Training-draw analysis → Finite-shot analysis → Robustness → Discussion → Limitations → Reproducibility → Conclusion → Data availability → References

This is scientifically coherent. Concepts are introduced before use. Results precede Discussion. Limitations are clearly separated.

**Overall classification:** Structure is acceptable with minor recommended additions (paper-organization paragraph, notation table, Kautish comparison, feature-block ablation table).
