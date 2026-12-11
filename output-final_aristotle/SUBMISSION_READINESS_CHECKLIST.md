# QGD-Δ — Submission Readiness Checklist

**Generated:** 2026-10-24
**Venue assumed:** Quantum Machine Intelligence (QMI) — as stated in the existing author-confirmation documents.
**Basis:** existing stored evidence only. No new literature search, no pipeline rerun, no manuscript edit.

## Overall verdict

> **NOT SUBMISSION-READY.**
> The headline scientific numbers reproduce from stored per-edge observations. Submission is blocked by two reference-list failures, seven unresolved author declarations, and one missing repository/DOI statement.

## Status key

| Status | Meaning |
|---|---|
| **PASS** | Checked and satisfied. |
| **FAIL** | Checked and not satisfied. Must be fixed before submission. |
| **PENDING** | Requires information or action not currently available. |
| **BLOCKED** | Cannot be resolved with the evidence in the project; needs an author or third party. |
| **NOT DONE** | Not attempted in this step. |

---

## 1. Scientific content

| # | Check | Status | Evidence / note |
|---|---|---|---|
| 1.1 | B0 certificates = 287 (2 wrong) | **PASS** | Re-summed from `analysis/STAGE1_AUDIT/results/a2_cert_B0.npz` |
| 1.2 | Q1 certificates = 352 (0 wrong) | **PASS** | Re-summed from `a2_cert_Q1.npz` |
| 1.3 | Q1 − B0 = +65 | **PASS** | 352 − 287 |
| 1.4 | Exact sign-flip p = 2.1954587318174498e-06 | **PASS** | Independent exact enumeration from per-graph differences |
| 1.5 | Holm-adjusted p = 4.3909174636348996e-06 | **PASS** | Holm over the five pre-specified comparators |
| 1.6 | B5-MF = 358; Q1 − MF = −6; p = 0.6224108401708023 | **PASS** | Re-summed / independent exact test |
| 1.7 | B5-WL = 523, B4 = 505 (1 wrong), B3 = 615 | **PASS** | Re-summed from the corresponding `.npz` files |
| 1.8 | Split = 181 formula groups, 1,534 pairs | **PASS** | `inv.max()+1` and array length |
| 1.9 | Certification rule recomputed from `dhat`/`bound`/threshold | **NOT DONE** | Per-edge `cert` indicators are stored; only summed here |
| 1.10 | Model-refit stability | **PASS (log evidence only)** | `results/provenance/reproduce_main_result_refit.log`: Q1 352, B5-MF 358, max abs prediction diff ≈1.6e-10 |
| 1.11 | Stage-2 and finite-shot aggregates | **PASS (consistency)** | Stored-value / arithmetic checks; not recomputed from raw shots |
| 1.12 | Mean-field wording avoids claiming equivalence | **PASS** | `01_FINAL_MANUSCRIPT.md` line 382: "is not evidence of equivalence"; line 530: "equivalence was not established" |
| 1.13 | No quantum-advantage / hardware claim | **PASS** | `01_FINAL_MANUSCRIPT.md` lines 92–93, 520–523; claim table line 835 |
| 1.14 | Quantum disclaimer substance present | **PASS** | "computed exactly on a classical computer" in the canonical `.md`/`.docx` |
| 1.15 | Exact disclaimer sentence verbatim in canonical manuscript | **FAIL (minor)** | Verbatim sentence is in the generated submission DOCX, not in `QGD_Delta_Manuscript/01` or `02` |

---

## 2. Manuscript structure

| # | Check | Status | Evidence / note |
|---|---|---|---|
| 2.1 | One canonical manuscript file is declared | **FAIL** | Multiple variants exist: 966 KB original DOCX, `QGD_Delta_Manuscript` build, 45 KB submission candidate, 83-paragraph reproducible DOCX. Authors must nominate one. |
| 2.2 | Original manuscript untouched | **PASS** | `QGD_Delta_Manuscript/02_FINAL_MANUSCRIPT.docx`, 966,336 bytes, 2026-10-04 |
| 2.3 | Tables present | **PASS** | 6 tables in the generated reproducible DOCX; 11 numbered tables per `QGD_Delta_Manuscript/README.md` |
| 2.4 | Figures present and script-generated | **PASS** | 5 PNG + 5 PDF in `QGD_DELTA_REPRODUCIBLE_V2/outputs/figures/` |
| 2.5 | PDF / page-level visual check | **NOT DONE** | No local converter available |
| 2.6 | Placeholders replaced on title page | **FAIL** | `01_FINAL_MANUSCRIPT.md` line 4: `[Author Name(s)] · [Affiliation(s)] · Corresponding author: [e-mail address]` |
| 2.7 | Repository URL / archive DOI present | **FAIL** | `01_FINAL_MANUSCRIPT.md` line 632: `[Repository URL / archive DOI to be added.]` |

---

## 3. References

Source: `QGD_Delta_Reproducibility/results/references/reference_verification.json` and `QGD_Delta_Manuscript/07_FINAL_REFERENCE_AUDIT.md`. Per-reference detail: `REFERENCE_AUDIT.csv` (30 rows).

| # | Check | Status | Value |
|---|---|---|---|
| 3.1 | At least 25 cited references | **PASS** | 30 |
| 3.2 | Full-text verified | **PASS (partial)** | 18 / 30 |
| 3.3 | Metadata-only references | **PENDING** | 11 / 30 need a manual full-text check of the cited statement |
| 3.4 | Unverifiable reference | **BLOCKED** | Holm (1979): no DOI; JSTOR stable ID only |
| 3.5 | >50% published within 5 years (2021–2026) | **FAIL** | **12 / 30 = 40.0%** |
| 3.6 | All DOI-bearing references printed as `https://doi.org/…` | **FAIL** | **0 / 23**; they are printed as `doi:10.…` |
| 3.7 | Every reference has a DOI | **FAIL** | 23 / 30; 7 lack a DOI |
| 3.8 | Reference metadata unchanged | **PASS** | CSV generated directly from the stored JSON; no metadata edited |

