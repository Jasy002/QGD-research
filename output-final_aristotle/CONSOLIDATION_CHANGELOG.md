# CONSOLIDATION_CHANGELOG

**Date:** 2026-11-04  
**File created:** `C:\AristotleProjects\drug000_full\output-final_aristotle\QGD_DELTA_CONSOLIDATED_REVIEW_DRAFT.docx`  
**Status:** Review draft — NOT submission-ready  
**Source files preserved unchanged:**  
- `C:\AristotleProjects\drug000_full\output-final_aristotle\QGD_Delta_Manuscript\02_FINAL_MANUSCRIPT.docx` (Manuscript A)  
- `C:\AristotleProjects\drug000_full\output-final_aristotle\QGD_Delta_Final\02_FINAL_MANUSCRIPT.docx` (Manuscript B)

## STRUCTURAL BASE
Manuscript B (`QGD_Delta_Final/02_FINAL_MANUSCRIPT.docx`) was used as the structural base. Its section order and headings form the skeleton of the consolidated draft:

| Section | Source | Notes |
|---|---|---|
| Title page | B | Title, author placeholders preserved |
| 2. Abstract | B | Verified content (Classification A) |
| 3. Introduction | B | Contributions list included |
| 4. Related work | B | Verified content |
| 5. Problem formulation | B | Verified content |
| 6. Methods | B | Equations, conformal certification, evaluation protocol |
| 7. Results | B + A | B's Results intro + A's detailed analyses |
| 8. Discussion | B + A | B's Discussion heading + A's Discussion Q&A items |
| 9. Limitations | B + A | B's Limitations + A's additional limitation items |
| 10. Reproducibility | B | With manual review flags |
| 11. Conclusion | B | Verified content |
| 12. Data and code availability | B | With manual review flag |
| 13. References | B | With manual review flags |

## CONTENT INTEGRATED FROM MANUSCRIPT A

The following scientifically relevant content from Manuscript A was integrated into B's structure:

### Training-draw analysis (Section 7.1)
- Source: A paragraphs 105-113
- Content: Frozen evaluation, seven post-hoc redraws, Stage-2 validation-loss selection, Stage-2 decision-aligned selection, paired QGD-Δ − MF contrasts, variability diagnostics
- Classification: **C** (stored-output verified)
- Evidence: `data/results/controls.json`, `data/results/stage2_summary.json`

### Finite-shot analysis (Section 7.2)
- Source: A paragraphs 114-119
- Content: Setup A (242.9 ± 26.0), Setup B (19.15 ± 7.8 at 1,000 shots; 39.9 ± 15.4 at 10,000 shots), Setup C (11.6 ± 5.0 and 19.6 ± 9.7), transfer failure finding
- Classification: **B** (independently checked from per-run arrays)
- Evidence: `data/results/finite_shot_setupA.json`, `data/results/finite_shot_setupB.json`

### Robustness and secondary analyses (Section 7.3)
- Source: A paragraphs 120-128
- Content: Reference-method dependence (secondary levels PBE/SZ, PBE/DZP, B3LYP/TZP), split and calibration resampling (200 CAL/TEST re-splits), low-data regime and molecular strata, dataset and feature-map scope
- Classification: **C** (stored-output verified)
- Evidence: `data/results/controls.json`, `outputs/tables/table5_stratum_wise.csv`

### Discussion Q&A items (Section 8)
- Source: A paragraphs 130-137
- Content: Eight discussion questions including "What does the study establish?", "What does it not establish?", "What does the mean-field comparison imply?", "What do the broader classical controls imply?", "What does training variability imply?", "What does finite-shot behaviour imply?", "What is the useful scientific contribution?", "What experiment would be required..."
- Classification: **C** (stored-output verified)
- Evidence: `outputs/tables/table6_claim_evidence_map.csv`

### Additional limitations (Section 9)
- Source: A paragraphs 141, 142, 145, 147
- Content: Calibration variance, No quantum-specific attribution, Reference dependence, Simulation only
- Classification: **C** (stored-output verified)

## CONTENT EXPLICITLY REMOVED OR NOT STRENGTHENED

Per `CLAIM_EVIDENCE_MATRIX.md` and `END_TO_END_REPRODUCIBILITY_AUDIT.md`, the following claims were NOT included or were explicitly qualified:

| Claim | Status | Reason |
|---|---|---|
| Quantum-specific advantage | Removed | Unsupported (Q1 − MF = −6, p = 0.62) |
| Classical-superiority claim | Removed | Unsupported (WL 523, fingerprint 505, GB 615 all > QGD-Δ 352) |
| Training-draw robustness | Removed | Unsupported (only 5/20 draws above B0 under MSE-CV; 2/7 under subsamples) |
| Generalizability beyond frozen draw | Removed | Not supported by evidence |
| Computational efficiency advantage | Not claimed | No evidence; no quantum hardware experiment |

