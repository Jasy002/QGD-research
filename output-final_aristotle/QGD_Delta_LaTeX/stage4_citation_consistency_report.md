# QGD-Delta — Stage 4 Citation Consistency Report

**Project:** `QGD_Delta_LaTeX/`  
**Date:** 2026-11-15  
**Bibliography style:** `unsrtnat` (natbib)

---

## 1. Citation Key Resolution Check

**All citation keys in `main.tex` resolve to entries in `qgd_delta.bib`:** YES

| Citation key | In main.tex | In qgd_delta.bib | Resolves |
|-------------|-------------|-----------------|----------|
| bannwarth2019 | Yes (3x) | Yes | Yes |
| vovk2005 | Yes (2x) | Yes | Yes |
| papadopoulos2002 | Yes (2x) | Yes | Yes |
| lei2018 | Yes (3x) | Yes | Yes |
| angelopoulos2023 | Yes (3x) | Yes | Yes |
| ramakrishnan2015 | Yes (2x) | Yes | Yes |
| henry2021qek | Yes (2x) | Yes | Yes |
| albrecht2023 | Yes (2x) | Yes | Yes |
| huang2021power | Yes (2x) | Yes | Yes |
| thanasilp2024 | Yes (2x) | Yes | Yes |
| bowles2024 | Yes (2x) | Yes | Yes |
| ramakrishnan2014 | Yes (1x) | Yes | Yes |
| narayanan2019chemsci | Yes (2x) | Yes | Yes |
| curtiss2007g4mp2 | Yes (2x) | Yes | Yes |
| nandi2023 | Yes (2x) | Yes | Yes |
| hirschfeld2020 | Yes (1x) | Yes | Yes |
| pernot2022 | Yes (1x) | Yes | Yes |
| dunn2023 | Yes (1x) | Yes | Yes |
| clopper1934 | Yes (1x) | Yes | Yes |
| holm1979 | Yes (1x) | Yes | Yes |
| rydbergattr2025 | Yes (1x) | Yes | Yes |
| qrc2024 | Yes (1x) | Yes | Yes |
| schuld2019 | Yes (1x) | Yes | Yes |
| havlicek2019 | Yes (1x) | Yes | Yes |
| kautish2026 | Yes (1x) | Yes | Yes |
| karton2012c8h8 | Yes (1x) | Yes | Yes |
| karton2012w1f12 | Yes (1x) | Yes | Yes |
| shervashidze2011 | Yes (1x) | Yes | Yes |
| rogers2010 | Yes (1x) | Yes | Yes |
| pedregosa2011 | Yes (1x) | Yes | Yes |

**Total citation commands in main.tex:** 34  
**Total unique keys cited:** 30  
**Total entries in qgd_delta.bib:** 30  
**All keys resolve:** YES

---

## 2. Duplicate BibTeX Key Check

**Duplicate keys found:** NONE

All 30 BibTeX entries have unique keys. No duplicates.

---

## 3. Malformed Author Field Check

**Author fields containing literal "et al." (will render incorrectly):**

| Key | Author field | Problem |
|-----|-------------|---------|
| albrecht2023 | `... D'Arcangelo, M. et al.` | Literal "et al." will print as author name |
| huang2021power | `... Neven, H. et al.` | Literal "et al." will print as author name |
| qrc2024 | `... Wang, S. et al.` | Literal "et al." will print as author name |
| havlicek2019 | `... Chow, J. et al.` | Literal "et al." will print as author name |
| pedregosa2011 | `... Grisel, O. et al.` | Literal "et al." will print as author name |

**Action required:** Author should obtain complete author lists from publisher/arXiv records and replace " et al." with proper `and`-separated author names. See `stage4_unresolved_metadata.md` (U-5).

---

## 4. Internal Verification Notes Check

**Verification notes in submission-facing .bib:** NONE

All `note = {Verification: ...}` fields have been removed from individual entries. Verification metadata is preserved in:
- `stage4_reference_verification.csv`
- `stage4_unresolved_metadata.md`

Header comments in the .bib file still reference `reference_verification.json` as the file's origin (lines 3 and 7). These are documentation comments, not per-entry verification notes.

---

## 5. Unsupported DOI / Publication Metadata Check

**Entries with metadata that could not be independently verified by auditor:**

| Key | Issue | Status |
|-----|-------|--------|
| thanasilp2024 | Journal version suggested but not verified | Left as preprint (U-1) |
| qrc2024 | Journal version + authors suggested but not verified | Left as preprint (U-2) |
| rydbergattr2025 | Journal version suggested but not verified | Left as preprint (U-3) |
| holm1979 | JSTOR access not available; issue number unverified | Entry matches known record but unverified (U-4) |

No invented DOIs, issue numbers, page numbers, or venues were added.

---

## 6. Orphan Bibliography Entry Check

**BibTeX entries never cited in main.tex:** NONE

All 30 entries in `qgd_delta.bib` are cited at least once in `main.tex`.

---

## 7. main.tex Citation Command Types

| Command type | Count | Found in main.tex |
|-------------|-------|-------------------|
| `\cite{}` | 34 | Yes |
| `\citet{}` | 0 | No |
| `\citep{}` | 0 | No |
| `\citeauthor{}` | 0 | No |

All citations use `\cite{}`, which is compatible with `unsrtnat` bibliography style (numeric, sorted, compressed).

---

## 8. Citations in Tables, Figure Captions, Footnotes, Appendices

| Location | Citations found |
|----------|-----------------|
| Table captions | None |
| Table bodies | None |
| Figure captions | None |
| Footnotes | None |
| Supplementary Information (S1–S10) | None |
| Main body text | 34 (all citations) |

All 34 citation commands appear in the main body text only. No citations appear in tables, figures, footnotes, or the supplementary section.

---

## 9. Changes to main.tex

| Line | Original | Revised | Reason |
|------|----------|---------|--------|
| 160 | `histogram gradient boosting \cite{pedregosa2011}` | `histogram gradient boosting (scikit-learn \texttt{HistGradientBoostingRegressor}; general scikit-learn library reference \cite{pedregosa2011})` | pedregosa2011 (scikit-learn JMLR 2011) does not describe HistGradientBoostingRegressor. Clarified that pedregosa2011 is the general library reference. |

No other changes to main.tex were made. No equations, results, methods, or conclusions were altered.

---

## 10. Validation Summary

| Check | Result |
|-------|--------|
| All citation keys resolve | PASS |
| No duplicate BibTeX keys | PASS |
| No internal verification notes in submission .bib | PASS |
| No invented DOI or publication metadata | PASS |
| No malformed `\cite{}` commands | PASS |
| All 30 bib entries cited | PASS |
| Author fields with "et al." | 5 (needs author review) |
| Changes to scientific content | NONE |
| Original project files modified | NONE |

---

## 11. Files Created/Modified in QGD_Delta_LaTeX/

| File | Action |
|------|--------|
| `main.tex` | Modified (1 citation clarification) |
| `qgd_delta.bib` | Modified (removed 29 verification note fields) |
| `stage4_backup/main.tex` | Created (pre-edit backup) |
| `stage4_backup/qgd_delta.bib` | Created (pre-edit backup) |
| `stage4_bibliography_change_log.md` | Created |
| `stage4_reference_verification.csv` | Created |
| `stage4_unresolved_metadata.md` | Created |
| `stage4_citation_consistency_report.md` | Created |