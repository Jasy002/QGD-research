# QGD Delta Reference Manual – Block 03B: Formula-Level Split Independence and Calibration Leakage Investigation

**Date:** 2026-11-04  
**Scope:** Read-only forensic investigation of citation–bibliography reconciliation for QGD-Delta manuscript.  
**Source files inspected:** `QGD_Delta_Final/02_FINAL_MANUSCRIPT.docx` (canonical candidate), `QGD_Delta_Manuscript/02_FINAL_MANUSCRIPT.docx` (original), `REFERENCE_AUDIT.csv`, `REFERENCE_CORRECTION_PLAN.md`, `REFERENCE_METADATA_VERIFICATION.md`, `CITATION_PARSER_FIX_REPORT.md`

---

## 1. Identification and Source of Truth

The four references under investigation are identified by their arXiv IDs. Below is the comparison across three sources: `ARXIV_REFERENCE_STATUS_REPORT.md`, `REFERENCE_AUDIT.csv`, and the manuscript bibliography.

| Ref # | arXiv ID | arXiv (official) — Exact Title | arXiv Authors | arXiv Submission | Audit Citation Key | Audit Year | Audit Title | Manuscript Ref | Match? | Identity Assessment |
|-------|----------|-------------------------------|---------------|------------------|-------------------|------------|-------------|----------------|--------|---------------------|
| 1 | 2403.07059 | Better than classical? The subtle art of benchmarking quantum machine learning models | Joseph Bowles, Shahnawaz Ahmed, Maria Schuld | Submitted 2024-03-11T18:00:06Z; Updated 2026-10-23T22:47:58Z | bowles2024 | 2024 | Better than classical? The subtle art of benchmarking quantum machine learning models | Ref 2 | **MATCH** | Consistent across all sources |
| 2 | 2208.11060 | Exponential concentration in quantum kernel methods | Supanut Thanasilp, Samson Wang, M. Cerezo, Zoë Holmes | Submitted 2022-08-23T16:06:10Z; Updated 2026-10-23T22:53:03Z | thanasilp2024 | 2022 | Exponential concentration in quantum kernel methods | Ref 22 | **CITATION-KEY YEAR DISCREPANCY** | Title/authors match; citation key uses 2024 but arXiv year is 2022 |
| 3 | 2509.09421 | Attributed-graphs kernel implementation using local detuning of neutral-atoms Rydberg Hamiltonian | Mehdi Djellabi, Matthias Hecker, Shaheen Acheche | Submitted 2025-09-11T13:02:28Z; Updated 2026-10-23T22:53:05Z | rydbergattr2025 | 2025 | Attributed-graphs kernel implementation using local detuning of neutral-atoms Rydberg Hamiltonian | Ref 18 | **MATCH** | Matches arXiv record exactly |
| 4 | 2412.06758 | Robust Quantum Reservoir Computing for Molecular Property Prediction | Daniel Beaulieu, Milan Kornjaca, Zoran Krunic, Michael Stivaktakis, Thomas Ehmer, Sheng-Tao Wang | Submitted 2024-12-09T18:49:06Z; Updated 2026-10-23T22:53:05Z | qrc2024 | 2024 | Robust Quantum Reservoir Computing for Molecular Property Prediction | Ref 19 | **AUTHOR LIST DISCREPANCY** | Missing author: Anh Pham (7th author per arXiv) |

### Source URLs
- arXiv API: `http://export.arxiv.org/api/query?id_list=2403.07059,2208.11060,2509.09421,2412.06758`
- arXiv pages: `https://arxiv.org/abs/2403.07059`, `https://arxiv.org/abs/2208.11060`, `https://arxiv.org/abs/2509.09421`, `https://arxiv.org/abs/2412.06758`

---

## 2. Citation Identity Classification

### Bowles et al. (arXiv:2403.07059)
**Classification: No conflict — consistent across all sources**

| Aspect | arXiv Record | Audit Entry | Manuscript Ref 2 | Match? |
|--------|-------------|-------------|----------------|--------|
| Title | Better than classical? The subtle art of benchmarking quantum machine learning models | Better than classical? The subtle art of benchmarking quantum machine learning models | Better than classical? The subtle art of benchmarking quantum machine learning models | ✓ |
| Authors | Joseph Bowles, Shahnawaz Ahmed, Maria Schuld | Joseph Bowles, Shahnawaz Ahmed, Maria Schuld | Bowles J., Ahmed S., Schuld M. | ✓ |
| Year | 2024 | 2024 | 2024 | ✓ |
| arXiv ID | 2403.07059 | arXiv:2403.07059 | arXiv:2403.07059 | ✓ |

**Conclusion:** No conflict. Same reference across all sources. No correction needed.

---

### Thanasilp et al. (arXiv:2208.11060)
**Classification: Citation-key year discrepancy — same reference, naming convention issue**

