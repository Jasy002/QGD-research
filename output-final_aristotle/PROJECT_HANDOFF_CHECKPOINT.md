# QGD-Delta Project Handoff Checkpoint

**Date:** 2026-10-24  
**Purpose:** Resume work later without repeating completed tasks. No experiments/audits repeated. No manuscript/bibliography/source code/results modified.

## 1. Paths

| Item | Path |
|---|---|
| Main project root | `C:\AristotleProjects\drug000_full\output-final_aristotle\` |
| Reproducibility package | `C:\tmp\qgd_delta_authenticated_package\QGD_DELTA_REPRODUCIVE_V2\` (note: folder name as provided) / `C:\tmp\qgd_delta_authenticated_package\QGD_DELTA_REPRODUCIBLE_V2\` |
| Source code folder (found) | `C:\tmp\qgd_delta_authenticated_package\QGD_DELTA_REPRODUCIBLE_V2\src\` |
| Canonical manuscript candidate | `C:\AristotleProjects\drug000_full\output-final_aristotle\QGD_Delta_Final\02_FINAL_MANUSCRIPT.docx` |

## 2. Canonical Manuscript Candidate
- **Path:** `C:\AristotleProjects\drug000_full\output-final_aristotle\QGD_Delta_Final\02_FINAL_MANUSCRIPT.docx`
- **Bibliography:** 31 entries (30 true references + 1 non-reference outline), references 1-30.
- **Notes:** Other variants inspected (original, verified packages) were not selected as canonical.

## 3. Completed Tasks & Supporting Reports

| Task | Status | Supporting Reports/Files |
|---|---|---|
| Citation–bibliography reconciliation (initial) | Complete | `CITATION_BIBLIOGRAPHY_RECONCILIATION.md`, `CITATION_BIBLIOGRAPHY_RECONCILIATION.csv` |
| Citation mismatch diagnosis (intervals vs citations) | Complete | `CITATION_MISMATCH_DIAGNOSIS.md` |
| Citation parser fix & regression tests | Complete | `CITATION_PARSER_FIX_REPORT.md`; fixed script `C:\Users\Jasmine\AppData\Local\Temp\opencode\reconcile_fixed.py` (tests: `[39,92]`, `[43,90]`, `[103.9,146.9]` false positives; `[1]`, `[2,3]`, `[29,30]` citations). True citations [1]-[30], all in bibliography. |
| Reference metadata verification | Complete | `REFERENCE_METADATA_VERIFICATION.md` |
| Controlled DOI standardization (verified DOIs) | Complete | `REFERENCE_METADATA_CORRECTION_LOG.md`; `REFERENCE_AUDIT.csv` updated (23 rows) + `REFERENCE_AUDIT.csv.bak` created; Holm updated (+1 row) → total 24 changed rows |
| Holm (1979) re-investigation | Complete | `REFERENCE_METADATA_CORRECTION_LOG.md` (update 2); DOI `https://doi.org/10.2307/4615733` added based on CiNii; Crossref 404 discrepancy recorded |
| Pedregosa (2011) canonical citation | Complete | `REFERENCE_METADATA_VERIFICATION.md` - JMLR 12:2825–2830 from https://jmlr.org/papers/v12/pedregosa11a.html (no DOI found/invented) |
| arXiv reference status (4 refs) | Complete | `ARXIV_REFERENCE_STATUS_REPORT.md` |
| Citation identity check (4 refs) | Complete | `CITATION_IDENTITY_CHECK.md` |
| Final author metadata reconciliation (Djellabi, Beaulieu) | Complete | `FINAL_AUTHOR_METADATA_RECONCILIATION.md` |

All reports are in `C:\tmp\qgd_delta_authenticated_package\QGD_DELTA_REPRODUCIBLE_V2\`.

## 4. Remaining Tasks (Priority Order)

| Priority | Task | Notes |
|---|---|---|
| 1 | **Resolve Beaulieu author list (ref 19)** | AUTHOR DECISION REQUIRED. arXiv:2412.06758 lists Anh Pham as 7th author; manuscript shows "et al." missing him. Decide whether to expand list or keep style. No changes made. |
| 2 | **Resolve Holm bibliographic details if needed** | DOI added via CiNii; Crossref 404 discrepancy remains. Manual verification of exact form if journal requires it. |
| 3 | **Verify arXiv-only journals** | Bowles (2403.07059), Thanasilp (2208.11060), Djellabi (2509.09421), Beaulieu (2412.06758) - no authoritative published version identified in checks. Monitor for journal publication; do not invent DOIs. |
| 4 | **Pedregosa DOI confirmation** | Canonical JMLR citation known; no DOI verified/invented. Add if found on official JMLR record. |
| 5 | **DOI formatting completeness** | 23 verified DOIs standardized to https://doi.org/; remaining entries without verified DOIs left as-is. |
| 6 | **Reproducibility completion** | See limitations below. |

## 5. Known Limitations

- **Missing raw datasets/caches:** Full end-to-end reproduction may require QM9 and derived artifacts not all present in checked locations.
- **Incomplete end-to-end reproducibility:** Not all steps demonstrated to run from scratch in this session.
- **No demonstrated quantum advantage:** Results show certified pairs differences but claims require careful interpretation; no independent verification of advantage demonstrated in this workflow.
- **Unverified preprints:** Four arXiv references remain preprints with no authoritative published version identified.
- **Author metadata gaps:** Beaulieu missing author (Anh Pham) per arXiv; decision required.

## 6. Four arXiv References - Status & Unresolved Decisions

| arXiv ID | Reference | Current Status | Unresolved |
|-----------|-----------|----------------|------------|
| 2403.07059 | Bowles et al. | Preprint only. No authoritative published version identified. | Publication status; keep as preprint. |
| 2208.11060 | Thanasilp et al. | Preprint only (submitted 2022). Bibliographic year 2022 correct; citation key uses 2024 (naming). No published version identified. | Confirm intended version/year if needed; no journal found. |
| 2509.09421 | Djellabi et al. | Preprint only. Title/authors match arXiv; manuscript entry correct. | Publication status. |
| 2412.06758 | Beaulieu et al. | Preprint only. Title matches arXiv; **missing author Anh Pham** vs manuscript "et al." form. | **AUTHOR DECISION REQUIRED** - expand list or keep style. |

## 7. Exact Commands Previously Reported to Pass (Previously Reported, Not Newly Executed)

The following commands were reported in prior context/reports as passing in the environment setup; they are **previously reported only**:
- Environment setup commands from reproducibility materials (referenced in package)
- Test commands mentioned in reports (e.g., regression tests for citation parser) - executed in prior steps, not re-run now
- No new test runs performed for this checkpoint

**Note:** This checkpoint does not re-execute or verify these commands.

## 8. Instructions to Resume From This Checkpoint

1. Start from this checkpoint file. Do not re-run audits/reconciliations already completed.
2. Use canonical manuscript: `QGD_Delta_Final/02_FINAL_MANUSCRIPT.docx`
3. Reference all reports in the reproducibility package listed above.
4. Address priority 1 (Beaulieu authors) with author decision before any manuscript changes.
5. Do not modify manuscript/bibliography/source/results without explicit decision.
6. For DOI work, only use verified identifiers (see correction log).
7. Preserve backups (`REFERENCE_AUDIT.csv.bak` exists).
8. When resuming, read this checkpoint first to avoid duplication.

**Checkpoint file verified created.**
