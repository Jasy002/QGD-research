# Q1-020 - Manuscript consolidation analysis

**Date:** 2026-12-11
**Status:** PARTIAL - canonical manuscript declared; a true content merge of the DOCX variants is still open.
**Script:** `Q1_UPGRADE/scripts/q1_020_manuscript_coverage.py`
**Raw data:** `Q1_UPGRADE/results/q1_020_manuscript_coverage.json`,
`q1_020_A_only_missing.txt` (122 paragraphs), `q1_020_B_only_missing.txt` (10 paragraphs)

## Method

Paragraph text was extracted from every manuscript DOCX (and the canonical Markdown), normalised
(whitespace collapsed, lower-cased) and filtered to substantive paragraphs (>= 60 characters). The
coverage matrix reports what fraction of each document's paragraphs appear verbatim in every other.

## Coverage matrix (row = source, column = target)

Refresh note (2026-12-11, after Q1-021/Q1-023): `A_original` is the live canonical build output
(`QGD_Delta_Manuscript/02_FINAL_MANUSCRIPT.docx`), which was rebuilt during Q1-021 and Q1-023. The frozen
A variant is `A_updated_2026-11-12.docx`. The matrix below is the refreshed run; a first run before the rebuild
gave A_original vs A_updated 0.989, which is why the report records both.

| Source | A_orig | A_upd | B | CONS | CORR | CAND | MD |
|---|---|---|---|---|---|---|---|
| A_original (184 paras, live build) | 1.000 | 0.859 | 0.174 | 0.234 | 0.234 | 0.217 | 0.125 |
| A_updated_2026-11-12 (186, frozen) | 0.849 | 1.000 | 0.177 | 0.237 | 0.237 | 0.210 | 0.124 |
| B_QGD_Delta_Final (141) | 0.227 | 0.234 | 1.000 | 0.809 | 0.780 | 0.603 | 0.085 |
| CONS_review_draft (152) | 0.283 | 0.289 | 0.750 | 1.000 | 0.974 | 0.776 | 0.039 |
| CORR_review_draft (153) | 0.281 | 0.288 | 0.719 | 0.967 | 1.000 | 0.804 | 0.039 |
| CAND_final_candidate (162) | 0.247 | 0.241 | 0.525 | 0.728 | 0.759 | 1.000 | 0.031 |
| MD_01_FINAL (521) | 0.044 | 0.044 | 0.023 | 0.012 | 0.012 | 0.010 | 1.000 |

## Findings

1. **A_original is the live canonical build output**, so it changes whenever the package is rebuilt; the
   frozen A variant is `A_updated_2026-11-12`. Before the Q1-021/Q1-023 rebuild the two overlapped at 98.9%;
   after it, at ~85%.
2. **No DOCX is a superset of another.** A and B share only ~18-23% of paragraphs.
3. **The "consolidated" and "corrected" review drafts are not consolidated manuscripts.** They are B plus
   about 11 A paragraphs (152/153 paragraphs vs B's 141): they cover only ~28% of A. The
   `CONSOLIDATION_CHANGELOG.md` integrated a selection of A's analyses, not the full document.
4. **123 paragraphs unique to A are missing from every merged draft** - including setup C details, the
   Stage-2 sections, limitations items 10-13, the historical-values note and references 1-14. Full list in
   `q1_020_A_only_missing.txt`.
5. **10 paragraphs unique to B are missing from the merged drafts** - figure captions, section pointers
   (S6/S7) and the superseded notice. Full list in `q1_020_B_only_missing.txt`.
6. **A caveat for A vs MD:** the Markdown is the maintained, corrected build (package step 15) and A is the
   oldest DOCX; low verbatim overlap there reflects extensive rewording, not necessarily missing content.
   The same caveat does not apply to the small review drafts (item 3), which are short by any measure
   (58-59 KB vs A's 944 KB).

## Verdict

- **Canonical manuscript:** `QGD_Delta_Manuscript/01_FINAL_MANUSCRIPT.md` (source) with
  `02_FINAL_MANUSCRIPT.docx` as its generated build output. It is the only version that carries the
  traceability repairs (R-1 ... R-7) and the package audit trail.
- **All root-level review DOCX files are superseded for submission purposes** and must not be submitted as-is.
- A true merge of A's unique scientific text into the canonical manuscript remains editorial work: go
  through `q1_020_A_only_missing.txt` and decide, item by item, whether the content already exists in the
  `.md` in reworded form (port it if not).

## Next actions

1. Author review of the 122 A-only paragraphs against `01_FINAL_MANUSCRIPT.md` (port missing content).
2. Regenerate `02_FINAL_MANUSCRIPT.docx` from the updated `.md` (package step 15).
3. Then delete or archive the review drafts.
