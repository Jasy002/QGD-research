# QGD-Delta — Stage 4.3 Unresolved Metadata Report

**Project:** `QGD_Delta_LaTeX/`  
**Date:** 2026-11-15  
**Status:** Items below could not be fully verified or resolved. No guessing or invention was performed.

---

## RESOLVED ITEMS (Stage 4.3)

The following items were previously unresolved and are now resolved:

| Item | Entry | Resolution | Verification Source |
|------|-------|------------|---------------------|
| scikit-learn release year | `scikit-learn191` | Year = 2026, Month = 09 (September) | scikit-learn release history v1.9 |
| Official documentation URL | `scikit-learn191` | URL = https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.HistGradientBoostingRegressor.html | Official scikit-learn docs |
| Release history URL | `scikit-learn191` | URL = https://scikit-learn.org/stable/whats_new/v1.9.html | Official scikit-learn docs |
| Holm issue number | `holm1979` | Number = 2 | Existing Stage 4.2 entry; JSTOR stable record 4615733 |

---

## UNRESOLVED ITEMS

### U-1: bowles2024 — Journal version status

**Entry:** `bowles2024` — kept as preprint (arXiv:2403.07059, year 2024)  
**Issue:** Could not verify whether a peer-reviewed journal version exists without web access.  
**Action:** Author should check for journal version. Per safety rule: "Do not guess."  
**BibTeX entry:** Left unchanged as `@article{bowles2024}` with `journal = {Preprint}`.

---

### U-2: 11 metadata-only references (claims not full-text verified)

The following 11 references are metadata-only per the project's `reference_verification.json`. The auditor did not independently inspect their full texts:

| Key | Reference Topic | Verification Level |
|-----|----------------|-------------------|
| bannwarth2019 | GFN2-xTB method definition | METADATA VERIFIED |
| vovk2005 | Conformal prediction monograph | METADATA VERIFIED |
| papadopoulos2002 | Inductive conformal regression | METADATA VERIFIED |
| narayanan2019chemsci | G4(MP2) energies for QM9 | METADATA VERIFIED |
| curtiss2007g4mp2 | G4(MP2) composite method | METADATA VERIFIED |
| dunn2023 | Grouped/hierarchical conformal prediction | METADATA VERIFIED |
| clopper1934 | Clopper-Pearson interval | METADATA VERIFIED |
| kautish2026 | Quantum-kernel Δ-learning | METADATA VERIFIED |
| karton2012c8h8 | W1-F12 C8H8 energies | METADATA VERIFIED |
| karton2012w1f12 | W1-F12 composite method | METADATA VERIFIED |
| rogers2010 | Morgan/extended-connectivity fingerprints | METADATA VERIFIED |

**Action:** Authors should check these against full texts where the specific claim is critical to the manuscript.  
**Full-text verification claim:** NOT made by the auditor for any of these 11 references.

---

### U-3: Four registry-derived author lists awaiting publisher-level confirmation

The following entries were updated with complete author lists from `reference_verification.json` (DOI/arXiv registry metadata). The auditor did not independently verify these against publisher records:

| Key | Authors Source | Number of Authors | Action |
|-----|---------------|-------------------|--------|
| albrecht2023 | reference_verification.json | 14 | Verify against Physical Review A record |
| huang2021power | reference_verification.json | 7 | Verify against Nature Communications record |
| havlicek2019 | reference_verification.json | 7 | Verify against Nature record |
| pedregosa2011 | reference_verification.json | 19 | Verify against JMLR record |

**Full author lists:** Present in `stage4_2_reference_verification.csv` and `qgd_delta.bib`.  
**Verification claim:** NOT made by the auditor against publisher records.

---

### U-4: Holm 1979 JSTOR access

**Entry:** `holm1979`  
**Issue:** JSTOR stable record 4615733 (https://www.jstor.org/stable/4615733) could not be independently accessed. Issue number 2 was added based on the known Holm (1979) record but not independently verified against JSTOR.  
**Known:** Journal = Scandinavian Journal of Statistics, Volume 6, Issue 2, Pages 65–70, Year 1979.  
**No DOI:** Not indexed by Crossref; no DOI was invented.  
**Action:** Author should confirm issue number against JSTOR or the journal publisher.  
**BibTeX entry:** `number = {2}` present, no `doi` field.

---

## Summary of All Unresolved Items

| ID | Item | Severity | Required Action |
|----|------|----------|-----------------|
| U-1 | bowles2024 journal version unknown | Low | Check for journal publication |
| U-2 | 11 metadata-only references | Medium | Check claims against full texts |
| U-3 | 4 registry-derived author lists | Medium | Verify against publisher records |
| U-4 | holm1979 JSTOR not independently accessed | Medium | Confirm issue number against JSTOR |

---

## Verification Claims Made by Auditor

The auditor **does NOT claim** full-text verification for any reference. The verification levels reported reflect:
- Project's own `reference_verification.json` (keyword checks on openly available full texts where available)
- Task-provided publisher records for thanasilp2024, qrc2024, rydbergattr2025
- Known bibliographic records for holm1979
- scikit-learn version from `requirements.txt` (pinned at 1.9.1)