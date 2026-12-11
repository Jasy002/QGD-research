# MANUSCRIPT_VERSION_COMPARISON

**Date:** 2026-11-04  
**Scope:** Read-only content comparison. No manuscripts modified.  
**Files compared (all confirmed existing):**

| Label | Path | Last Write | Size |
|---|---|---|---|
| **A_ORIGINAL** | `C:\AristotleProjects\drug000_full\output-final_aristotle\QGD_Delta_Manuscript\02_FINAL_MANUSCRIPT.docx` | 10/4/2026 1:24:20 AM | 966,336 bytes |
| **B_QGD_Delta_Final** | `C:\AristotleProjects\drug000_full\output-final_aristotle\QGD_Delta_Final\02_FINAL_MANUSCRIPT.docx` | 10/20/2026 11:14:40 PM | 839,368 bytes |
| **C_FINAL_VERIFIED** | `C:\tmp\qgd_delta_authenticated_package\FINAL_VERIFIED_MANUSCRIPT\QGD_DELTA_FINAL_VERIFIED.docx` | 10/23/2026 3:35:39 AM | 44,609 bytes |
| **D_SUBMISSION_CANDIDATE** | `C:\tmp\qgd_delta_authenticated_package\FINAL_VERIFIED_MANUSCRIPT\QGD_DELTA_FINAL_SUBMISSION_CANDIDATE.docx` | 10/23/2026 3:49:40 AM | 45,351 bytes |

**No git history available.** No `.git` directory found in any inspected location. Comparisons based on extracted paragraph text, headings, tables, and bibliographies only. Equations not separately extractable (embedded in paragraph text). Figures/captions not separately extractable as objects (embedded in paragraph/table text).

---

## 1. STRUCTURAL OVERVIEW

| Metric | A_ORIGINAL | B_QGD_Delta_Final | C_FINAL_VERIFIED | D_SUBMISSION_CANDIDATE |
|---|---|---|---|---|
| Paragraphs | 242 | 189 | 70 | 64 |
| Numbered section headings | 104 | 83 | 29 | 29 |
| Tables | 12 | 8 | 6 | 6 |
| Bibliography entries | ~77 | ~67 (incl. non-reference entries) | ~2 (placeholders) | ~2 (placeholders) |
| Author confirmations section | No | No | Yes | Yes |

**No file is a superset of another.** A_ORIGINAL and B_QGD_Delta_Final each contain content absent from the other. C and D are minimal verified/submission-candidate shells with placeholder references and author confirmations — they are not complete scientific manuscripts.

---

## 2. SECTION HEADING COMPARISON

### Headings present in ALL four files:
- None identified as a complete common set beyond trivial matches.

### Headings present in A_ORIGINAL and B_QGD_Delta_Final but NOT in C or D:
| Heading | A | B | C | D |
|---|---|---|---|---|
| `1. Introduction` | No | Yes | No | No |
| `1. Problem formulation` | No | Yes | No | No |
| `2. Related work` | Yes | No | Yes | Yes |
| `3. Methods` | Yes | No | Yes | Yes |
| `3. Results` | Yes | No | No | No |
| `4. Discussion` | Yes | Yes | No | No |
| `4. Results` | Yes | No | No | No |
| `7. Results` | No | Yes | No | No |
| `8. Discussion` | Yes | Yes | No | No |
| `9. Limitations` | Yes | Yes | No | No |

### Headings unique to C_FINAL_VERIFIED and D_SUBMISSION_CANDIDATE:
- `2. Author contribution roles (all 13 contribution items require author confirmation...)`
- `3. Competing interests (...)`
- `4. Funding and acknowledgements (...)`
- `4. Primary certification results`
- `5. Matched classical controls`
- `5. Quantum disclaimer: PRESERVED verbatim (...)`
- `6. Data availability statement (...)`
- `7. Approximate levels and baseline comparisons`
- `7. Reference list verification (...)`
- `8. Stratum-wise certification results`
- `9. Claim-evidence map and qualifications`

**C and D are author-confirmation shells**, not complete scientific manuscripts. Their headings focus on metadata that needs author confirmation before submission.

### Headings unique to B_QGD_Delta_Final:
- `1. Introduction`
- `1. Problem formulation`
- `4. Related work`
- `6. Methods`
- `7. Results`
- `9. Finite shots`

