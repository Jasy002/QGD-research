# MANUSCRIPT_MERGE_PLAN

**Date:** 2026-11-04  
**Scope:** Planning only. No manuscript files edited, merged, overwritten, or renamed.  
**Source files:**  
- **A** = `C:\AristotleProjects\drug000_full\output-final_aristotle\QGD_Delta_Manuscript\02_FINAL_MANUSCRIPT.docx`  
- **B** = `C:\AristotleProjects\drug000_full\output-final_aristotle\QGD_Delta_Final\02_FINAL_MANUSCRIPT.docx`  

**Objective:** Design a scientifically careful integration plan using B's structure while preserving all valid, relevant scientific content from A.

---

## 1. UNIQUE-TO-A SECTIONS AND PARAGRAPHS TO CONSIDER FOR INTEGRATION

Each entry identifies source file, section/table identifier, proposed destination in B, and reason.

| Source | Section / Identifier | Content Summary | Proposed Destination in B | Reason |
|---|---|---|---|---|
| A | Section 4 "Results" | Primary certification results section with heading "4. Results" | New Section 5 (after B's Section 4 "Related work") or merge into B's Section 7 "Results" | A's Results section contains primary results narrative not present under that heading in B |
| A | Section 5 "Training-draw analysis" | Seven post-hoc redraws: QGD-Δ certified 352, 335, 272, 233, 136, 257, 252; MF certified 358, 319, 316, 328, 376, 366, 200 | New subsection in B Section 7 "Results" | Training-draw variability detail absent from B |
| A | Section 6 "Finite-shot analysis" | Finite-shot results: QGD-Δ 242.9 ± 26.0 (setup A), incorrect rates 15.1% setup B, 12.2–30.2% setup C | New subsection in B Section 9 "Finite shots" | Complements B's "9. Finite shots" heading with quantitative data |
| A | Section 7 "Robustness and secondary analyses" | Robustness results and secondary analyses | New subsection in B Section 7 "Results" or Section 8 "Discussion" | Robustness analysis absent from B |
| A | "13. Historical values..." paragraph | Historical values note: conference-abstract draft p = 0.0005, finite-shot value 246 not regenerable | B Section 9 "Finite shots" or Discussion | Provides context for historical p-value discrepancy |
| A | "2. Selection-rule dependence and grid edges" subsection | Pipeline-selection effect discussion: frozen QGD-Δ and MF on lower bandwidth edge | B Section 8 "Discussion" | Selection-rule effect relevant to Discussion |
| A | "8. What experiment would be required..." paragraph | Future work / stronger evidence requirements | B Section 8 "Discussion" | Strengthens limitations discussion |
| A | Table 8 (8 rows x 5 cols) | Analysis | Result | Note table | B Section 7 or 8 | Additional analysis summary table |
| A | Table 9 (7 rows x 7 cols) | Training molecules n | Selection | QGD-Δ mean (SD) | Mean-field mean (SD) | C11 mean (SD) | Q − MF [95% CI] | Q − C11 [95% CI] | B Section 7 "Results" | Training-molecules analysis not in B |
| A | Table 10 (6 rows x 7 cols) | Stratum (formula elements) | TEST pairs | Mean certificates Q/MF/C11/C11⊕Q | Q − MF [95% CI] | Q − C11 | C11⊕Q − C11 | Supported regime | B Section 7 "Results" | Stratum-wise certification results not in B |
| A | Table 11 (8 rows x 4 cols) | Claim | Status | Evidence | Qualification | B Section 8 "Discussion" or new "Limitations" | Claim-evidence qualification not in B |

### Unique paragraphs in A (detailed list for manual review):

1. **"Setup C — each Stage-2 training draw's exact-feature model deployed on shot-estimated features"** → B Section 9 "Finite shots"
2. **"1. Original (frozen) evaluation. One training subsample (seed 20260929), frozen grid, MSE-CV selection: QGD-Δ 352, MF 358"** → B Section 7 "Results"
3. **"1. Single frozen draw. The headline numbers come from one training subsample and one split..."** → B Section 7 "Results"
4. **"What does the study establish? In the frozen evaluation, adding the QGD-Δ correction..."** → B Section 8 "Discussion"
5. **"Calibration variance. Resampling the 143 calibration graphs produced at least as much variance..."** → B Section 7 "Results"
6. **"13. Historical values. The conference-abstract draft's p = 0.0005..."** → B Section 9 "Finite shots"
7. **"3. Stage 2, validation-loss selection (primary). Over 20 pre-specified draws..."** → B Section 7 "Results"
8. **"4. Stage 2, decision-aligned selection (secondary). QGD-Δ certified 382.9 ± 25.8..."** → B Section 7 "Results"
9. **"5. What does training variability imply? The frozen count of 352 was favourable..."** → B Section 7 "Results"
10. **"6. What does finite-shot behaviour imply? All three finite-shot setups fell below B0 at 1,000 shots..."** → B Section 9 "Finite shots"
11. **"8. What experiment would be required to establish a quantum-specific benefit more convincingly?..."** → B Section 8 "Discussion"
12. **"What does it not establish? It does not establish a quantum-specific contribution..."** → B Section 8 "Discussion"

---

## 2. UNIQUE-TO-B SECTIONS AND PARAGRAPHS TO RETAIN

These define B's structure and should form the skeleton of the merged manuscript.

| Section | Content Summary | Action |
|---|---|---|
| B Section 2 "Abstract" | Abstract of the manuscript | RETAIN as primary abstract |
| B Section 1 "Introduction" | Introduction narrative | RETAIN |
| B Section 1 "Problem formulation" | Problem formulation narrative | RETAIN |
| B Section 4 "Related work" | Related work narrative | RETAIN |
| B Section 6 "Methods" | Methods narrative | RETAIN |
| B Section 7 "Results" | Results heading and narrative | RETAIN as skeleton; add A's detailed content |
| B Section 8 "Discussion" | Discussion heading | RETAIN; add A's discussion content |
| B Section 9 "Finite shots" | Finite shots heading | RETAIN; add A's quantitative finite-shot data |
| B Tables 0–7 | Existing tables | RETAIN; cross-check against A's Tables 1–7 for consistency |
| B Bibliography refs 1–30 | Clean sequential numbering | RETAIN numbering skeleton; reconcile content differences (Section 6 below) |

---

## 3. TABLES 8–10 FROM A: INTEGRATION PLAN

| Table | Source (A) | Rows x Cols | First Row Headers | Proposed Destination in B | Integration Notes |
|---|---|---|---|---|---|
| Table 8 | A | 8 x 5 | Analysis | Result | Note | | | B Section 8 "Discussion" or Section 7 "Results" | Summary of analysis results; cross-check against B Table 4 (4 x 8) for overlap |
| Table 9 | A | 7 x 7 | Training molecules n | Selection | QGD-Δ mean (SD) | Mean-field mean (SD) | C11 mean (SD) | Q − MF [95% CI] | Q − C11 [95% CI] | B Section 7 "Results" | New table; training-molecules analysis absent from B |
| Table 10 | A | 6 x 7 | Stratum (formula elements) | TEST pairs | Mean certificates Q/MF/C11/C11⊕Q | Q − MF [95% CI] | Q − C11 | C11⊕Q − C11 | Supported regime | B Section 7 "Results" | New stratum-wise table; absent from B |

**Table numbering:** B currently has Tables 0–7. A's Tables 8–10 would become B's Tables 8–10 in the merged document, maintaining sequential numbering. Verify no conflict with B's existing Table numbering convention (B uses 0-indexed in extraction; actual DOCX numbering must be confirmed manually).

---

## 4. DIFFERENCES IN EXPERIMENTAL RESULTS, NUMERICAL VALUES, STATISTICAL CLAIMS, AND TERMINOLOGY REQUIRING RECONCILIATION

| Item | A (QGD_Delta_Manuscript) | B (QGD_Delta_Final) | Reconciliation Required? | Notes |
|---|---|---|---|---|
| Frozen evaluation QGD-Δ count | 352 | 352 | NO | Both agree on frozen count |
| Frozen evaluation MF count | 358 | Not explicitly stated in B headings | YES | A states MF 358; B does not state this number in extracted headings |
| Frozen evaluation B0 count | 287 | 287 | NO | Both agree |
| Primary result (QGD-Δ − B0) | +65 certificates | +65 certificates | NO | Both agree |
| Holm-adjusted p | 4.39 × 10⁻⁶ | 4.39 × 10⁻⁶ | NO | Both agree |
| Stage-2 validation-loss selection | QGD-Δ 257.5 ± 40.3, 5 of 20 draws | Not in B headings | YES | A has detailed Stage-2 data; B lacks it in headings |
| Stage-2 decision-aligned selection | QGD-Δ 382.9 ± 25.8, 20 of 20 draws | Not in B headings | YES | A has detailed decision-aligned data |
| Calibration graphs count | 143 CAL graphs | Not in B headings | YES | A mentions 143 CAL graphs; q̂ is 137th smallest score |
| Finite-shot results | QGD-Δ 242.9 ± 26.0 (setup A) | Not in B headings | YES | B has "9. Finite shots" heading but no quantitative data in extracted headings |
| Finite-shot incorrect rates | 15.1% setup B, 12.2–30.2% setup C | Not in B headings | YES | |
| Historical p-value | p = 0.0005 (conference-abstract draft) | Not in B headings | YES | A documents historical p-value; B lacks it |
| Terminology: "pipeline-selection effect" | Used in A Section 2 | Used in B Section 2 wording variant | NO | Same concept, slightly different wording |
| Terminology: "mean-field" vs "matched classical control" | A uses "mean-field approximation"; B uses "matched classical control" | YES | Slight terminology difference; needs consistency check |
| Terminology: "corrected gap d̂_e = d̂⁰_e − Δĝ_e" | In both A and B | In both | NO | Both contain this equation |

**Critical:** No conflicting numerical values were found for the headline numbers (352 QGD-Δ, 287 B0, +65 certificates, p = 4.39e-06). Differences are in *detail level*, not contradiction. Where A has more detail than B, integrate A's detail into B's structure without removing B's content.

---

## 5. EQUATIONS, FIGURES, AND CAPTIONS REQUIRING MANUAL INSPECTION

These cannot be reliably compared via automated DOCX text extraction and require human review:

| Item | Source | Notes |
|---|---|---|
| Equation: `d̂⁰_e = [AE_level(i) − AE_level(k)] − ĉᵀ[z(i) − z(k)]` | A and B both contain this | Verify identical rendering in both files |
| Equation: `d̂_e = d̂⁰_e − Δĝ_e` | A and B both contain this | Verify identical rendering |
| Equation: `ε_e = d̂_e − d_ref,e` | A and B both contain this | Verify identical rendering |
| Equation: `bound b_e = q̂ σ_e` | A and B both contain this | Verify identical rendering |
| Equation: `scale σ_e = exp(θ̂ᵀψ_e)` | A and B both contain this | Verify identical rendering |
| Equation: `graph score R_G = max_(e∈G) |ε_e| / σ_e` | A and B both contain this | Verify identical rendering |
| Equation: `calibration quantile q̂ = ⌈(n + 1)(1 − α)⌉ = 137th smallest score of n = 143 CAL graphs` | A mentions n = 143 CAL graphs | Verify numerical consistency |
| Figure captions | Not reliably extractable | Manual inspection required for all figure captions across both files |
| Figure references (Table 2, Figure 3, etc.) | Both files reference figures | Cross-check figure numbers between A and B |

**No figures were extractable as objects** from either DOCX. Manual opening of both DOCX files required to inspect figures, captions, and equation rendering.

---

## 6. BIBLIOGRAPHY DIFFERENCES, DUPLICATE ENTRIES, AND CITATION-NUMBER MAPPING ISSUES

### Bibliography counts:
- A: ~77 entries (extraction counted 77, but this includes section headers mixed in)
- B: ~67 entries (extraction counted 67, but this includes non-reference entries like "14. Supplementary Information (outline)")

### Unique bibliography entries in A (not in B):
| Ref # (A) | Entry | Present in B? | Notes |
|---|---|---|---|
| 2 | Vovk V., Gammerman A., Shafer G. Algorithmic Learning in a Random World | Yes (B ref 11) | Different number |
| 5 | Angelopoulos A., Bates S. Conformal Prediction | Yes (B ref 14) | Different number |
| 13 | Narayanan B., Redfern P., Assary R., Curtiss L. Accurate quantum chemical energies | Yes (B ref 5) | Different number |
| 14 | Curtiss L., Redfern P., Raghavachari K. Gaussian-4 theory | Yes (B ref 6) | Different number |
| 15 | Nandi S., Vegge T., Bhowmik A. MultiXC-QM9 | Yes (B ref 8) | Different number |
| 17 | Pernot P. The long road to calibrated prediction uncertainty | Yes (B ref 10) | Different number |
| 18 | Dunn R., Wasserman L., Ramdas A. Distribution-Free Prediction Sets | Yes (B ref 15) | Different number |
| 21 | Schuld M., Killoran N. Quantum Machine Learning in Feature Hilbert Spaces | Yes (B ref 20) | Different number |
| 22 | Havlíček V., Córcoles A., Temme K., Harrow A., Kandala A., Chow J. et al. Supervised learning | Yes (B ref 21) | Different number |
| 24 | Karton A., Martin J. Explicitly correlated benchmark calculations | Yes (B ref 28) | Different number |
| 25 | Karton A., Martin J. Explicitly correlated Wn theory | Yes (B ref 29) | Different number |
| 26 | Shervashidze N., Schweitzer P., van Leeuwen E., Mehlhorn K., Borgwardt K. Weisfeiler-Lehman Graph Kernels | Yes (B ref 24) | Different number |
| 27 | Rogers D., Hahn M. Extended-Connectivity Fingerprints | Yes (B ref 25) | Different number |
| 28 | Pedregosa F., Varoquaux G., Gramfort A., Michel V., Thirion B., Grisel O. et al. Scikit-learn | Yes (B ref 26) | Different number |
| 29 | Clopper C., Pearson E. The use of confidence or fiducial limits | Yes (B ref 27) | Different number |

### Unique bibliography entries in B (not in A):
| Ref # (B) | Entry | Present in A? | Notes |
|---|---|---|---|
| 2 | Bowles J., Ahmed S., Schuld M. Better than classical? | No | New in B |
| 3 | Huang H., Broughton M., Mohseni M., Babbush R., Boixo S., Neven H. et al. Power of data | No | New in B |
| 22 | Thanasilp S., Wang S., Cerezo M., Holmes Z. Exponential concentration | No | New in B |
| 24 | Shervashidze N., Schweitzer P., van Leeuwen E., Mehlhorn K., Borgwardt K. Weisfeiler-Lehman Graph Kernels | Yes (A ref 26) | Different number |

### Citation-number mapping issues:
- Same reference appears at different numbers in A vs B (e.g., Vovk is ref 2 in A, ref 11 in B)
- In-text citations in A refer to A's numbering; in-text citations in B refer to B's numbering
- **Merge decision:** Renumber all citations and bibliography sequentially in merged document; build a mapping table from old numbers to new numbers
- Non-reference entries in B bibliography: "14. Supplementary Information (outline)" — this is NOT a reference and should be removed from bibliography or moved to front matter

### Duplicate entries:
- A: No obvious duplicates identified in extraction
- B: No obvious duplicates identified in extraction
- Karton appears twice in both A and B (different papers: C8H8 isomer energies vs Wn theory) — legitimate, not duplicates

---

## 7. CONTRADICTIONS, REDUNDANT CONTENT, AND UNSUPPORTED CLAIMS

### No direct contradictions found for headline numbers:
- QGD-Δ frozen: 352 (both A and B)
- B0 frozen: 287 (both A and B)
- MF frozen: 358 (A states; B does not state in extracted headings)
- Holm-adjusted p: 4.39 × 10⁻⁶ (both agree)

### Potential redundancy:
- A and B both contain "Reference dependence" passages (A Sections 6 and 7; B Section 6) — verify they are not redundant after merge
- A and B both contain "Simulation only" passages (A Section 9; B Section 8) — verify redundancy
- A Section 4 "Results" and B Section 7 "Results" both cover results — merge carefully to avoid repetition

### Unsupported claims requiring author verification:
- "calibration quantile q̂ = ⌈(n + 1)(1 − α)⌉ = 137th smallest score of n = 143 CAL graphs" — verify n = 143 is correct
- "finite-shot value of 246 (not regenerable)" in A Section 13 — flagged as "not regenerable" in A itself
- Historical p = 0.0005 described as "Monte-Carlo resolution floor" — verify
- Claim of "QGD-Δ certified 65 more pairs than B0" — consistent across both

---

## 8. JOURNAL OF CHEMINFORMATICS REQUIREMENTS NOT YET SATISFIED

Based on C_FINAL_VERIFIED/D_SUBMISSION_CANDIDATE declarations (which reference QMI submission requirements):

| Requirement | Status in A | Status in B | Action Needed for Merge |
|---|---|---|---|
| Author names, affiliations, order confirmation | Not present | Not present | Add placeholder section for author confirmation |
| Author contribution roles (13 items) | Not present | Not present | Add placeholder section |
| Competing interests declaration | Not present | Not present | Add placeholder section |
| Funding and acknowledgements | Not present | Not present | Add placeholder section |
| Data availability statement with public access link | Not present | Not present | Add placeholder; DOI/URL to be confirmed |
| Quantum disclaimer (PRESERVED verbatim) | Not present | Not present | Add from C/D language: "The quantum features of these molecules were computed exactly on a classical computer; no quantum hardware experiment was performed and no claim of quantum computational advantage is made." |
| Reference list verification (≥ 25 refs, >50% within 5 years 2021–2026) | Partially (has refs but need count verification) | Partially | Verify recency percentage; ensure https://doi.org/ format |
| All references use https://doi.org/ format | No | No | Standardize DOI format in merged bibliography |

---

## 9. PROPOSED MERGED MANUSCRIPT STRUCTURE

| Section | Source | Content |
|---|---|---|
| 1. Introduction | B | B's Introduction narrative |
| 2. Abstract | B | B's Abstract (move to front) |
| 1.x Problem formulation | B | B's Problem formulation |
| 1.x Related work | B | B's Related work |
| 2. Methods | B | B's Methods section |
| 3. Results | B + A | B's Results heading + A's detailed Results (Tables 8–10, Stage-2 data, calibration variance, training-draw analysis) |
| 4. Discussion | B + A | B's Discussion heading + A's Discussion (selection-rule dependence, future work, limitations, "what does it not establish") |
| 5. Finite shots | B + A | B's Finite shots heading + A's quantitative finite-shot data |
| Author confirmations | C/D | Add placeholder sections |
| Bibliography | A + B merged | Sequential renumbering; https://doi.org/ format; remove "Supplementary Information (outline)" non-reference entry |

---

## 10. MANUAL REVIEW CHECKLIST (PRE-MERGE)

Before any merge is performed:

- [ ] Open both DOCX files in Word/LibreOffice to visually inspect figures, captions, and equations
- [ ] Verify all numerical values in A's unique paragraphs against B's tables
- [ ] Confirm n = 143 CAL graphs count and q̂ = 137th smallest score
- [ ] Verify Table 8–10 content from A against underlying data
- [ ] Build citation-number mapping table (A numbers → B numbers → merged numbers)
- [ ] Decide whether to keep B's Abstract position or move to standard location
- [ ] Confirm Journal of Cheminformatics formatting requirements (if target journal identified)
- [ ] Author decision on Beaulieu missing author (Anh Pham) from `FINAL_AUTHOR_METADATA_RECONCILIATION.md`
- [ ] Verify Holm (1979) bibliographic details if included in merged bibliography

---

**No files modified.** This is a planning document only. Report saved to: `C:\AristotleProjects\drug000_full\output-final_aristotle\MANUSCRIPT_MERGE_PLAN.md`
