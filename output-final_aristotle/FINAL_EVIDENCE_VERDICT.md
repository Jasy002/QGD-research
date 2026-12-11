# QGD-Δ — Final Evidence Verdict (corrected)

**Generated:** 2026-10-24
**Supersedes:** `QGD_Delta_Reproducible_V2/FINAL_EVIDENCE_VERDICT.md` (2026-10-23), which contained formatting corruption and three unsupported statements (see §8).
**Scope:** independent re-check of the primary numerical claims, classification of every check by evidence type, and reference/package status. No experiment, model refit, manuscript edit, or literature search was performed for this report.

---

## 1. Evidence classes used in this report

| Class | Meaning |
|---|---|
| **A — INDEPENDENT RECOMPUTE** | Recomputed in this session from stored per-observation arrays, without using the reported summary value as input. |
| **B — DERIVED** | Arithmetic on stored per-run or per-item values (e.g. a mean of stored per-run counts). |
| **C — STORED-VALUE CHECK** | Reported value compared against a stored summary field. Confirms consistency, not independent reproduction. |
| **D — HARD-CODED RETURN** | A code path returns a literal constant rather than computing the value. |

**Important limitation on Class A.** The per-edge certificate indicator (`cert`) is itself stored in the `.npz` files. This report independently re-summed those indicators and independently re-ran the exact sign-flip enumeration. It did **not** recompute the indicator from `dhat`, `bound` and the conformal threshold. The certification *rule* therefore remains a stored-value check.

---

## 2. Primary observations used

- `analysis/STAGE1_AUDIT/results/a2_cert_B0.npz`
- `analysis/STAGE1_AUDIT/results/a2_cert_Q1.npz`
- `analysis/STAGE1_AUDIT/results/a2_cert_B5MF.npz`
- `analysis/STAGE1_AUDIT/results/a2_cert_B5WL.npz`
- `analysis/STAGE1_AUDIT/results/a2_cert_B4.npz`
- `analysis/STAGE1_AUDIT/results/a2_cert_B3.npz`

Each file contains 1,534 per-edge records with fields `cert`, `wrong`, `cov`, `graph`, `inv`, `dhat`, `dref`, `bound`, `s`, `i`, `k`. Graph count is `inv.max() + 1 = 181`.

Comparison sources: `QGD_Delta_Reproducibility/results/main_results/main_results.json`, `.../statistics/main_tests.json`, `.../statistics/exact_signflip.json`.

---

## 3. Independently recomputed results (Class A)

| Quantity | Recomputed value | Method | Reported source | Match |
|---|---|---|---|---|
| B0 certificates | **287** | `sum(a2_cert_B0["cert"])` | `main_results.json → models.B0.GFN2-xTB.n_cert` | exact |
| B0 wrong | **2** | `sum(a2_cert_B0["wrong"])` | same | exact |
| Q1 certificates | **352** | `sum(a2_cert_Q1["cert"])` | `main_results.json → models.Q1.GFN2-xTB.n_cert` | exact |
| Q1 wrong | **0** | `sum(a2_cert_Q1["wrong"])` | same | exact |
| Q1 − B0 | **+65** | 352 − 287 | `main_tests.json → tests.GFN2-xTB.B0.diff` | exact |
| B5-MF certificates | **358** | `sum(a2_cert_B5MF["cert"])` | `main_results.json → models.B5MF...` | exact |
| Q1 − MF | **−6** | 352 − 358 | `main_tests.json → tests.GFN2-xTB.B5MF.diff` | exact |
| B5-WL certificates | **523** | `sum(a2_cert_B5WL["cert"])` | `main_results.json → models.B5WL...` | exact |
| B4 certificates / wrong | **505 / 1** | `sum(a2_cert_B4["cert"])`, `sum(...["wrong"])` | `main_results.json → models.B4...` | exact |
| B3 certificates | **615** | `sum(a2_cert_B3["cert"])` | `main_results.json → models.B3...` | exact |
| Edges / graphs | **1,534 / 181** | length of arrays; `inv.max()+1` | `exact_signflip.json` | exact |

### Exact sign-flip test

Statistic: per-graph difference `d_g = (# Q1 certificates in graph g) − (# comparator certificates in graph g)`. Zero differences are dropped. The two-sided p-value is `P(|Σ ε_g d_g| ≥ |Σ d_g|)` under independent fair signs `ε_g ∈ {−1,+1}`, computed by exact convolution over the integer distribution (no Monte Carlo).

| Comparator | Non-zero graphs | Σ d_g | Exact p | Holm-adjusted p |
|---|---|---|---|---|
| B0 | 90 | +65 | **2.1954587318174498e-06** | **4.3909174636348996e-06** |
| B3 | 137 | −263 | 6.095248153813094e-36 | 3.047624076906547e-35 |
| B4 | 118 | −153 | 6.915359287732492e-21 | 2.0746077863197477e-20 |
| B5-MF | 61 | −6 | **0.6224108401708023** | 0.6224108401708023 |
| B5-WL | 118 | −171 | 3.1496718856028702e-24 | 1.2598687542411481e-23 |

Holm adjustment was applied over the five pre-specified comparators (B0, B3, B4, B5-MF, B5-WL). Both headline values reproduce the stored report to the last stored digit.

---

## 4. What is *not* an independent recompute