### Headings unique to A_ORIGINAL:
- `4. Results`
- `5. Training-draw analysis`
- `6. Finite-shot analysis`
- `7. Robustness and secondary analyses`
- `2. Selection-rule dependence and grid edges` (subsection)

---

## 3. PARAGRAPH TEXT — UNIQUE CONTENT PER FILE

### A_ORIGINAL — Unique paragraphs (180 paragraphs not found in any other file)

**Scientific content unique to A_ORIGINAL:**
- `"Setup C — each Stage-2 training draw's exact-feature model deployed on shot-estimated features"` — finite-shot setup C details
- `"1. Original (frozen) evaluation. One training subsample (seed 20260929), frozen grid, MSE-CV selection: QGD-Δ 352, MF 358 (Section 4)."`
- `"1. Single frozen draw. The headline numbers come from one training subsample and one split..."`
- `"What does the study establish? In the frozen evaluation, adding the QGD-Δ correction..."`
- `"Calibration variance. Resampling the 143 calibration graphs produced at least as much variance..."`
- `"13. Historical values. The conference-abstract draft's p = 0.0005..."` — historical values note
- `"2. Selection-rule dependence and grid edges. The decision-aligned result is a pipeline-selection effect..."`
- `"3. Stage 2, validation-loss selection (primary). Over 20 pre-specified draws..."` — detailed Stage-2 results
- `"4. Stage 2, decision-aligned selection (secondary). QGD-Δ certified 382.9 ± 25.8..."` — decision-aligned results
- `"5. What does training variability imply? The frozen count of 352 was favourable..."`
- `"6. What does finite-shot behaviour imply? All three finite-shot setups fell below B0 at 1,000 shots..."`
- `"8. What experiment would be required to establish a quantum-specific benefit more convincingly?..."` — future work
- `"What does it not establish? It does not establish a quantum-specific contribution..."` — limitations
- `"Table 11: Claim | Status | Evidence | Qualification"` — claim qualification table (11 columns x 4 rows)

**A_ORIGINAL has unique scientific content** (detailed Results, Methods, Discussion, finite-shot analysis, robustness analysis) not present in B_QGD_Delta_Final, C, or D.

### B_QGD_Delta_Final — Unique paragraphs (183 paragraphs not found in any other file)

**Scientific content unique to B_QGD_Delta_Final:**
- `"1. Single frozen draw. The headline numbers come from one training subsample and one split; under validation-loss selection only 5 of 20 repeated draws exceeded B0."` (slightly different wording from A)
- `"1. bond-corrected low-cost gap d̂⁰_e = [AE_level(i) − AE_level(k)] − ĉᵀ[z(i) − z(k)];"` — equation
- `"1. a decision-level evaluation of a quantum-derived graph-dynamics representation inside an unchanged split-conformal certification procedure..."` — problem formulation
- `"2. Selection-rule dependence and grid edges. The decision-aligned result is a pipeline-selection effect, not a quantum-specific improvement. The frozen QGD-Δ and MF selections lay on the lower bandwidth edge of the frozen grid..."` (different wording from A)
- `"3. No quantum-specific attribution. MF, interaction-off and descriptor controls matched or exceeded QGD-Δ; equivalence with MF was not established."`
- `"4. Classical baselines. Stronger classical learners certified more pairs..."`
- `"4. Reference dependence. Correctness is defined relative to the electronic G4(MP2) reference..."`
- `"6. Reference dependence. Correctness is defined relative to the electronic G4(MP2) reference; orderings relative to experiment..."`
- `"7. Reference dependence. Correctness is defined relative to the electronic G4(MP2) reference; orderings relative to experiment..."`
- `"7. Simulation only. All quantum features were computed by exact classical simulation of at most 9 qubits..."`
- `"8. Simulation only; fixed feature map..."`
- `"9. Finite shots. Performance fell below B0 at 1,000 shots in both setups."`

**B_QGD_Delta_Final has unique scientific content** (cleaner Abstract/Introduction/Problem formulation, different wording of key passages) not present in A_ORIGINAL.

### C_FINAL_VERIFIED — Unique paragraphs (5 paragraphs not found elsewhere)

- `"1. Gorham, P. et al. (2019). Measuring sample quality with kernels. Proceedings of Machine Learning Research."` — placeholder reference
- `"2. Barber, R. F. et al. (2012). The Bayesian Lasso..."` — placeholder reference (truncated)
- `"In hybrid quantum-classical screening, an expensive reference calculation is needed only for molecules where a downstream decision requires it..."` — condensed abstract
- `"QGD-\Delta certified 65 more pairs than B0 in the frozen evaluation (352 vs 287)..."` — summary
- `"The mean-field baseline certified 358 pairs, yielding Q1 - MF = -6 (exact p = 0.62)..."` — summary

