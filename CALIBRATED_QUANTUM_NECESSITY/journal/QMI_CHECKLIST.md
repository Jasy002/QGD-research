# QMI submission checklist — CQN manuscript (adapted from Q1-041 process)

Venue assumed: *Quantum Machine Intelligence* (Springer), Research Article.
**Live guideline check: 2026-12-21** (`link.springer.com/journal/42484/submission-guidelines`). Changes
from the check are marked "(live)". Verify again at submission time.

| # | Requirement | Status | Evidence / action |
|---|---|---|---|
| 1 | Research Article type | PASS | Formal + empirical decision-level study |
| 2 | Word or LaTeX manuscript | PENDING | Draft is Markdown (`MANUSCRIPT.md`); Springer accepts `.docx` or LaTeX (live: "Manuscripts should be submitted in Word", LaTeX also accepted) |
| 3 | Abstract 150–250 words | PASS | 224 words (scripts/count in repo history) |
| 4 | 4–6 keywords | PASS | 6 keywords |
| 5 | Decimal headings ≤3 levels | PASS | Sections 1–9 |
| 6 | Equations via equation editor | PENDING | Convert at typeset |
| 7 | Title page authors/affiliations/email/ORCID | FAIL | Placeholders — authors (INPUTS.md) |
| 8 | Name-year citations, alphabetical refs | PARTIAL | Text uses name-year; `references.bib` generated (37 entries); journal-version DOIs enriched for 7 entries, 12 have no Crossref record (`DOI_ENRICHMENT_LOG.md`). Live: DOIs must be printed as full `https://doi.org/...` links in the reference list |
| 9 | ≥25 references | PASS | 37 verified entries |
| 10 | Competing interests / funding / contributions | FAIL | Placeholders — authors |
| 11 | Data availability with DOI | FAIL | Deposit zip prepared (`CQN_DEPOSIT.zip`, 154 files); DOI to mint by authors |
| 12 | Code availability + licence | PARTIAL | Public branch + CI; licence files added, author confirm |
| 13 | AI-use statement | DRAFT | Live: LLM use must be documented in the Methods section (a declaration alone is not enough) - add a Methods sentence + confirm declaration wording |
| 14 | Tables numbered/cited/captioned | PASS | Tables 1–2 (floors, census) in text |
| 15 | Figures cited, captions in text | PASS | Figs. 1–2 captions in manuscript |
| 16 | Figure files EPS/TIFF, 300 dpi | PARTIAL | `figures_tiff/` 300 dpi LZW exists; live guidelines prefer **EPS for vector art** and require **600 dpi for combination art** - export EPS from the SVG sources and keep TIFF as fallback |
| 17 | Accessibility (pattern+colour, contrast) | PARTIAL | Live: contrast ratio >= 4.5:1 for figure lettering, patterns in addition to colour; check at typeset |
| 18 | Supplementary Information cited | PASS (draft) | `SUPPLEMENTARY.md` index |
| 19 | Cover letter | DRAFT | `cover_letter.md` (placeholders) |
| 20 | Highlights (optional at QMI) | DRAFT | `highlights.md` |
| 21 | Ethics/human subjects | N/A | None |

**Remaining fails before submission:** author block + declarations (item 7/10),
Zenodo DOI (11), format conversion (2/6), reference DOI enrichment (8).
Scientific boxes (abstract, keywords, figures, references count, reproducibility) pass.
