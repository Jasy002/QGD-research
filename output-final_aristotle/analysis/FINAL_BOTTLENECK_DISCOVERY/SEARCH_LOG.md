# SEARCH_LOG — Final Quantum Bottleneck Discovery

Date of all searches: **2026-10-02** (UTC timestamps are stored in the result files).
Scope: literature search and full-text reading only. No experiment was run, and no existing project
file (QGD-Δ, Stage 1/2, manuscript, ICSTS abstract, Lean files, `PILOT_QPE_FLOOR`) was modified.

## 1. Databases

| Source | How | Status |
|---|---|---|
| arXiv | official API, all-field AND query, relevance-sorted (≤ 15–20 results per query) | searched |
| OpenAlex | `works?search=` API (≤ 15 per query; reconstructed abstracts) | searched (also indexes most ACS / RSC / APS / Nature / Science / IEEE / Elsevier journal records) |
| Crossref | `works?query=` API (≤ 10 per query) | searched |
| Semantic Scholar | graph API | **rate-limited**: HTTP 429 on 84 of 88 queries; only 40 records retrieved |
| Google Scholar, Scopus, Web of Science | no open API reachable | **not searched** |
| IEEE Xplore, ACM DL, publisher portals (ACS, RSC, APS, Nature, Science) | not queried directly | covered only indirectly through OpenAlex / Crossref indexing |
| PubMed | not queried | not searched (the decisive candidates are not biomedical-literature questions) |
| Patent databases (Google Patents, Espacenet, USPTO, WIPO) | not reachable | **not searched**: no patent-novelty statement is made |

## 2. Query rounds

| Round | Script | Queries | Records retrieved |
|---|---|---|---|
| 1. Broad bottleneck / classical-failure / quantum-mechanism / prior-art scan over areas A–Z plus spectroscopy and spin dynamics | `scripts/fbd_search.py` → `results/fbd_search.json` | 88 | arXiv 471, OpenAlex 1320, Crossref 880, S2 40 |
| 2. Title look-ups of the closest works | `scripts/fbd_lookup.py` → `results/fbd_lookup.json` | 16 | 24 |
| 3. Kill searches aimed at the last near-surviving candidate (V\*, see CANDIDATE_SCREENING.md) | `scripts/fbd_kill2.py` → `results/fbd_kill2.json` | 12 | arXiv 125, OpenAlex 135 |
| **Total** | | **116** | **≈ 2 995 records; 2 114 unique titles in rounds 1 + 3** |

Every query is listed with its area and family (B = bottleneck / classical failure, Q = quantum mechanism,
P = prior art for the exact problem + quantum) in the scripts. Digests: `results/digest.txt` (all queries)
and `results/qdigest.txt` (quantum-relevant titles only).

Query families followed the brief:
1. exact problem + quantum method (family P);
2. scientific bottleneck + alternative quantum method (families Q/P across areas);
3. scientific bottleneck + classical solution (family B, plus round 3: MPS/TTNS/ML-MCTDH convergence);
4. quantum mechanism + molecular application (family Q);
5. patents and preprints: **preprints yes (arXiv); patents no**.

## 3. Full texts inspected (17)

PDFs were downloaded from arXiv and converted to text. The passages relied on were read (abstract,
introduction, classical-baseline discussion, resource tables / conclusions). The PDFs and texts are not
committed; only the identifiers are listed.

| arXiv | Work (short) |
|---|---|
| 2411.13669 | Motlagh et al., quantum algorithm for vibronic dynamics, singlet-fission case study |
| 2305.03156 | Kang et al., seeking a quantum advantage with trapped-ion simulations of condensed-phase chemical dynamics |
| 2603.19007 | Eklund et al., end-to-end simulation of chemical dynamics on a quantum computer |
| 2604.12749 | Janoš et al. (≈45 authors), perspective on the cyclobutanone photochemistry prediction challenge |
| 2401.08069 | cyclobutanone prediction-challenge contribution (first-principles UED) |
| 2406.09340 | NMR spectral prediction on fault-tolerant quantum computers (ZULF) |
| 2109.13298 | Seetharam et al., digital quantum simulation of NMR experiments |
| 2510.19550 | quantum computation of molecular geometry via many-body nuclear spin echoes (OTOC) |
| 2512.15889 | quantum algorithms for photoreactivity in cancer-targeted photosensitizers |
| 2208.02199 | Lee et al., is there evidence for exponential quantum advantage in quantum chemistry? |
| 2011.04149 | Babbush et al., focus beyond quadratic speedups |
| 2301.04114 | Santagati et al., drug design on quantum computers |
| 2512.20828 | bosons for resource-efficient quantum simulation of vibronic models |
| 2604.19319 | oracle-free quantum algorithm for nonadiabatic molecular dynamics (thesis-length; only the abstract and resource-estimation summary were read) |
| 2409.04427 | analog quantum simulation of coupled electron–nuclear dynamics |
| 2506.08609 | quantum resource assay for grid-based photodynamics of pyrazine |
| 2509.00456 | further comparison of MPS and TTNS for nonadiabatic exciton-dissociation dynamics |

Prior-run full texts that were relied on again (read in the earlier `PILOT_QPE_FLOOR` audit, not
re-read here): arXiv 2202.01244 (P450 classical–quantum boundary), arXiv 2609.16558 (SQD, Ti catalyst).

## 4. Limitations

- **Coverage.** Google Scholar, Scopus, WoS and patents were not searched. Semantic Scholar was
  almost entirely rate-limited. Every "not found" statement is therefore weak evidence.
- **Citation chains.** No systematic forward-citation chase was run in this operation. Backward chains
  were followed only by reading the reference lists of the full texts above (e.g. Motlagh et al. → Lee et
  al.; Kang et al. → LVC benchmarks). Forward citations of Kang et al. (2023), Motlagh et al. (2024) and
  Eklund et al. (2026) were **not** exhaustively enumerated.
- **Retrieval noise.** OpenAlex relevance ranking was noisy for several queries (e.g. the HEOM query
  returned off-topic records), and arXiv all-word AND queries returned 0 results for 27 long queries.
  Round 3 used shorter queries to compensate.
- **Facts from background knowledge.** A small number of statements in the reports come from the
  auditor's background knowledge, not from this search (for example, restricted-state-space classical
  NMR simulation). They are labelled *background, not retrieved* and are not used as decisive evidence.
- **Recency.** Preprints up to 2026-10 are included. Very recent work (the last weeks) may be missing
  from the indexes.