**C has minimal scientific content** — mostly placeholder references and condensed summaries. It is not a complete manuscript.

### D_SUBMISSION_CANDIDATE — Unique paragraphs (59 paragraphs not found elsewhere)

- Author confirmation placeholders: `"1. Author names, affiliations, and order on the title page (placeholders [Author Name(s)], [Affiliation(s)], [e-mail address] must be replaced with confirmed names and affiliations)."`
- `"1. Introduction"`
- `"10. Discussion"`
- `"11. Conclusion"`
- `"2. Related work"`
- `"2. a matched classical control - a mean-field approximation..."`
- `"3. Competing interests..."`
- Reference entries with different formatting: `"1. Ramakrishnan R., Dral P., Rupp M., von Lilienfeld O. "Big Data Meets Quantum Chemistry Approximations." *Journal of Chemical Theory and Computation*, 2015. DOI: 10.1007/b106715. Cited for: \Delta-l..."` — different DOI format and citation style

**D is also a submission-candidate shell** with author confirmations and placeholder references.

---

## 4. TABLE COMPARISON

### A_ORIGINAL — 12 tables:
| Table | Rows x Cols | First row header |
|---|---|---|
| 0 | 15 x 2 | Item | Setting |
| 1 | 3 x 7 | Model | Certified pairs (of 1,534) | Wrong certificates | Graph coverage [95% CP] | Median bound | Test molecules still needing G4(MP2) | Pair-residual MAE |
| 2 | 10 x 8 | Model | Training molecules | Certified | Wrong | Graph coverage | Model − QGD-Δ | 95% CI | Holm p |
| 3 | 17 x 7 | Representation | Selection criterion | Certificates mean ± SD (20 draws) | Range | Draws above B0 | Mean graph coverage | Coverage gate |
| 4 | 5 x 4 | Diagnostic (Stage-2 protocol §8) | Quantity | QGD-Δ value [95% CI] | Reading |
| 5 | 4 x 8 | Setup | Protocol | Shots per time point | Seeded realisations | Certificates mean ± SD | Range | Wrong certificates | Realisations below B0 |
| 6 | 5 x 10 | Model | Selection criterion | Shots per time point | Training draws | Noiseless mean | Certificates mean ± SD | Range | Wrong certificates | Mean graph coverage | Draws below B0 |
| 7 | 5 x 8 | Approximate level | B0 | QGD-Δ | Mean-field | QGD-Δ − B0 [95% CI] | Holm p (exact) | Holm p (10⁴ MC, historical procedure) | QGD-Δ − MF [95% CI] |
| 8 | 8 x 5 | Analysis | Result | Note | | |
| 9 | 7 x 7 | Training molecules n | Selection | QGD-Δ mean (SD) | Mean-field mean (SD) | C11 mean (SD) | Q − MF [95% CI] | Q − C11 [95% CI] |
| 10 | 6 x 7 | Stratum (formula elements) | TEST pairs | Mean certificates Q/MF/C11/C11⊕Q | Q − MF [95% CI] | Q − C11 | C11⊕Q − C11 | Supported regime |
| 11 | 8 x 4 | Claim | Status | Evidence | Qualification |

### B_QGD_Delta_Final — 8 tables:
| Table | Rows x Cols | First row header |
|---|---|---|
| 0 | 15 x 2 | Item | Setting |
| 1 | 3 x 7 | Model | Certified pairs (of 1,534) | Wrong certificates | Graph coverage [95% CP] | Median bound | Test molecules still needing G4(MP2) | Pair-residual MAE |
| 2 | 10 x 8 | Model | Training molecules | Certified | Wrong | Graph coverage | Model − QGD-Δ | 95% CI | Holm p |
| 3 | 17 x 7 | Representation | Selection criterion | Certificates mean ± SD (20 draws) | Range | Draws above B0 | Mean graph coverage | Coverage gate |
| 4 | 4 x 8 | Setup | Protocol | Shots per time point | Seeded realisations | Certificates mean ± SD | Range | Wrong certificates | Realisations below B0 |
| 5 | 5 x 8 | Approximate level | B0 | QGD-Δ | Mean-field | QGD-Δ − B0 [95% CI] | Holm p (exact) | Holm p (10⁴ MC) | QGD-Δ − MF [95% CI] |
| 6 | 8 x 5 | Analysis | Result | Note | | |
| 7 | 8 x 4 | Claim | Status | Evidence | Qualification |