## TABLES INCLUDED

| Table | Source | Classification | Placement |
|---|---|---|---|
| Primary certification results (3 rows x 7 cols) | B Table 1 | **A** | Section 7 Results |
| Matched classical controls (10 rows x 8 cols) | B Table 2 | **A** | Section 7 Results |
| Finite-shot analysis (4 rows x 8 cols) | B Table 4 | **B** | Section 7.2 Finite-shot analysis |
| Approximate level comparisons (5 rows x 8 cols) | B Table 5 | **C** | Section 7.3 Robustness |
| Claim-evidence map (8 rows x 4 cols) | B Table 7 | **C** | Section 8 Discussion |

**Note:** Tables 0 (Item | Setting), 3 (Representation | Selection criterion | ...), and 6 (Analysis | Result | Note) from B were not included due to placement uncertainty. Tables 8–10 from Manuscript A exist only in the DOCX and could not be independently verified; they are not included.

## MANUAL REVIEW FLAGS

The following items are marked `[MANUAL REVIEW REQUIRED]` in the draft:

1. **Reproducibility package DOI/URL** — to be confirmed by authors. Journal of Cheminformatics author guidelines not independently verified (publisher page inaccessible during audit).
2. **Reference 30 (Holm 1979)** — DOI verified via CiNii as `https://doi.org/10.2307/4615733`; Crossref lookup returned 404 (discrepancy noted).
3. **References 10, 11, 19, 20, 22** (Thanasilp, Bowles, Djellabi, Beaulieu, Pedregosa) — arXiv-only, no confirmed journal versions. Beaulieu reference missing author Anh Pham per arXiv record — AUTHOR DECISION REQUIRED.
4. **DOI formatting** — 23 DOIs standardized to `https://doi.org/...` in `REFERENCE_AUDIT.csv`; manuscript reference formatting not yet updated.
5. **Supplementary Information outline entry** — Entry "14. Supplementary Information (outline)" appears in reference list but is not a reference. Remove or move to front matter.
6. **Public access link** — Data availability statement needs confirmed link or arrangement before submission.
7. **Upstream datasets** — QM9/MultiXC-QM9 not bundled (licensing constraints).

## REPRODUCIBILITY CLASSIFICATIONS APPLIED

| Classification | Count | Meaning |
|---|---|---|
| [A] | Independently reproduced | Recomputed from available inputs using actual pipeline code |
| [B] | Independently checked | Recomputed from saved intermediate data |
| [C] | Stored-output verified | Consistent with saved outputs, not independently recomputed |
| [D] | Not reproducible | Required inputs/code/configuration unavailable |

## FILES NOT MODIFIED

- `QGD_Delta_Manuscript/02_FINAL_MANUSCRIPT.docx` — unchanged
- `QGD_Delta_Final/02_FINAL_MANUSCRIPT.docx` — unchanged
- `REFERENCE_AUDIT.csv` — unchanged
- `REFERENCE_METADATA_VERIFICATION.md` — unchanged
- `REFERENCE_METADATA_CORRECTION_LOG.md` — unchanged
- `REFERENCE_CORRECTION_PLAN.md` — unchanged
- All source code files — unchanged
- All data files — unchanged

## FILES CREATED

| File | Path | Purpose |
|---|---|---|
| Consolidated review draft | `QGD_DELTA_CONSOLIDATED_REVIEW_DRAFT.docx` | Merged manuscript draft for review |
| Consolidation changelog | `CONSOLIDATION_CHANGELOG.md` | This file |

## UNRESOLVED ISSUES FOR MANUAL REVIEW

1. Beaulieu reference missing author Anh Pham — author decision required on whether to expand author list
2. Four arXiv-only references (Thanasilp, Bowles, Djellabi, Beaulieu) — no confirmed journal versions found
3. Holm (1979) DOI — Crossref 404 discrepancy; CiNii lists it as DOI
4. Journal of Cheminformatics author guidelines — not verified (publisher page inaccessible)
5. Supplementary outline entry in reference list — remove or relocate
6. Data availability link — not yet confirmed
7. Tables 0, 3, 6 from B and Tables 8–10 from A — placement unresolved
8. All unsupported claims (quantum advantage, classical superiority, training robustness) — removed from draft but authors may wish to address explicitly

## NEXT STEPS

1. Author review of all `[MANUAL REVIEW REQUIRED]` flags
2. Author decision on Beaulieu author list expansion
3. Manual verification of Journal of Cheminformatics author guidelines
4. Decision on table placement for Tables 0, 3, 6
5. Re-run `scripts/reproduce_all.py` to confirm all 193 checks still pass
6. Authors to review consolidated draft and approve or request changes before any submission preparation
