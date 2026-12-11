# QGD-Δ — Final Completion Report

**Generated:** 2026-10-24
**Project:** `C:\AristotleProjects\drug000_full\output-final_aristotle\`
**Reproducibility package:** `C:\tmp\qgd_delta_authenticated_package\QGD_DELTA_REPRODUCIBLE_V2\`
**Scope of this session:** approved tasks 1–4 only (reference CSV, readiness checklist, corrected evidence verdict, completion report). Task 5 (self-contained package) was **not** started.

---

## 1. Executive summary

The previous run had already built and executed the V2 reproducibility pipeline, produced the numerical results, six tables, ten figure files and a reproducible DOCX, and written two reports. It stopped before producing three of the four final deliverables; the fourth (`FINAL_EVIDENCE_VERDICT.md`) was written in a corrupted form and contained unsupported statements.

This session:

1. rebuilt `REFERENCE_AUDIT.csv` from the stored verification JSON;
2. wrote `SUBMISSION_READINESS_CHECKLIST.md`;
3. replaced the corrupted `FINAL_EVIDENCE_VERDICT.md` with a corrected, evidence-classified version;
4. wrote this completion report;
5. independently re-verified the headline certification counts, the Q1−B0 and Q1−MF differences, and the exact/Holm sign-flip p-values from the stored per-edge arrays.

**Result:** the scientific core reproduces exactly. The manuscript is **NOT SUBMISSION-READY** because of reference-recency and DOI-format failures, seven unresolved author declarations, and a missing repository/DOI statement.

---

## 2. State recovered at resumption

### 2.1 Already complete before this session

| Work | Evidence | Timestamp |
|---|---|---|
| Isolated reproduction package built; 341/341 input files SHA-256 matched | `FINAL_SUBMISSION_PACKAGE/FINAL_PACKAGE_BUILD_REPORT.md`, `SHA256_MANIFEST.csv` | 2026-10-23 01:25 |
| Five-step reproducibility audit (193/193, 11/11, 55/55, 4/4 + 6/6) | `FINAL_SUBMISSION_PACKAGE/STEP1…STEP5_*.md` | 2026-10-22 |
| Deep re-execution logs (Q1 refit 352, B5-MF refit 358, 193/193 and 201/201 checks) | `QGD_Delta_Reproducibility/results/provenance/reproduce_main_result_refit.log`, `final_build_rerun_refit.log` | earlier phase |
| 42 package tests passed | `QGD_Delta_Reproducibility/results/provenance/pytest.log` | earlier phase |
| V2 pipeline executed (numerical results, 14 checks, 6 tables, 5 PNG + 5 PDF figures, DOCX) | `QGD_DELTA_REPRODUCIBLE_V2/outputs/` | 2026-10-23 04:42–04:54 |
| Acceptance test report | `QGD_DELTA_REPRODUCIBLE_V2/FINAL_ACCEPTANCE_TEST_REPORT.md` | 2026-10-23 04:56 |
| Author-confirmation checklist | `C:\tmp\qgd_delta_authenticated_package\QGD_DELTA_AUTHOR_CONFIRMATION_CHECKLIST.md` | 2026-10-23 02:54 |
| Traceability repair complete | `FINAL_TRACEABILITY_REPAIR_REPORT.md`; `QGD_Delta_Manuscript/README.md` | 2026-10-21 |

### 2.2 Missing or defective at resumption

| Deliverable | State found |
|---|---|
| `FINAL_COMPLETION_REPORT.md` | absent |
| `SUBMISSION_READINESS_CHECKLIST.md` | absent |
| `REFERENCE_AUDIT.csv` | absent |
| `FINAL_EVIDENCE_VERDICT.md` | present but corrupted (spreadsheet-style `=`/quote markup, stray non-English text) and contained an incorrect year distribution, an incorrect "22/30 (73.3%)" recency figure, and an overstated claim that all values were traced to primary `.npz` files |

---

## 3. Work performed in this session

### 3.1 Independent recomputation (read-only)

Inputs: `analysis/STAGE1_AUDIT/results/a2_cert_{B0,Q1,B5MF,B5WL,B4,B3}.npz` (1,534 per-edge records each, 181 graphs).

| Quantity | Recomputed | Reported | Match |
|---|---|---|---|
| B0 certificates / wrong | 287 / 2 | 287 / 2 | exact |
| Q1 certificates / wrong | 352 / 0 | 352 / 0 | exact |
| Q1 − B0 | +65 | +65 | exact |
| B5-MF certificates | 358 | 358 | exact |
| Q1 − MF | −6 | −6 | exact |
| B5-WL / B4 / B3 certificates | 523 / 505 / 615 | 523 / 505 / 615 | exact |
| Exact sign-flip p (Q1 vs B0) | 2.1954587318174498e-06 | 2.1954587318174498e-06 | exact |
| Holm-adjusted p | 4.3909174636348996e-06 | 4.3909174636348996e-06 | exact |
| Q1 vs MF exact p | 0.6224108401708023 | 0.6224108401708023 | exact |

**Method:** summed the stored per-edge `cert` and `wrong` indicators; formed per-graph differences; applied an exact two-sided sign-flip test by integer convolution over the per-graph differences (zero differences dropped); applied Holm over the five pre-specified comparators.

**Limitation:** the per-edge certificate indicator is itself stored. The certification *rule* was not recomputed from `dhat`, `bound` and the conformal threshold.

### 3.2 Commands run

Read-only inventory and inspection:

```powershell
Get-ChildItem -Recurse ... | Sort-Object LastWriteTime -Descending
Get-Content ...            # reports and JSON logs
Select-String ...          # locate deliverables, claims, placeholders
```

Numerical recomputation (no files written):

```powershell
python -c "import numpy as np, os; ...  # sum a2_cert_*.npz cert/wrong; compare graph order"
python -c "import numpy as np; from fractions import Fraction; ...  # exact sign-flip DP + Holm"
```

Reference data extraction and CSV generation:

```powershell
python -c "import json; ...  # count years, DOI presence, verification status"
python C:\Users\Jasmine\AppData\Local\Temp\opencode\gen_ref_audit.py
```

The generator reads, and does not alter, `results/references/reference_verification.json` and `QGD_Delta_Manuscript/07_FINAL_REFERENCE_AUDIT.md`, and writes `REFERENCE_AUDIT.csv`.

### 3.3 Deliverables produced

| # | File | Basis |
|---|---|---|
| 1 | `REFERENCE_AUDIT.csv` | Generated directly from the 30-entry `reference_verification.json`, ordered and annotated with the citation-order sections from `07_FINAL_REFERENCE_AUDIT.md` |
| 2 | `SUBMISSION_READINESS_CHECKLIST.md` | Existing evidence plus the recomputations above; includes the failed recency and DOI-format checks |
| 3 | `FINAL_EVIDENCE_VERDICT.md` | Corrected replacement; classifies every check as independent recompute / derived / stored-value / hard-coded |
| 4 | `FINAL_COMPLETION_REPORT.md` | This file |

Copies of the corrected verdict were also written to the V2 package root (see §3.4).

### 3.4 Package copy

`C:\tmp\qgd_delta_authenticated_package\QGD_DELTA_REPRODUCIBLE_V2\FINAL_EVIDENCE_VERDICT.md` was replaced with the corrected verdict. The supporting `REFERENCE_AUDIT.csv`, `SUBMISSION_READINESS_CHECKLIST.md` and `FINAL_COMPLETION_REPORT.md` were copied there as well, so the package root is internally consistent.

---

## 4. Reference audit summary

Full per-reference detail is in `REFERENCE_AUDIT.csv`.

| Metric | Value |
|---|---|
| Cited references | 30 |
| Full-text verified | 18 |
| Metadata verified only | 11 |
| Not verified | 1 (Holm 1979) |
| With DOI | 23 / 30 (76.7%) |
| Without DOI | 7 |
| Published 2021–2026 | 12 / 30 (40.0%) — **fails >50%** |
| DOI printed as `https://doi.org/…` | 0 / 23 — **fails the format requirement** |