**A_ORIGINAL has Tables 8, 9, 10 that B_QGD_Delta_Final lacks** (approximately 7 rows x 5 cols, 7 rows x 7 cols, 6 rows x 7 cols). These contain additional analysis detail (stratum-wise results, training molecules analysis) not in B.

**B_QGD_Delta_Final Table 4 (4 rows x 8 cols) differs from A_ORIGINAL Table 4 (5 rows x 4 cols)** — different table structure/content.

**C_FINAL_VERIFIED and D_SUBMISSION_CANDIDATE — 6 tables each:**
Both have 6 tables with similar structure but different content:
- Table 0: 3 rows x 7 cols (Test molecules still needing G4(MP2) differs: 2,429 vs 2,749)
- Table 1: 6 rows x 8 cols
- Table 2: 5 rows x 8 cols
- Table 3: 6 rows x 8 cols
- Table 4: 7 rows x 7 cols
- Table 5: 9 rows x 4 cols

**C and D tables are nearly identical** to each other, with minor formatting differences (e.g., `$Delta$` vs `Δ`, `QGD-\Delta` vs `QGD-Δ`).

---

## 5. BIBLIOGRAPHY COMPARISON

### A_ORIGINAL — ~77 entries
Numbered 1-30 plus additional entries. Contains:
- 1. Bannwarth C., Ehlert S., Grimme S. GFN2-xTB...
- 2. Vovk V., Gammerman A., Shafer G. Algorithmic Learning in a Random World...
- 4. Lei J., G'Sell M., Rinaldo A., Tibshirani R., Wasserman L. Distribution-Free Predictive Inference...
- 5. Angelopoulos A., Bates S. Conformal Prediction...
- 6. Ramakrishnan R., Dral P., Rupp M., von Lilienfeld O. Big Data Meets Quantum Chemistry...
- 7. Henry L., Thabet S., Dalyac C., Henriet L. Quantum evolution kernel...
- 9. Hirschfeld L., Swanson K., Yang K., Barzilay R., Coley C. Uncertainty Quantification...
- 12. Papadopoulos H., Proedrou K., Vovk V., Gammerman A. Inductive Confidence Machines...
- 13. Narayanan B., Redfern P., Assary R., Curtiss L. Accurate quantum chemical energies...
- 14. Curtiss L., Redfern P., Raghavachari K. Gaussian-4 theory...
- 15. Nandi S., Vegge T., Bhowmik A. MultiXC-QM9...
- 16. Henry L., Thabet S., Dalyac C., Henriet L. Quantum evolution kernel (duplicate topic)
- 17. Pernot P. The long road to calibrated prediction uncertainty...
- 18. Dunn R., Wasserman L., Ramdas A. Distribution-Free Prediction Sets...
- 19. Djellabi M., Hecker M., Acheche S. Attributed-graphs kernel...
- 20. Beaulieu D., Kornjaca M., Krunic Z., Stivaktakis M., Ehmer T., Wang S. et al. Robust Quantum Reservoir Computing...
- 21. Schuld M., Killoran N. Quantum Machine Learning in Feature Hilbert Spaces...
- 22. Havlíček V., Córcoles A., Temme K., Harrow A., Kandala A., Chow J. et al. Supervised learning...
- 23. Kautish A., Sivakumar A., Prasad V. Quantum kernel-based delta learning...
- 24. Karton A., Martin J. Explicitly correlated benchmark calculations...
- 25. Karton A., Martin J. Explicitly correlated Wn theory...
- 26. Shervashidze N., Schweitzer P., van Leeuwen E., Mehlhorn K., Borgwardt K. Weisfeiler-Lehman Graph Kernels...
- 27. Rogers D., Hahn M. Extended-Connectivity Fingerprints...
- 28. Pedregosa F., Varoquaux G., Gramfort A., Michel V., Thirion B., Grisel O. et al. Scikit-learn...
- 29. Clopper C., Pearson E. The use of confidence or fiducial limits...
- 30. Holm S. A simple sequentially rejective multiple test procedure...

