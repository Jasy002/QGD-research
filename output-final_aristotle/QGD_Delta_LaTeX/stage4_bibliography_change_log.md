# QGD-Delta — Stage 4 Bibliography Change Log

**Project:** `QGD_Delta_LaTeX/` (read-only copy of original project assets; no original files modified)  
**Date:** 2026-11-15  
**Bibliography style:** `unsrtnat` (natbib)  
**Backup location:** `QGD_Delta_LaTeX/stage4_backup/` (SHA-256 manifest below)

---

## Pre-edit SHA-256 Manifest

| File | SHA-256 |
|------|---------|
| `main.tex` (backup) | 80EBB363FB86457C10BB9F1BC1F2CCE6D1DE1D6CAACA300B3497DEADBF132A4D |
| `qgd_delta.bib` (backup) | 92D931911C39C7B2847419B1ECE4AC0E841F95DECE5AE9D7C35F45C498E529AD |

---

## Changes Made

### Change 1 — pedregosa2011 citation in main.tex (TASK 4)

| Aspect | Original Value | Revised Value |
|--------|---------------|---------------|
| File | `QGD_Delta_LaTeX/main.tex`, line 160 | `QGD_Delta_LaTeX/main.tex`, line 160 |
| Citation text | `histogram gradient boosting \cite{pedregosa2011}` | `histogram gradient boosting (scikit-learn \texttt{HistGradientBoostingRegressor}; general scikit-learn library reference \cite{pedregosa2011})` |
| Verification source | Source code: `analysis/QML/scripts/qml_main.py` line 58, `analysis/QML/scripts/qml_external.py` line 148; `requirements.txt` line 7 (`scikit-learn==1.9.1`) | Same |
| Reason | pedregosa2011 (scikit-learn JMLR 2011) does not describe HistGradientBoostingRegressor (added to scikit-learn ~2019). Citing it as the source for HistGradientBoosting was inaccurate. | Clarifies pedregosa2011 is the general scikit-learn library reference, not the HistGradientBoosting-specific source. |
| Affects bibliography formatting | No | No |
| Affects manuscript wording | Yes (minimal clarifying addition) | Yes |

### Change 2 — Verification notes removed from qgd_delta.bib (TASK 7)

| Aspect | Original Value | Revised Value |
|--------|---------------|---------------|
| File | `QGD_Delta_LaTeX/qgd_delta.bib`, all 30 entries | `QGD_Delta_LaTeX/qgd_delta.bib`, all 30 entries |
| `note` field | Contained `Verification: ...` text in 29 of 30 entries | Removed from all entries |
| Verification source | `QGD_Delta_Reproducibility/results/references/reference_verification.json` | Preserved in `stage4_reference_verification.csv` and `stage4_unresolved_metadata.md` |
| Reason | Submission-facing .bib should not contain internal verification metadata | Clean bibliography for submission |
| Affects bibliography formatting | No (notes were informational only) | No |
| Affects manuscript wording | No | No |

### Change 3 — holm1979 note removed (TASK 2)

| Aspect | Original Value | Revised Value |
|--------|---------------|---------------|
| File | `QGD_Delta_LaTeX/qgd_delta.bib`, holm1979 entry | `QGD_Delta_LaTeX/qgd_delta.bib`, holm1979 entry |
| `note` field | `Verification: NOT VERIFIED --- no DOI, not indexed by Crossref; bibliographic details must be checked by the authors. JSTOR stable identifier: 10.2307/4615733 (not a DOI).` | Removed |
| Verification source | JSTOR stable record: https://www.jstor.org/stable/4615733 (provided in task instructions; not independently accessed) | Same |
| Reason | Bibliographic details (Scandinavian Journal of Statistics, 6, 65–70, 1979) match the known Holm (1979) record | Removes misleading "unverified" flag; uncertainty recorded in unresolved metadata |
| Affects bibliography formatting | No | No |
| Affects manuscript wording | No | No |

---

## Changes NOT Made (with reasons)

| Item | Reason |
|------|--------|
| `thanasilp2024` journal update (Nat. Commun. 15, 5200, 2024, DOI 10.1038/s41467-024-49287-w) | Cannot independently verify publisher record without web access. Left unchanged as preprint. Recorded in unresolved metadata. |
| `qrc2024` journal update (JCIM 65(16), 8475–8485, 2025, DOI 10.1021/acs.jcim.5c00958) | Cannot independently verify publisher record or complete author list without web access. Left unchanged as preprint. Recorded in unresolved metadata. |
| `rydbergattr2025` journal update (Phys. Rev. A 113, 062608, 2026, DOI 10.1103/xybw-6sch) | Cannot independently verify publisher record or complete author list without web access. Left unchanged as preprint. Recorded in unresolved metadata. |
| Holm (1979) issue number (2) added | Cannot independently verify issue number from JSTOR without web access. Volume and pages already match known record. |
| Author-field "et al." removal (albrecht2023, huang2021power, qrc2024, havlicek2019, pedregosa2011) | Cannot verify complete author lists from authoritative sources without web access. Safety rule: "Do not guess missing authors." Left unchanged. Recorded in unresolved metadata. |
| Bowles (2024) journal version check | Cannot verify without web access. Left as preprint. |

---

## Files Not Modified

- No original project files under `QGD_Delta_Manuscript/`, `QGD_Delta_Reproducibility/`, `analysis/`, or `QGD_Delta_Traceability/` were modified.
- No scientific results, equations, datasets, methods, experimental settings, or conclusions were changed.
- No citation keys were changed (all keys preserved to avoid breaking citations in `main.tex`).

---

## Backup

Pre-edit copies stored in `QGD_Delta_LaTeX/stage4_backup/`:
- `main.tex` (SHA-256: 80EBB363FB86457C10BB9F1BC1F2CCE6D1DE1D6CAACA300B3497DEADBF132A4D)
- `qgd_delta.bib` (SHA-256: 92D931911C39C7B2847419B1ECE4AC0E841F95DECE5AE9D7C35F45C498E529AD)