No reference metadata was edited. The seven without a DOI and the 11 metadata-only entries are flagged for manual verification in the CSV.

---

## 5. Incomplete work

| Item | State | Reason |
|---|---|---|
| Task 5: self-contained V2 package | **Not started** | Explicitly deferred pending separate approval |
| Page-level PDF visual check | Not done | No local DOCX→PDF converter |
| Certification rule recomputation from `dhat`/`bound` | Not done | Out of approved scope; indicators are stored |
| Re-execution of the full V2 pipeline | Not done | Not required and explicitly excluded |
| 11 metadata-only reference full-text checks | Not done | Requires reading external full texts |
| Stage-2 / finite-shot recomputation from raw draws | Not done | Stored-value checks only |

---

## 6. Author-blocked items

1. Author names, order, affiliations, corresponding e-mail, ORCID.
2. Thirteen author-contribution roles.
3. Competing-interests declaration.
4. Funding and acknowledgements.
5. Data-availability arrangement and public repository link / archive DOI.
6. Title reconciliation: "Ordering" (working title) vs "Ranking" (stored draft).
7. Software licence.
8. Holm (1979) bibliographic verification (no registry record).

These cannot be resolved from the project evidence and were not fabricated.

---

## 7. Validation

All four deliverables were validated after writing:

| Check | Result |
|---|---|
| All four files exist and are non-empty at the project root | **PASS** |
| UTF-8 decoding; no replacement characters; no spreadsheet-style `=`/quote corruption; no stray CJK text | **PASS** |
| `REFERENCE_AUDIT.csv` parses as CSV with 30 unique rows and the expected 20 columns | **PASS** |
| CSV counts: 23 DOI, 7 no DOI, 12 recent, 0 `https://doi.org/` | **PASS** |
| CSV year / DOI / verification status match `reference_verification.json` for all 30 rows | **PASS** |
| Every CSV row has a non-empty `cited_in_sections` value | **PASS** |
| Headline numbers in the three Markdown files agree with the recomputed values | **PASS** |
| Reference figures agree across CSV, checklist and verdict (30 / 23 / 7 / 12 / 0) | **PASS** |
| No statement claims the certification indicators were recomputed from `dhat`/`bounds` | **PASS** |
| No statement claims the whole V2 pipeline independently reproduces every value | **PASS** |
| The superseded "22/30 (73.3%)" figure is not presented as a current finding (it appears only where the old claim is explicitly labelled as incorrect) | **PASS** |
| Original manuscript unchanged: 966,336 bytes, SHA-256 `F3AF0DF143715A7277F4B8E8E668EB41C5997E3393A64F1669BBAF534DF51FF1` | **PASS** |

---

## 8. Files written

Project root (`C:\AristotleProjects\drug000_full\output-final_aristotle\`):

- `REFERENCE_AUDIT.csv`
- `SUBMISSION_READINESS_CHECKLIST.md`
- `FINAL_EVIDENCE_VERDICT.md`
- `FINAL_COMPLETION_REPORT.md`

Package root (`C:\tmp\qgd_delta_authenticated_package\QGD_DELTA_REPRODUCIBLE_V2\`):

- `FINAL_EVIDENCE_VERDICT.md` (replaced)
- `REFERENCE_AUDIT.csv` (copy)
- `SUBMISSION_READINESS_CHECKLIST.md` (copy)
- `FINAL_COMPLETION_REPORT.md` (copy)

### Files deliberately not modified

- `QGD_Delta_Manuscript/02_FINAL_MANUSCRIPT.docx` (and every other manuscript variant)
- any file under `analysis/`, `QGD_Delta_Reproducibility/results/`, or `QGD_DELTA_REPRODUCIBLE_V2/outputs/`
- `QGD_Delta_Reproducibility/results/references/reference_verification.json`
- the V2 scripts and source code

---

## 9. Next actions (awaiting separate approval)

1. **Task 5** — make `QGD_DELTA_REPRODUCIBLE_V2` self-contained: relative paths, include the per-edge CSV and `.npz`, add tests, add `outputs/logs/`, add a README/run guide.
2. Fix the reference list (recency, DOI format, seven missing DOIs) and complete the 11 metadata-only checks.
3. Collect the seven author declarations and the repository/DOI statement.
4. Nominate a single canonical manuscript file.
5. Perform the DOCX→PDF visual check when a converter is available.

---

*Quantum disclaimer: "The quantum features of these molecules were computed exactly on a classical computer; no quantum hardware experiment was performed and no claim of quantum computational advantage is made."*