### B_QGD_Delta_Final — ~67 entries (including non-reference entries like "14. Supplementary Information (outline)")
Different numbering and content:
- 1. Ramakrishnan R., Dral P., Rupp M., von Lilienfeld O. Big Data Meets Quantum Chemistry...
- 2. Bowles J., Ahmed S., Schuld M. Better than classical?...
- 3. Huang H., Broughton M., Mohseni M., Babbush R., Boixo S., Neven H. et al. Power of data...
- 4. Ramakrishnan R., Dral P., Rupp M., von Lilienfeld O. Quantum chemistry structures and properties...
- 5. Narayanan B., Redfern P., Assary R., Curtiss L. Accurate quantum chemical energies...
- 11. Vovk V., Gammerman A., Shafer G. Algorithmic Learning in a Random World...
- 13. Lei J., G'Sell M., Rinaldo A., Tibshirani R., Wasserman L. Distribution-Free Predictive Inference...
- 14. Angelopoulos A., Bates S. Conformal Prediction...
- 16. Henry L., Thabet S., Dalyac C., Henriet L. Quantum evolution kernel...
- 17. Albrecht B., Dalyac C., Leclerc L., Ortiz-Gutiérrez L., Thabet S., D'Arcangelo M. et al. Quantum feature maps...
- 18. Djellabi M., Hecker M., Acheche S. Attributed-graphs kernel...
- 19. Beaulieu D., Kornjaca M., Krunic Z., Stivaktakis M., Ehmer T., Wang S. et al. Robust Quantum Reservoir Computing...
- 20. Schuld M., Killoran N. Quantum Machine Learning in Feature Hilbert Spaces...
- 22. Thanasilp S., Wang S., Cerezo M., Holmes Z. Exponential concentration in quantum kernel methods...
- 23. Kautish A., Sivakumar A., Prasad V. Quantum kernel-based delta learning...
- 24. Shervashidze N., Schweitzer P., van Leeuwen E., Mehlhorn K., Borgwardt K. Weisfeiler-Lehman Graph Kernels...
- 25. Rogers D., Hahn M. Extended-Connectivity Fingerprints...
- 26. Pedregosa F., Varoquaux G., Gramfort A., Michel V., Thirion B., Grisel O. et al. Scikit-learn...
- 27. Clopper C., Pearson E. The use of confidence or fiducial limits...
- 28. Karton A., Martin J. Explicitly correlated benchmark calculations...
- 29. Karton A., Martin J. Explicitly correlated Wn theory...
- 30. Holm S. A simple sequentially rejective multiple test procedure...

**Key differences between A and B bibliographies:**
- Different numbering (same reference appears at different numbers)
- B adds: Bowles (ref 2), Huang (ref 3), Thanasilp (ref 22), Shervashidze (ref 24)
- A adds: Vovk (ref 2), Angelopoulos (ref 5), Narayanan (ref 13), Dunn (ref 18), Karton (refs 24, 25), Shervashidze (ref 26), Rogers (ref 27)
- Holm (ref 30) appears in both but with different surrounding entries

### C_FINAL_VERIFIED — ~2 placeholder entries + author confirmations
- 1. Gorham, P. et al. (2019). Measuring sample quality with kernels...
- 2. Barber, R. F. et al. (2012). The Bayesian Lasso... (truncated)
- Followed by "Author Confirmations Required" section

### D_SUBMISSION_CANDIDATE — ~2 placeholder entries + author confirmations
- 1. Ramakrishnan R., Dral P., Rupp M., von Lilienfeld O. "Big Data Meets Quantum Chemistry Approximations." *Journal of Chemical Theory and Computation*, 2015. DOI: 10.1007/b106715...
- Followed by "Author Confirmations Required" section

**C and D have placeholder/incomplete bibliographies** — they are not complete reference lists.

---

## 6. AUTHOR CONFIRMATIONS / DECLARATIONS

| Declaration type | A | B | C | D |
|---|---|---|---|---|
| Author names/affiliations confirmation | No | No | Yes | Yes |
| Author contribution roles confirmation | No | No | Yes | Yes |
| Competing interests | No | No | Yes | Yes |
| Funding and acknowledgements | No | No | Yes | Yes |
| Data availability statement | No | No | Yes | Yes |
| Quantum disclaimer (preserved verbatim) | No | No | Yes | Yes |
| Reference list verification requirement | No | No | Yes | Yes |

**C and D contain author confirmation sections** that A and B lack. These are submission-readiness declarations, not scientific content.

---

