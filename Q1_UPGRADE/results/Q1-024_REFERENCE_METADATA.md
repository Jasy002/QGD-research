# Q1-024 - Reference metadata verification (Crossref)

**Date:** 2026-12-12
**Status:** PARTIAL - Crossref metadata check complete for all 30 references; full-text claim checks for the 11 metadata-only references remain manual.
**Script:** `Q1_UPGRADE/scripts/q1_024_crossref_check.py`
**Raw output:** `Q1_UPGRADE/results/q1_024_crossref_check.json`

## Method

For every reference with a DOI, the DOI was resolved at `api.crossref.org` and the returned title
compared with the stored expected title (sequence similarity). For every reference without a DOI, a
Crossref bibliographic query was run and the top candidates recorded for manual decision.

## Results

| Metric | Value |
|---|---|
| References | 30 |
| With DOI | 23 |
| **DOI resolves at Crossref** | **23 / 23** |
| Title similarity >= 0.75 | 15 / 23 |
| Apparent title mismatches | 8 - all explained below |

The 8 low-similarity cases are **not** wrong DOIs:

| Key | Similarity | Explanation |
|---|---|---|
| ramakrishnan2015 | 0.74 | Stored title is a prefix ("Big Data Meets Quantum Chemistry Approximations"); Crossref has the full title |
| nandi2023 | 0.19 | Stored title is the dataset name ("MultiXC-QM9") |
| bannwarth2019 | 0.09 | Stored title is the method name ("GFN2-xTB") |
| clopper1934 | 0.67 | Stored title truncated before "ILLUSTRATED IN THE CASE OF THE BINOMIAL" |
| henry2021qek | 0.43 | Stored title is a prefix ("Quantum evolution kernel") |
| kautish2026 | 0.35 | Stored title is a prefix ("Quantum kernel-based delta") |
| karton2012c8h8 | 0.43 | Crossref title contains `C<sub>8</sub>H<sub>8</sub>` HTML markup |
| karton2012w1f12 | 0.58 | Crossref title contains `W<i>n</i>` HTML markup |

So the metadata of all 23 DOI-bearing references is **confirmed against Crossref**, not just stored.

## References without a DOI

| Key | Crossref finding | Action |
|---|---|---|
| holm1979 | No registered DOI for the 1979 paper; candidates are unrelated 1987-1990 corrections. | Confirms "not registry-verifiable" - keep the JSTOR note. |
| rydbergattr2025 | **Published version found:** "Attributed-graph kernel implementation using local detuning of a neutral-atom Rydberg Hamiltonian", 2026, https://doi.org/10.1103/xybw-6sch | Author decision: update the reference to the published version. |
| qrc2024 | **Published version found:** "Robust Quantum Reservoir Learning for Molecular Property Prediction", 2025, https://doi.org/10.1021/acs.jcim.5c00958 | Author decision: update (title changed from "computing" to "learning"). |
| thanasilp2024 | Only a 2022 preprint DOI, not authoritative | Keep the arXiv citation |
| bowles2024 | No matching DOI (arXiv only) | Keep the arXiv citation |
| shervashidze2011 | JMLR - no DOI | Keep the JMLR citation |
| pedregosa2011 | JMLR - no DOI | Keep the JMLR citation |

Updating the two published versions would also improve the recency count (both are 2025-2026).

## What remains

- Full-text verification of the cited statement for the 11 metadata-only references (needs reading the
  papers - manual).
- The author decisions on rydbergattr2025 and qrc2024.