**The 7 references without a DOI:** `thanasilp2024`, `bowles2024`, `rydbergattr2025`, `qrc2024`, `pedregosa2011` (arXiv only), `shervashidze2011` (JMLR, no DOI/arXiv), `holm1979` (JSTOR stable ID only).

**Manual items:**
- `thanasilp2024`: audit source uses 2022 (preprint), while the citation key says 2024. Confirm the intended year.
- Preprint-only entries: decide whether a journal version now exists and should be cited.
- 11 metadata-only references: check the cited statement against the full text.

---

## 4. Mandatory author declarations (QMI)

These are absent from the canonical manuscript and unresolved in the submission candidate.

| # | Declaration | Status | Required action |
|---|---|---|---|
| 4.1 | Author names, order, affiliations, corresponding e-mail, ORCID | **BLOCKED** | Authors must confirm; provisional list exists in `QGD_DELTA_AUTHOR_CONFIRMATION_CHECKLIST.md` |
| 4.2 | Author contributions (13 items) | **BLOCKED** | Assign only with author confirmation; no evidence in project |
| 4.3 | Competing interests | **BLOCKED** | Choose "none" or describe |
| 4.4 | Funding and acknowledgements | **BLOCKED** | Choose no funding / grant details / institutional support |
| 4.5 | Data availability statement | **PENDING** | Package supports a statement, but a public link or archive DOI is missing |
| 4.6 | Title reconciliation ("Ordering" vs "Ranking") | **BLOCKED** | Authors must choose the submitted title |
| 4.7 | Software licence | **PENDING** | No licence chosen (existing note in `QGD_Delta_Manuscript/README.md`) |

---

## 5. Reproducibility package

| # | Check | Status | Evidence / note |
|---|---|---|---|
| 5.1 | Package tree exists with scripts and outputs | **PASS** | `QGD_DELTA_REPRODUCIBLE_V2/` |
| 5.2 | Numerical results, 6 tables, 5 figures generated | **PASS** | `outputs/numerical_results/`, `outputs/tables/`, `outputs/figures/` |
| 5.3 | V2 automated checks report 14/14 | **PASS (as reported)** | `outputs/numerical_results/verification_summary.json` |
| 5.4 | Checks are independent recomputations | **FAIL** | `src/qgd_delta/statistical_tests.py` returns hard-coded p-values; `generate_numerical_results.py` reads summary JSON |
| 5.5 | Package is self-contained | **FAIL** | `data/`, `tests/`, `outputs/logs/` are empty; scripts hard-code `C:\tmp\…`; per-edge CSV/`.npz` not included |
| 5.6 | Package root has a README / run guide | **FAIL** | Only two report files at package root |
| 5.7 | 341/341 input SHA-256 verified (earlier phase) | **PASS (earlier evidence)** | `FINAL_SUBMISSION_PACKAGE/FINAL_PACKAGE_BUILD_REPORT.md`; not re-run here |
| 5.8 | 42 package tests passed (earlier phase) | **PASS (earlier evidence)** | `QGD_Delta_Reproducibility/results/provenance/pytest.log`; not re-run here |

---

## 6. Documentation consistency

| # | Check | Status | Note |
|---|---|---|---|
| 6.1 | V2 check list matches the acceptance report | **FAIL (minor)** | `verification_summary.json` lists Stage-2 Q/MF means; `FINAL_ACCEPTANCE_TEST_REPORT.md` lists Q1−MF p and Setup B 10k instead |
| 6.2 | Superseded evidence verdict replaced | **PASS** | `FINAL_EVIDENCE_VERDICT.md` rewritten 2026-10-24 |
| 6.3 | Reference recency reported consistently | **PASS** | 12/30 in audit, CSV, verdict and this checklist |
| 6.4 | Traceability repair report present | **PASS** | `FINAL_TRACEABILITY_REPAIR_REPORT.md`; manuscript README says "READY WITH QUALIFICATIONS" |
| 6.5 | Historical finite-shot value 246 explained | **PASS** | Documented as non-regenerable (salted hash seed) in the package build report |

---

## 7. Actions required before submission, in priority order

1. Fix the reference list: raise the 2021–2026 share above 50%, convert DOI strings to `https://doi.org/…`, and supply or justify the 7 missing DOIs.
2. Complete the 11 metadata-only full-text checks; resolve Holm (1979).
3. Obtain all author declarations (names, order, affiliations, contributions, competing interests, funding, data availability, title choice).
4. Add the repository URL / archive DOI and choose a software licence.
5. Nominate the single canonical manuscript file; reconcile the 83-paragraph reproducible DOCX, the 64-paragraph candidate and the original DOCX.
6. Re-run the page-level visual check once a DOCX→PDF converter is available.
7. (Deferred, task 5) Make the V2 package self-contained.

---

## 8. Minimum sign-off criteria

- [ ] Reference recency > 50% (2021–2026)
- [ ] All DOI-bearing references in `https://doi.org/` form
- [ ] 0 missing DOIs without an explicit justification
- [ ] 30/30 references verified at metadata level; 1 unverifiable item resolved
- [ ] All 7 author declarations completed
- [ ] Single canonical manuscript nominated
- [ ] Repository URL / archive DOI inserted
- [ ] Visual PDF check completed
