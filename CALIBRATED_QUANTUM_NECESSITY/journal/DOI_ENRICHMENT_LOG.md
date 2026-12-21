# Reference DOI enrichment log (CQ1-D1)

**Date:** 2026-12-21
**Method:** Crossref REST API (`https://api.crossref.org/works?query.bibliographic=<exact seed title>&rows=2-3&select=DOI,title,container-title,issued,type`), one query per bibliography entry that had no DOI, then a direct record fetch (`/works/<DOI>`) to verify every accepted DOI. No DOI was added from memory or by guessing a suffix; the only constructed DOI (`simm2016`) was verified by record fetch before acceptance.
**Result:** 7 journal-version DOIs added via `doi_enrichment.json` (merged by `build_bib.py`); 12 entries have no Crossref journal record and keep their arXiv/proceedings form.

## Added (Crossref title match)

| Seed | DOI | Journal | Year | Match note |
|---|---|---|---|---|
| simm2016 | 10.1021/acs.jctc.6b00318 | J. Chem. Theory Comput. | 2016 | exact title |
| goings2022 | 10.1073/pnas.2203533119 | PNAS | 2022 | exact title (curly apostrophe) |
| reiher2021_uq | 10.1002/ijch.202100101 | Isr. J. Chem. | 2021 | exact title (Unicode hyphen) |
| chan2024 | 10.1039/d4fd00141a | Faraday Discuss. | 2024 | published title prefixed "Spiers Memorial Lecture:" |
| castaldo2026 | 10.1021/acs.jpclett.6c00888 | J. Phys. Chem. Lett. | 2026 | exact title, case difference only |
| iqpe_wang2023 | 10.1103/physreva.111.012426 | Phys. Rev. A | 2025 | exact title; year updated to journal year |
| robust_rpe | 10.1103/physrevlett.126.210501 | Phys. Rev. Lett. | 2021 | exact title; year updated to journal year |

## Left as-is (no Crossref journal record at query time)

| Seed | Reason |
|---|---|
| lee2023 | no matching Crossref item returned for the exact title |
| bellonzi2024 | no matching Crossref item (preprint) |
| lin2026_sqd | only supplementary "component" records, no article DOI matched |
| legeza2026, hosseini2026, oh2026 | 2026 preprints; no matching record |
| bowles2024 | no matching record (preprint) |
| angelopoulos2021 | preprint; only peer-review records matched |
| kaufmann2016 | JMLR - no Crossref DOI |
| kalyanakrishnan2012 | COLT proceedings - no Crossref DOI |
| gabillon2012 | COLT proceedings - no Crossref DOI |
| howquantum2020 | preprint; no matching record |

Entries that already carried a DOI were verified earlier by `docs/review/search_logs/verify_seeds.py`
and are unchanged here.