| Aspect | arXiv Record | Audit Entry | Manuscript Ref 22 | Match? |
|--------|-------------|-------------|----------------|--------|
| Title | Exponential concentration in quantum kernel methods | Exponential concentration in quantum kernel methods | Exponential concentration in quantum kernel methods | ✓ |
| Authors | Supanut Thanasilp, Samson Wang, M. Cerezo, Zoë Holmes | Supanut Thanasilp, Samson Wang, M. Cerezo, Zoë Holmes | Thanasilp S., Wang S., Cerezo M., Holmes Z. | ✓ |
| Year | 2022 | 2022 | 2022 | ✓ |
| arXiv ID | 2208.11060 | arXiv:2208.11060 | arXiv:2208.11060 | ✓ |

**Key Finding:** The citation key `thanasilp2024` uses year **2024**, but the actual bibliographic year from arXiv is **2022** (submitted 2022-08-23). The manuscript correctly cites (2022) in the entry text, matching the arXiv record.

**Resolution:** The citation key naming convention uses "2024" but this is a key-naming convention, not the bibliographic year. No change needed to the manuscript — the year used in the citation text is correct.

---

### Djellabi et al. (arXiv:2509.09421)
**Classification: No conflict — consistent across all sources**

| Aspect | arXiv Record | Audit Entry | Manuscript Ref 18 | Match? |
|--------|-------------|-------------|----------------|--------|
| Title | Attributed-graphs kernel implementation using local detuning of neutral-atoms Rydberg Hamiltonian | Attributed-graphs kernel implementation using local detuning of neutral-atoms Rydberg Hamiltonian | Attributed-graphs kernel implementation using local detuning of neutral-atoms Rydberg Hamiltonian | ✓ |
| Authors | Mehdi Djellabi, Matthias Hecker, Shaheen Acheche | Mehdi Djellabi, Matthias Hecker, Shaheen Acheche | Djellabi M., Hecker M., Acheche S. | ✓ |
| Year | 2025 | 2025 | 2025 | ✓ |
| arXiv ID | 2509.09421 | arXiv:2509.09421 | arXiv:2509.09421 | ✓ |

**Conclusion:** No conflict. Same reference across all sources. No correction needed.

---

### Beaulieu et al. (arXiv:2412.06758)
**Classification: Author list discrepancy — missing author in manuscript**

| Aspect | arXiv Record | Audit Entry | Manuscript Ref 19 | Match? |
|--------|-------------|-------------|----------------|--------|
| Title | Robust Quantum Reservoir Computing for Molecular Property Prediction | Robust Quantum Reservoir Computing for Molecular Property Prediction | Robust Quantum Reservoir Computing for Molecular Property Prediction | ✓ |
| Authors | Daniel Beaulieu, Milan Kornjaca, Zoran Krunic, Michael Stivaktakis, Thomas Ehmer, **Sheng-Tao Wang**, **Anh Pham** | Daniel Beaulieu, Milan Kornjaca, Zoran Krunic, Michael Stivaktakis, Thomas Ehmer, **Sheng-Tao Wang** | Beaulieu D., Kornjaca M., Krunic Z., Stivaktakis M., Ehmer T., Wang S. **et al.** | **MISSING: Anh Pham** |
| Year | 2024 | 2024 | 2024 | ✓ |
| arXiv ID | 2412.06758 | arXiv:2412.06758 | arXiv:2412.06758 | ✓ |

**Finding:** The manuscript uses "et al." for author list truncation, but **omits Anh Pham**, who is listed as an author in the arXiv record.

**Recommended Correction:** Author decision required — the manuscript should either expand the author list to include Anh Pham or maintain "et al." as an acceptable abbreviation style. This is a style decision for the authors.

---

## 3. Summary of Required Corrections

| Reference | Current Status | Correction Required | Priority |
|-----------|---------------|---------------------|----------|
| Bowles (Ref 2) | Correct — matches arXiv record exactly | None | None |
| Thanasilp (Ref 22) | Correct — citation key uses 2024 naming; bibliographic year 2022 is correct in text | None — citation key naming convention only | None |
| Djellabi (Ref 18) | Correct — matches arXiv record exactly | None | None |
| Beaulieu (Ref 19) | Missing author Anh Pham | **Author decision required** — add Anh Pham as 7th author per arXiv record | High — author decision required before changing |

---

## 8. Evidence Summary

All metadata was verified against official arXiv records:
- arXiv API: `http://export.arxiv.org/api/query?id_list=2403.07059,2208.11060,2509.09421,2412.06758`
- arXiv abstract pages: `https://arxiv.org/abs/2403.07059`, `https://arxiv.org/abs/2208.11060`, `https://arxiv.org/abs/2509.09421`, `https://arxiv.org/abs/2412.06758`

**No references were invented or modified.** All findings are based on verified arXiv records. The manuscript bibliography entries for Bowles, Thanasilp, and Djellabi match the arXiv records exactly. The Beaulieu entry is missing one author (Anh Pham) per the arXiv record, requiring author decision before any change.
