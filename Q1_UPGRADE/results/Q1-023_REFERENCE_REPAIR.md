# Q1-023 - Reference repair

**Date:** 2026-12-11
**Status:** PARTIAL - DOI printing format fixed and verified; recency and missing DOIs need author decisions.

## Fixed now (mechanical, verified)

| Item | Before | After |
|---|---|---|
| DOI format in the printed reference list | 0 / 23 as `https://doi.org/...` (printed as `doi:10...`) | **23 / 23** as `https://doi.org/...`, 0 remaining `doi:10` strings |
| Where | `reference_entry()` renders ` doi:{doi}.` | `build_final_documents.py` and `build_manuscript_package.py` (07 audit table) changed to `https://doi.org/{doi}` |

Verification: `01_FINAL_MANUSCRIPT.md` has 23 `https://doi.org/` occurrences and 0 `doi:10`; the rebuilt
`02_FINAL_MANUSCRIPT.docx` has the same 23/0; `manuscript_consistency_audit.py` passes **73 / 73**.
`07_FINAL_REFERENCE_AUDIT.md` regenerated with the new format (23 rows changed).

## Remaining (author decisions, cannot be resolved from the repository)

| Item | Current state | Needed |
|---|---|---|
| Recency > 50% published 2021-2026 | 12 / 30 = 40.0% | Add genuinely relevant recent references or remove stale ones - author decision |
| References without DOI | 7 (thanasilp2024, bowles2024, rydbergattr2025, qrc2024, pedregosa2011, shervashidze2011, holm1979) | Supply a DOI or a written justification per entry |
| Metadata-only references | 11 / 30 | Manual full-text check of the cited statement |
| Holm (1979) | JSTOR stable ID only; Crossref 404 | Bibliographic verification or explicit justification |
| Beaulieu et al. author list | Missing Anh Pham per arXiv:2412.06758 | Author decision |
| Uncited entries | CORRECTED 2026-12-11: none - all 30 entries are cited when grouped citations are parsed (`Q1-025_REFERENCE_USAGE.md`); the earlier "9 uncited" finding was a regex artifact | Nothing to do |
