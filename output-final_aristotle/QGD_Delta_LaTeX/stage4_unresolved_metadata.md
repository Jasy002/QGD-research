# QGD-Delta — Stage 4 Unresolved Metadata

**Project:** `QGD_Delta_LaTeX/`  
**Date:** 2026-11-15  
**Status:** Items below could not be verified or resolved by the auditor. No guessing or invention was performed.

---

## U-1: thanasilp2024 — Journal version status

**Current .bib entry:** Preprint, arXiv:2208.11060, year 2022  
**Task suggestion:** Nature Communications, volume 15, article 5200 (2024), DOI: 10.1038/s41467-024-49287-w  
**Auditor status:** Could not independently verify. No web access to publisher records.  
**Action:** Left unchanged as preprint. Author should verify against Nature Communications website or Crossref.  
**Recorded in:** `stage4_reference_verification.csv`

---

## U-2: qrc2024 — Journal version status and complete author list

**Current .bib entry:** Preprint, arXiv:2412.06758, year 2024  
**Author field:** `Beaulieu, D. and Kornjaca, M. and Krunic, Z. and Stivaktakis, M. and Ehmer, T. and Wang, S. et al.` (contains literal "et al.")  
**Task suggestion:** Journal of Chemical Information and Modeling, 65(16), 8475–8485 (2025), DOI: 10.1021/acs.jcim.5c00958  
**Auditor status:** Could not independently verify journal version or complete author list. No web access.  
**Action:** Left unchanged as preprint with "et al." in author field. Author should verify against ACS Publications or Crossref.  
**Recorded in:** `stage4_reference_verification.csv`

---

## U-3: rydbergattr2025 — Journal version status and complete author list

**Current .bib entry:** Preprint, arXiv:2509.09421, year 2025  
**Task suggestion:** Physical Review A, 113, 062608 (2026), DOI: 10.1103/xybw-6sch  
**Auditor status:** Could not independently verify journal version. No web access to APS records.  
**Action:** Left unchanged as preprint. Author should verify against APS or Crossref.  
**Recorded in:** `stage4_reference_verification.csv`

---

## U-4: holm1979 — Bibliographic verification

**Current .bib entry:** Holm, S. (1979). A simple sequentially rejective multiple test procedure. Scandinavian Journal of Statistics, 6, 65–70. JSTOR: 10.2307/4615733.  
**Verification note removed from .bib** (per Task 2 and Task 7).  
**Auditor status:** Bibliographic details match the well-known Holm (1979) record, but auditor could not independently access JSTOR stable record 4615733. Issue number (2) not added — could not verify.  
**Action:** Entry left with journal, volume, pages, year matching known record. Author should confirm against Scandinavian Journal of Statistics or JSTOR.  
**Recorded in:** `stage4_reference_verification.csv`

---

## U-5: BibTeX author fields containing literal "et al."

**Affected entries:** albrecht2023, huang2021power, qrc2024, havlicek2019, pedregosa2011  
**Problem:** Literal "et al." in BibTeX author fields will render as part of an author name rather than being interpreted as "and others" by the bibliography style.  
**Auditor status:** Cannot replace with complete author lists — no web access to verify complete author rosters. Safety rule: "Do not guess missing authors."  
**Action:** Left unchanged. Author should obtain complete author lists from publisher/arXiv records and replace " et al." with proper `and`-separated author names.  
**Recorded in:** `stage4_reference_verification.csv`

---

## U-6: Bowles et al. (2024) — Journal version status

**Current .bib entry:** Preprint, arXiv:2403.07059, year 2024  
**Auditor status:** Could not verify whether a peer-reviewed journal version exists. No web access.  
**Action:** Left unchanged as preprint. Per safety rule: "Do not manufacture a journal publication." Author should check for journal version.  
**Recorded in:** `stage4_reference_verification.csv`

---

## U-7: pedregosa2011 — HistGradientBoosting citation

**Resolution:** Citation clarified in `main.tex` line 160. Changed from "histogram gradient boosting \cite{pedregosa2011}" to "histogram gradient boosting (scikit-learn \texttt{HistGradientBoostingRegressor}; general scikit-learn library reference \cite{pedregosa2011})".  
**Evidence:** Source code `analysis/QML/scripts/qml_main.py` line 58 and `analysis/QML/scripts/qml_external.py` line 148 use `from sklearn.ensemble import HistGradientBoostingRegressor`. `requirements.txt` pins `scikit-learn==1.9.1`.  
**Note:** pedregosa2011 (scikit-learn JMLR 2011) predates HistGradientBoostingRegressor (added to scikit-learn ~2019). pedregosa2011 is correctly retained as the general scikit-learn library reference.  
**Recorded in:** `stage4_bibliography_change_log.md`, `stage4_reference_verification.csv`

---

## U-8: 133,055 dataset count — Verified

**Status:** VERIFIED by project evidence.  
**Evidence:** `analysis/STAGE1_AUDIT/results/a0_data_provenance.json` shows `n_inner_join: 133055`, `rows_dropped_by_join: 0`, `n_committed: 133055`. `QGD_Delta_Reproducibility/data/README.md` line 23 confirms "133,055 molecules; 0 rows dropped".  
**Manuscript wording:** Already accurate — "MultiXC-QM9 ... was inner-joined with the QM9-G4(MP2) data ... on the QM9 index, giving 133,055 molecules ... (no molecule dropped)".  
**Action:** No change needed. Count is confirmed as the result of the project's inner join operation with 0 rows dropped.

---

## Summary of Unresolved Items

| ID | Item | Severity | Required Action |
|----|------|----------|-----------------|
| U-1 | thanasilp2024 journal version | Medium | Verify against Nature Communications / Crossref |
| U-2 | qrc2024 journal version + authors | Medium | Verify against ACS / Crossref; complete author list |
| U-3 | rydbergattr2025 journal version | Medium | Verify against APS / Crossref |
| U-4 | holm1979 issue number + JSTOR access | Medium | Verify issue number against JSTOR 4615733 |
| U-5 | "et al." in 5 author fields | High | Obtain complete author lists; fix BibTeX formatting |
| U-6 | Bowles 2024 journal version | Low | Verify if journal version exists |
| U-7 | pedregosa2011 citation | Resolved | Fixed in main.tex (see change log) |
| U-8 | 133,055 count | Resolved | Verified by a0_data_provenance.json |