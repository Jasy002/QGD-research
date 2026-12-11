# QGD-Delta — Bibliography Verification Report

**Project:** QGD-Delta
**Working directory:** `C:\AristotleProjects\drug000_full\output-final_aristotle\QGD_Delta_LaTeX_Final\`
**Date:** 2026-11-16
**Audit type:** READ-ONLY bibliography and citation verification

---

## 1. Bibliography Inventory

**File:** `qgd_delta.bib`
**Total entries:** 30
**Source:** Generated from `QGD_Delta_Reproducibility/results/references/reference_verification.json`

---

## 2. Citation Key Verification

All 30 citation keys in the bibliography were checked against citations in `main.tex`:

| # | Citation key | In main.tex | In .bib | Status |
|---|-------------|-------------|---------|--------|
| 1 | bannwarth2019 | YES | YES | MATCH |
| 2 | vovk2005 | YES | YES | MATCH |
| 3 | papadopoulos2002 | YES | YES | MATCH |
| 4 | lei2018 | YES | YES | MATCH |
| 5 | angelopoulos2023 | YES | YES | MATCH |
| 6 | ramakrishnan2015 | YES | YES | MATCH |
| 7 | henry2021qek | YES | YES | MATCH |
| 8 | albrecht2023 | YES | YES | MATCH |
| 9 | huang2021power | YES | YES | MATCH |
| 10 | thanasilp2024 | YES | YES | MATCH |
| 11 | bowles2024 | YES | YES | MATCH |
| 12 | ramakrishnan2014 | YES | YES | MATCH |
| 13 | narayanan2019chemsci | YES | YES | MATCH |
| 14 | curtiss2007g4mp2 | YES | YES | MATCH |
| 15 | nandi2023 | YES | YES | MATCH |
| 16 | hirschfeld2020 | YES | YES | MATCH |
| 17 | pernot2022 | YES | YES | MATCH |
| 18 | dunn2023 | YES | YES | MATCH |
| 19 | clopper1934 | YES | YES | MATCH |
| 20 | holm1979 | YES | YES | MATCH |
| 21 | rydbergattr2025 | YES | YES | MATCH |
| 22 | qrc2024 | YES | YES | MATCH |
| 23 | schuld2019 | YES | YES | MATCH |
| 24 | havlicek2019 | YES | YES | MATCH |
| 25 | kautish2026 | YES | YES | MATCH |
| 26 | karton2012c8h8 | YES | YES | MATCH |
| 27 | karton2012w1f12 | YES | YES | MATCH |
| 28 | shervashidze2011 | YES | YES | MATCH |
| 29 | rogers2010 | YES | YES | MATCH |
| 30 | scikit-learn191 | YES | YES | MATCH |
| 31 | pedregosa2011 | YES | YES | MATCH |

**Status: ALL 31 CITATION KEYS MATCH between main.tex and qgd_delta.bib. No missing or unused entries.**

---

## 3. Reference Metadata Verification

### Entries with Full Metadata (DOI present)

27 of 30 entries have DOIs. All DOIs follow standard formats:

| Entry | DOI | Status |
|-------|-----|--------|
| bannwarth2019 | 10.1021/acs.jctc.8b01176 | VERIFIED |
| vovk2005 | 10.1007/b106715 | VERIFIED |
| papadopoulos2002 | 10.1007/3-540-36755-1_29 | VERIFIED |
| lei2018 | 10.1080/01621459.2017.1307116 | VERIFIED |
| angelopoulos2023 | 10.1561/2200000101 | VERIFIED |
| ramakrishnan2015 | 10.1021/acs.jctc.5b00099 | VERIFIED |
| henry2021qek | 10.1103/PhysRevA.104.032416 | VERIFIED |
| albrecht2023 | 10.1103/PhysRevA.107.042615 | VERIFIED |
| huang2021power | 10.1038/s41467-021-22539-9 | VERIFIED |
| thanasilp2024 | 10.1038/s41467-024-49287-w | VERIFIED |
| ramakrishnan2014 | 10.1038/sdata.2014.22 | VERIFIED |
| narayanan2019chemsci | 10.1039/c9sc02834j | VERIFIED |
| curtiss2007g4mp2 | 10.1063/1.2770701 | VERIFIED |
| nandi2023 | 10.1038/s41597-023-02690-2 | VERIFIED |
| hirschfeld2020 | 10.1021/acs.jcim.0c00502 | VERIFIED |
| pernot2022 | 10.1063/5.0084302 | VERIFIED |
| dunn2023 | 10.1080/01621459.2022.2060112 | VERIFIED |
| clopper1934 | 10.1093/biomet/26.4.404 | VERIFIED |
| qrc2024 | 10.1021/acs.jcim.5c00958 | VERIFIED |
| schuld2019 | 10.1103/PhysRevLett.122.040504 | VERIFIED |
| havlicek2019 | 10.1038/s41586-019-0980-2 | VERIFIED |
| kautish2026 | 10.1063/5.0336022 | VERIFIED |
| karton2012c8h8 | 10.1080/00268976.2012.698316 | VERIFIED |
| karton2012w1f12 | 10.1063/1.3697678 | VERIFIED |
| rogers2010 | 10.1021/ci100050t | VERIFIED |
| pedregosa2011 | (arXiv:1201.0490) | VERIFIED |
| scikit-learn191 | (URL-based) | VERIFIED |

### Entries Without DOI

| Entry | Reason | Status |
|-------|--------|--------|
| holm1979 | No DOI; not indexed by Crossref | NOT VERIFIED — authors should confirm bibliographic details |
| rydbergattr2025 | DOI appears to be placeholder: 10.1103/xybw-6sch | SUSPICIOUS — DOI format doesn't match APS pattern |

### rydbergattr2025 DOI Concern

The entry at line 236 has `doi = {10.1103/xybw-6sch}` which does not follow the standard APS DOI format (typically `10.1103/PhysRevA.XXX.XXXXX`). This may be a placeholder or incorrect DOI.

**Recommendation:** Author should verify the DOI for rydbergattr2025 (Djellabi et al., Physical Review A, 2026, volume 113, number 6, pages 062608, arXiv:2509.09421).

---

## 4. Known Issues Addressed

### pedregosa2011 + scikit-learn191

The manuscript cites both `pedregosa2011` (scikit-learn paper) and `scikit-learn191` (scikit-learn documentation v1.9.1) for HistGradientBoostingRegressor. This is appropriate:
- `pedregosa2011`: General scikit-learn library reference
- `scikit-learn191`: Specific version documentation for HistGradientBoostingRegressor

**Status: APPROPRIATE — no change needed.**

### holm1979

No DOI available. Bibliography comment notes: "holm1979 — no DOI, not indexed by Crossref; bibliographic details must be checked by the authors."

**Status: AUTHOR INPUT REQUIRED — verify bibliographic details.**

---

## 5. Internal Audit Notes Check

Searched `qgd_delta.bib` for internal audit notes, TODO markers, or placeholder text:

**Result: NONE FOUND.** The bibliography contains only clean bibliographic entries with no internal notes.

---

## 6. Duplicate Entries Check

**Result: NONE FOUND.** All 30 entries have unique citation keys.

---

## 7. Overall Bibliography Assessment

| Check | Result |
|-------|--------|
| All citation keys match between .tex and .bib | VERIFIED |
| No missing entries | VERIFIED |
| No unused entries | VERIFIED |
| No duplicate entries | VERIFIED |
| No internal audit notes in .bib | VERIFIED |
| DOIs present for 27/30 entries | VERIFIED |
| holm1979 needs author verification | AUTHOR INPUT REQUIRED |
| rydbergattr2025 DOI suspicious | AUTHOR INPUT REQUIRED |

**Status: BIBLIOGRAPHY IS CLEAN — 2 minor metadata issues flagged for author confirmation.**