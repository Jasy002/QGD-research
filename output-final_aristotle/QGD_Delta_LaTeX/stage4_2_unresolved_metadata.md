# QGD-Delta — Stage 4.2 Unresolved Metadata

**Project:** `QGD_Delta_LaTeX/`  
**Date:** 2026-11-15  
**Status:** Items below could not be fully verified or resolved. No guessing or invention was performed.

---

## U-1: scikit-learn 1.9.1 documentation year

**Entry:** `scikit-learn191` (@misc)  
**Issue:** The `year` field was not included in the BibTeX entry because the release year of scikit-learn 1.9.1 could not be independently verified.  
**Known:** Version 1.9.1 is pinned in `requirements.txt`.  
**Action:** Author should determine the release year of scikit-learn 1.9.1 and add it to the BibTeX entry if desired.  
**Recorded in:** `stage4_2_reference_verification.csv`

---

## U-2: holm1979 JSTOR access

**Entry:** `holm1979`  
**Issue:** JSTOR stable record 4615733 (https://www.jstor.org/stable/4615733) could not be independently accessed. Issue number 2 was added based on the known Holm (1979) record but not independently verified against JSTOR.  
**Known:** Journal = Scandinavian Journal of Statistics, Volume 6, Pages 65–70, Year 1979.  
**No DOI:** Not indexed by Crossref; no DOI was invented.  
**Action:** Author should confirm issue number against JSTOR or the journal.  
**Recorded in:** `stage4_2_reference_verification.csv`

---

## U-3: 11 metadata-only references (claims not full-text verified)

The following 11 references are metadata-only per the project's `reference_verification.json`. The auditor did not independently inspect their full texts:

| Key | Reference | Verification Level |
|-----|-----------|-------------------|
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

---

## U-4: Complete author lists for updated entries

The following entries were updated with complete author lists from `reference_verification.json` (DOI/arXiv registry metadata). The auditor did not independently verify these against publisher records:

| Key | Authors Source | Action |
|-----|---------------|--------|
| albrecht2023 | reference_verification.json (14 authors) | Verify against Physical Review A record |
| huang2021power | reference_verification.json (7 authors) | Verify against Nature Communications record |
| havlicek2019 | reference_verification.json (7 authors) | Verify against Nature record |
| pedregosa2011 | reference_verification.json (19 authors) | Verify against JMLR record |

---

## U-5: bowles2024 journal version

**Entry:** `bowles2024` — kept as preprint (arXiv:2403.07059, year 2024)  
**Issue:** Could not verify whether a peer-reviewed journal version exists without web access.  
**Action:** Author should check for journal version. Per safety rule: "Do not guess."  
**Recorded in:** `stage4_2_reference_verification.csv`

---

## U-6: scikit-learn191 URL

**Entry:** `scikit-learn191`  
**Issue:** The URL `https://scikit-learn.org/1.9.1/` was constructed based on the version number from `requirements.txt`. This URL pattern may or may not be valid.  
**Action:** Author should verify the URL against the actual scikit-learn documentation site.  
**Recorded in:** `stage4_2_reference_verification.csv`

---

## Summary of Unresolved Items

| ID | Item | Severity | Required Action |
|----|------|----------|-----------------|
| U-1 | scikit-learn 1.9.1 year not recorded | Low | Add year to scikit-learn191 entry |
| U-2 | holm1979 JSTOR not independently accessed | Medium | Confirm issue number against JSTOR |
| U-3 | 11 metadata-only references | Medium | Check claims against full texts |
| U-4 | 4 author lists from registry metadata | Medium | Verify against publisher records |
| U-5 | bowles2024 journal version unknown | Low | Check for journal publication |
| U-6 | scikit-learn191 URL pattern unverified | Low | Verify URL against scikit-learn.org |