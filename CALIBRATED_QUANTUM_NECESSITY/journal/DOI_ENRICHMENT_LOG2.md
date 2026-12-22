# DOI enrichment round 2 (OpenAlex, 2026-12-21)

Method: OpenAlex title search per seed lacking a DOI; accept iff
normalized-title similarity >= 0.90 and a DOI is present. Results:

| lee2023 | 10.1038/s41467-023-37587-6 | Nature Communications | 2023 | direct OpenAlex fetch W4362698547 (adjudicated; see doi_enrichment.json match note) |
| bellonzi2024 | 10.48550/arxiv.2406.06335 | arXiv | 2024 | sim 1.00 |
| lin2026_sqd | 10.48550/arxiv.2609.16558 | arXiv | 2026 | sim 1.00 |
| legeza2026 | 10.48550/arxiv.2603.28648 | arXiv | 2026 | sim 1.00 |
| hosseini2026 | 10.48550/arxiv.2603.08883 | arXiv | 2026 | sim 1.00 |
| oh2026 | 10.48550/arxiv.2604.26813 | arXiv | 2026 | sim 1.00 |
| bowles2024 | no accepted DOI (best sim 1.00) | | | |
| angelopoulos2021 | 10.1561/2200000101 | Foundations and Trends in Machine Learning | 2023 | OpenAlex via arXiv ID resolution |
| kaufmann2016 | no accepted DOI (best sim 1.00) | | | |
| kalyanakrishnan2012 | no accepted DOI (best sim 1.00) | | | |
| gabillon2012 | no accepted DOI (best sim 1.00) | | | |
| howquantum2020 | 10.48550/arxiv.2009.12472 | arXiv | 2020 | sim 1.00 |

After round 2b: 33/37 entries carry a DOI (31 round-1/2 of which 6 are arXiv DOIs; +2 journal DOIs above). Remaining 4 without DOI are justified preprints/proceedings with no journal DOI in Crossref/OpenAlex: bowles2024, kaufmann2016 (JMLR), kalyanakrishnan2012, gabillon2012 (COLT proceedings).