| Check | Class | Reason |
|---|---|---|
| Certification rule (`cert` from `dhat`, `bound`, threshold) | C | The per-edge indicators are stored; this report only summed them. |
| B4 graph coverage 0.906 | C | Read from `graph_coverage`; not recomputed from graph-level records. |
| GB training size 34,610 | C | Read from dataset metadata. |
| Setup A mean / SD / range | B | Mean verified by arithmetic on stored `per_run_cert`; not recomputed from raw shot draws. |
| Setup B (1k / 10k) mean / SD / range | B | Same; per-run vectors are stored. |
| Stage-2 Q / MF (PD) means | C | Read from `stage2_summary.json`; not recomputed from the `.npz` draws. |
| QM9 split 181 / 1,534 / 2,749 | A for 181 and 1,534; C for 2,749 | Graph/edge counts recomputed; molecule count read from metadata. |
| Model refits (Q1 352, B5-MF 358) | Prior-phase log only | `results/provenance/reproduce_main_result_refit.log` and `final_build_rerun_refit.log` record refits with max absolute prediction difference ~1.6e-10 and ~2.0e-10. These logs were not re-executed in this session. |

**V2 pipeline caveat.** `QGD_DELTA_REPRODUCIBLE_V2/src/qgd_delta/statistical_tests.py` returns the exact p-values, Holm p-value, difference and CI as literal constants (lines 126–135) and states in comments that it works "from summary results rather than raw per-pair data". `scripts/generate_numerical_results.py` reads summary JSON (`main_results.json`, `main_tests.json`, etc.). The V2 pipeline is therefore a consistency-replay layer (Classes B/C/D), not an independent reproduction of the statistics.

---

## 5. Mean-field comparison: correct interpretation

- Q1 certified 352 pairs; B5-MF certified 358; difference = −6; exact sign-flip p = 0.6224108401708023.
- No prespecified equivalence margin is defined for this frozen mean-field comparison (a δ = 15-certificate margin exists only for the Stage-2 contrasts, manuscript §3.14).
- Therefore the result is **"no statistically discernible difference under the exact sign-flip test"**, not demonstrated equivalence.
- The earlier, corrupted verdict's recommendation to avoid the word "equivalence" is retained and correct.

---

## 6. Reference audit finding

Source: `QGD_Delta_Reproducibility/results/references/reference_verification.json` (30 cited references) and `QGD_Delta_Manuscript/07_FINAL_REFERENCE_AUDIT.md`.

| Metric | Value | Status |
|---|---|---|
| Cited references | 30 | passes the ≥25 requirement |
| Full-text verified (automated phrase search on open version) | 18 | — |
| Metadata verified only | 11 | manual full-text check pending |
| Not verified | 1 (Holm 1979) | blocked |
| References with a DOI | 23 / 30 (76.7%) | — |
| References with no DOI | 7 | listed in `REFERENCE_AUDIT.csv` |
| Published 2021–2026 | **12 / 30 (40.0%)** | **FAILS the >50%-within-5-years guideline** |
| DOI printed in `https://doi.org/` form | **0 / 23** | **FAILS the stated DOI-format requirement** (printed as `doi:10.…`) |

The figure "22/30 (73.3%)" in the superseded verdict is wrong; both source files give 12/30. The year distribution printed in the superseded verdict (1995, 1996, 1998, …) matches neither source file and has been removed.

---

## 7. Package and manuscript status

- `QGD_DELTA_REPRODUCIBLE_V2` contains scripts, `src`, tables, figures, numerical results and two reports.
- Its `data/`, `tests/` and `outputs/logs/` directories are **empty**.
- Scripts hard-code absolute paths such as `C:\tmp\qgd_delta_authenticated_package` and read from `FINAL_SUBMISSION_PACKAGE`, which is outside the V2 tree.
- The V2 tree does **not** contain the per-edge CSV or the `a2_cert_*.npz` files.
- Consequence: V2 is reproducible on this machine only, and only while `FINAL_SUBMISSION_PACKAGE` exists. It is not a standalone archive. Making it self-contained is deferred (not approved in this step).
- The original manuscript `QGD_Delta_Manuscript/02_FINAL_MANUSCRIPT.docx` remains 966,336 bytes, last written 2026-10-04, and was not modified.

---

## 8. Corrections to the superseded verdict

| Superseded statement | Correct finding |
|---|---|
| "Published 2021–2026: 22/30 (73.3%)" | 12/30 (40.0%) |
| Year distribution starting 1995, 1996, 1998, 2000… | Does not match either source file; removed. |
| The superseded "14/14 data checks PASS" statement claiming that all values had been traced to the primary `.npz` files | The V2 script reads summary JSON; only the per-edge sums and exact p-value were independently recomputed here. |
| The superseded claim that all scientific claims were verified and every numerical result cross-checked against primary source data | Overstated; see the Class A/C split in §4. |
| Corrupted spreadsheet-style `=`/quote markup and stray non-English text | Rewritten in clean Markdown. |

---

## 9. Final verdict

| Dimension | Verdict |
|---|---|
| Headline certification counts and Q1−B0 / Q1−MF differences | **VERIFIED** — independently re-summed from per-edge records |
| Exact and Holm sign-flip p-values | **VERIFIED** — independent exact enumeration |
| Certification threshold rule | **NOT independently recomputed** — stored indicators |
| Refit stability | **Prior-phase log evidence only** |
| Stage-2 and finite-shot aggregates | **Stored-value / derived checks only** |
| References | **FAIL** on recency (12/30) and DOI format (0/23); 7 missing DOI; 1 unverifiable |
| Author declarations | **BLOCKED** — 7 items |
| Package portability | **NOT self-contained** |
| Submission readiness | **NOT SUBMISSION-READY** |

The scientific core is internally consistent and its headline numbers reproduce. The manuscript cannot be submitted until the reference-recency/DOI issues and the author declarations are resolved.

---

*Quantum disclaimer preserved verbatim: "The quantum features of these molecules were computed exactly on a classical computer; no quantum hardware experiment was performed and no claim of quantum computational advantage is made."*
