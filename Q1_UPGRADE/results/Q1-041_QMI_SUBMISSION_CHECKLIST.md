# Q1-041 - Venue submission checklist (Quantum Machine Intelligence)

**Date:** 2026-12-12
**Venue:** Quantum Machine Intelligence (Springer), Research Article.
**Source:** the journal's submission guidelines (fetched 2026-12-11, link.springer.com/journal/42484/submission-guidelines).
**Status:** checklist assembled - not all boxes pass. Remaining fails are listed at the end.

## Manuscript and format

| # | Requirement | Status | Evidence / action |
|---|---|---|---|
| 1 | Article type appropriate (Research Article, arbitrary length) | PASS | Matched-control empirical study |
| 2 | Manuscript in Word (.docx) or LaTeX | PASS | `02_FINAL_MANUSCRIPT.docx` generated from `01_FINAL_MANUSCRIPT.md` |
| 3 | Abstract 150-250 words | PASS | 247 words (Q1-022) |
| 4 | 4-6 keywords | PASS | 6 keywords |
| 5 | Decimal headings, max 3 levels | PASS | Sections 1-13, subsections x.y |
| 6 | Equations via equation editor | PARTIAL | Markdown text equations; convert in the DOCX build |
| 7 | Title page: title, author names, affiliations, corresponding e-mail, ORCID | FAIL | Placeholders `[Author Name(s)] · [Affiliation(s)] · [e-mail address]` (Q1-026) |
| 8 | Single canonical file | PASS (declared) | `MANUSCRIPTS.md`; consolidate the variants (Q1-020) |

## References

| # | Requirement | Status | Evidence / action |
|---|---|---|---|
| 9 | In-text citations name-year (Harvard) | FAIL | Manuscript uses numeric `[n]` - convert at DOCX build or in the template |
| 10 | Reference list alphabetized, only cited works | PASS | 30/30 cited (Q1-025); list ordering to check after the style conversion |
| 11 | DOIs as full links `https://doi.org/...` | PASS | 23/23 (Q1-023) |
| 12 | All authors named where possible | PARTIAL | Some entries use "et al." (accepted by the journal for long lists) |
| 13 | >= 25 references | PASS | 30 |
| 14 | Recency > 50% within 5 years | FAIL (venue guideline, not QMI-mandated) | 12/30 = 40% - author decision (Q1-023) |

## Declarations (mandatory)

| # | Requirement | Status | Evidence / action |
|---|---|---|---|
| 15 | Competing interests statement | BLOCKED | Q1-026 - authors |
| 16 | Funding statement | BLOCKED | Q1-026 - authors |
| 17 | Authors' contribution statement | BLOCKED | Q1-026 - authors |
| 18 | Data availability statement with DOI | BLOCKED | Need the archive DOI (Q1-016) + repository URL |
| 19 | Code availability | PARTIAL | Public repo exists; licence missing (Q1-027) |
| 20 | LLM/other AI use documented in Methods if applicable | TODO | Declare or state "none" in the Methods |
| 21 | Ethics approval / consent (if applicable) | N/A | No human or animal subjects |

## Tables, figures, supplements

| # | Requirement | Status | Evidence / action |
|---|---|---|---|
| 22 | Tables numbered in Arabic numerals, cited in order, with captions | PASS | 11 tables, 0 dangling references (Q1-028) |
| 23 | Figures cited in order, captions in the text file (not in the artwork) | PASS | Figures 1-5 with captions in the manuscript |
| 24 | Figure files: EPS/TIFF preferred; MSOffice acceptable | PENDING | PNG/PDF generated - export TIFF or EPS at final resolution |
| 25 | Figure accessibility: patterns in addition to colour, contrast >= 4.5:1 | PENDING | Check at submission |
| 26 | Supplementary Information in PDF/CSV and cited as "Online Resource" | PENDING | Outline exists (S1-S8); files to collect |

## Process

| # | Requirement | Status |
|---|---|---|
| 27 | Cover letter | DRAFTED (Q1-040) |
| 28 | No page charges | N/A |
| 29 | Open Choice (optional OA, APC) | Decision needed |
| 30 | Title decision ("Ordering" vs "Ranking") | BLOCKED (Q1-027) |
| 31 | Submission via the Springer interface | BLOCKED until the above |

## Remaining fails before submission

1. Author block + ORCID (Q1-026).
2. Reference style name-year (conversion).
3. The four declarations + data availability DOI (Q1-016, Q1-026).
4. Licence (Q1-027).
5. Figure formats + supplementary files.
6. AI-use statement.

The scientific content boxes (abstract length, keywords, tables/figures, references count, DOI format) now pass.