## 7. UNIQUE SCIENTIFIC CONTENT SUMMARY

### Content in A_ORIGINAL but NOT in any other file:
- Detailed Results section (Section 4) with specific numbers: "QGD-Δ 352, MF 358"
- Training-draw analysis (Section 5) with 7 post-hoc redraws detail
- Finite-shot analysis (Section 6) with shot-specific rates
- Robustness and secondary analyses (Section 7)
- Claim qualification table (Table 11: Claim | Status | Evidence | Qualification)
- Specific robustness claims about strata and selection rules
- "What does it not establish?" limitations passage

### Content in B_QGD_Delta_Final but NOT in any other file:
- Abstract (Section 2)
- Problem formulation (Section 1)
- Cleaner Introduction structure
- Bond-corrected low-cost gap equation: `d̂⁰_e = [AE_level(i) − AE_level(k)] − ĉᵀ[z(i) − z(k)]`
- "No quantum-specific attribution" discussion passage
- "What experiment would be required..." future-work passage (different wording)
- Simulation-only discussion passages

### Content in C/D but NOT in A/B:
- Author confirmation placeholders
- Quantum disclaimer (PRESERVED verbatim)
- Reference list verification requirement
- Data availability statement with DOI/URL placeholder

**Conclusion: Neither A_ORIGINAL nor B_QGD_Delta_Final contains all of the other's scientific content.** Each has unique scientific passages. C and D are minimal shells with author confirmations and placeholder references — they are not complete scientific manuscripts and do not contain the full scientific content of A or B.

---

## 8. FILE-SPECIFIC EVIDENCE SUMMARY

### A_ORIGINAL
- **Completeness:** Most complete scientific content (Results, Methods, Discussion, finite-shot, robustness sections)
- **Bibliography:** ~77 entries but numbered inconsistently with some non-sequential content
- **Tables:** 12 tables including stratum-wise analysis (Tables 8-10 not in B)
- **Missing:** Abstract section, clean problem formulation, author confirmations
- **Classification:** Content-rich but disorganized; mixes reference entries with section headers in bibliography area

### B_QGD_Delta_Final
- **Completeness:** Clean structure (Abstract, Introduction, Problem formulation, Methods, Results, Discussion) but fewer tables (8 vs 12) and different bibliography numbering
- **Missing:** Some detailed results from A (stratum-wise Tables 8-10, some training-draw detail)
- **Classification:** Better organized but missing some scientific detail present in A

### C_FINAL_VERIFIED
- **Completeness:** Minimal — placeholder references, condensed summary paragraphs, author confirmations
- **Classification:** Not a complete scientific manuscript; author-confirmation shell

### D_SUBMISSION_CANDIDATE
- **Completeness:** Minimal — placeholder references, author confirmations, slightly different reference formatting
- **Classification:** Not a complete scientific manuscript; submission-candidate shell

---

## 9. CANNOT BE RELIABLY COMPARED AUTOMATICALLY

The following cannot be reliably compared from DOCX text extraction alone:
- **Equations** — embedded in paragraph text; LaTeX/OMML structure not separately extractable
- **Figures** — figure objects and images not extractable as structured data
- **Figure captions** — embedded in paragraph text; cannot verify caption-to-figure mapping
- **Formatting differences** (bold, italics, font sizes, colors)
- **Headers/footers** — not reliably extracted by python-docx
- **Page layout, columns, margins**
- **Track changes / revision history** — not available in these files
- **Embedded objects** (equations as images, etc.)

---

## 10. FINAL ASSESSMENT

**No single file can be declared the final manuscript based on this comparison alone.**

- **A_ORIGINAL** has the most scientific content (detailed results, robustness analysis, more tables) but lacks an Abstract and clean structure, and its bibliography area mixes section headers with references.
- **B_QGD_Delta_Final** has better structure (Abstract, Introduction, Problem formulation) and cleaner bibliography numbering but is missing some scientific detail present in A (Tables 8-10, some results discussion).
- **C_FINAL_VERIFIED** and **D_SUBMISSION_CANDIDATE** are author-confirmation shells with placeholder references — they are NOT complete scientific manuscripts.

**No file is a superset of another.** A and B each contain unique scientific content absent from the other. A true final manuscript would need to combine the structural clarity of B with the scientific depth of A.

**Report saved to:** `C:\AristotleProjects\drug000_full\output-final_aristotle\MANUSCRIPT_VERSION_COMPARISON.md`
