# Manuscript revision - Phase 2 detail

## 1. Consolidation

Existing variants (from `MANUSCRIPT_VERSION_COMPARISON.md`):

| Label | File | Paragraphs | Tables | Note |
|---|---|---|---|---|
| A | `QGD_Delta_Manuscript/02_FINAL_MANUSCRIPT.docx` | 242 | 12 | Most complete; source of truth candidate |
| B | `QGD_Delta_Final/02_FINAL_MANUSCRIPT.docx` | 189 | 8 | Different structure; unique content |
| C | `QGD_DELTA_FINAL_VERIFIED.docx` | 70 | 6 | Author-confirmation shell |
| D | `QGD_DELTA_FINAL_SUBMISSION_CANDIDATE.docx` | 64 | 6 | Author-confirmation shell |

No file is a superset of another. Consolidate into A's structure, merge B's unique scientific content (already
done once in `QGD_Delta_CONSOLIDATED_REVIEW_DRAFT.docx` - see `CONSOLIDATION_CHANGELOG.md`), and mark C/D as
superseded shells.

## 2. The five quality-review fixes (`SCIENTIFIC_QUALITY_REVIEW.md`)

1. Abstract: disclose that decision-aligned selection raised MF to 377.9 +/- 58.6 with coverage 0.922 (< 0.95),
   invalidating that comparison.
2. Fix dangling table/figure references (Table 4b, Figure 4, Figure 5, "Table 2 and Figure 3").
3. Reconcile the graph-cluster bootstrap [39, 92] with the calibration bootstrap [-25, 244].
4. Correct the Table 1/2 numbering in section 7.1.
5. Move the B4 under-coverage and B3 data-budget caveats next to the baseline p-values.

`SCIENTIFIC_CORRECTION_LOG.md` records that a corrected draft already exists (`QGD_DELTA_CORRECTED_REVIEW_DRAFT.docx`);
verify all five are applied in the canonical version.

## 3. Abstract and introduction

- Lead with the methodological contribution (decision-level endpoint, unchanged conformal layer, matched
  controls) and the negative attribution result.
- Keep all qualifications: draw dependence (5/20), finite shots, B3LYP/TZP reversal (-24), classical baselines.
- No quantum-advantage implication; keep the verbatim quantum disclaimer.

## 4. References

- Recency: 12/30 (40%) -> above 50% within 2021-2026 (add genuinely relevant recent work or remove stale entries).
- DOI format: 0/23 `https://doi.org/...` -> all 23 converted.
- Missing DOIs: 7 entries (thanasilp2024, bowles2024, rydbergattr2025, qrc2024, pedregosa2011, shervashidze2011,
  holm1979) - supply or justify each.
- Metadata-only: 11 entries to check against full text.
- Holm (1979): JSTOR stable ID only; Crossref 404 discrepancy recorded.
- Uncited entries: the submission audit lists [3,4,5,16,17,21,22,24,25] as never cited - cite or remove.
- Beaulieu et al.: missing author Anh Pham per arXiv:2412.06758 - author decision required.

## 5. Author and legal declarations

| # | Item | Status |
|---|---|---|
| 1 | Author names, order, affiliations, e-mail, ORCID | BLOCKED - authors must confirm |
| 2 | Author contribution roles (13 items) | BLOCKED |
| 3 | Competing interests | BLOCKED |
| 4 | Funding and acknowledgements | BLOCKED |
| 5 | Data availability (link / archive DOI) | PENDING - needs Q1-016 |
| 6 | Title reconciliation: "Ordering" vs "Ranking" | BLOCKED - authors must choose |
| 7 | Software licence | PENDING - recommend MIT for code, CC-BY-4.0 for text |

## 6. Presentation

- One numbering scheme across the manuscript (Tables 1-7 + panels; Figures 1-5).
- Captions complete and self-contained; alt text for every figure.
- DOCX -> PDF conversion and page-level visual check (blocked until a converter is available).
- Word count and abstract limit against the chosen venue.
