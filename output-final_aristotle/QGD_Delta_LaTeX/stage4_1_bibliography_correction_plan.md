# QGD-Delta — Stage 4.1 Bibliography Correction Plan

**Status:** READ-ONLY plan — no edits performed during this stage  
**Target file:** `QGD_Delta_LaTeX/qgd_delta.bib` (30 entries)  
**Bibliography style:** `unsrtnat` (natbib)

---

## A. thanasilp2024 — Journal Version Update

**Current entry:**
```
@article{thanasilp2024,
  author  = {Thanasilp, S. and Wang, S. and Cerezo, M. and Holmes, Z.},
  title   = {Exponential concentration in quantum kernel methods},
  journal = {Preprint},
  year    = {2022},
  eprint  = {2208.11060},
  archiveprefix = {arXiv},
}
```

**Planned correction:**
| Field | Current | Revised |
|-------|---------|---------|
| journal | Preprint | Nature Communications |
| year | 2022 | 2024 |
| volume | (absent) | 15 |
| pages | (absent) | 5200 |
| doi | (absent) | 10.1038/s41467-024-49287-w |
| eprint | 2208.11060 | keep or remove |
| archiveprefix | arXiv | keep or remove |

**Verification status:** Cannot independently verify — no web access to Nature Communications or Crossref. Author must confirm.

---

## B. qrc2024 — Journal Version Update + Complete Author List

**Current entry:**
```
@article{qrc2024,
  author  = {Beaulieu, D. and Kornjaca, M. and Krunic, Z. and Stivaktakis, M. and Ehmer, T. and Wang, S. et al.},
  title   = {Robust Quantum Reservoir Computing for Molecular Property Prediction},
  journal = {Preprint},
  year    = {2024},
  eprint  = {2412.06758},
  archiveprefix = {arXiv},
}
```

**Planned correction:**
| Field | Current | Revised |
|-------|---------|---------|
| title | Robust Quantum Reservoir Computing... | Robust Quantum Reservoir Learning for Molecular Property Prediction |
| journal | Preprint | Journal of Chemical Information and Modeling |
| year | 2024 | 2025 |
| volume | (absent) | 65 |
| number | (absent) | 16 |
| pages | (absent) | 8475--8485 |
| doi | (absent) | 10.1021/acs.jcim.5c00958 |
| author | ...Wang, S. et al. | Complete author list MUST be verified from publisher record |

**Verification status:** Cannot independently verify — no web access to ACS Publications or Crossref. Complete author list cannot be obtained without web access. Safety rule: "Do not guess missing authors."

---

## C. rydbergattr2025 — Journal Version Update

**Current entry:**
```
@article{rydbergattr2025,
  author  = {Djellabi, M. and Hecker, M. and Acheche, S.},
  title   = {Attributed-graphs kernel implementation using local detuning of neutral-atoms Rydberg Hamiltonian},
  journal = {Preprint},
  year    = {2025},
  eprint  = {2509.09421},
  archiveprefix = {arXiv},
}
```

**Planned correction:**
| Field | Current | Revised |
|-------|---------|---------|
| title | Attributed-graphs kernel... | Attributed-graph kernel implementation using local detuning of a neutral-atom Rydberg Hamiltonian |
| journal | Preprint | Physical Review A |
| year | 2025 | 2026 |
| volume | (absent) | 113 |
| pages | (absent) | 062608 |
| doi | (absent) | 10.1103/xybw-6sch |
| eprint | 2509.09421 | keep or remove |
| archiveprefix | arXiv | keep or remove |

**Verification status:** Cannot independently verify — no web access to APS or Crossref. Complete author list should be verified from publisher record (current list has 3 authors; may be incomplete).

---

## D. holm1979 — Bibliographic Confirmation

**Current entry:**
```
@article{holm1979,
  author  = {Holm, S.},
  title   = {A simple sequentially rejective multiple test procedure},
  journal = {Scandinavian Journal of Statistics},
  year    = {1979},
  volume  = {6},
  pages   = {65--70},
}
```

**Planned correction:**
- Add `number = {2}` (issue number 2)
- Internal verification note already removed in Stage 4

**Verification source:** JSTOR stable record 4615733 (https://www.jstor.org/stable/4615733)

**Verification status:** Cannot independently access JSTOR. Volume 6, pages 65–70, year 1979 match known record. Issue number not independently verified. Do not invent a DOI.

---

## E. Fix Literal "et al." in Author Fields

**Affected entries (5):**

| Key | Current author field (contains literal "et al.") |
|-----|--------------------------------------------------|
| albrecht2023 | `Albrecht, B. and Dalyac, C. and Leclerc, L. and Ortiz-Guti{\'e}rrez, L. and Thabet, S. and D'Arcangelo, M. et al.` |
| huang2021power | `Huang, H. and Broughton, M. and Mohseni, M. and Babbush, R. and Boixo, S. and Neven, H. et al.` |
| qrc2024 | `Beaulieu, D. and Kornjaca, M. and Krunic, Z. and Stivaktakis, M. and Ehmer, T. and Wang, S. et al.` |
| havlicek2019 | `Havl{\'\i}\v{c}ek, V. and C{\'o}rcoles, A. and Temme, K. and Harrow, A. and Kandala, A. and Chow, J. et al.` |
| pedregosa2011 | `Pedregosa, F. and Varoquaux, G. and Gramfort, A. and Michel, V. and Thirion, B. and Grisel, O. et al.` |

**Problem:** Literal `et al.` in BibTeX author fields renders as part of an author name.

**Planned correction:** Replace literal `et al.` with proper `and`-separated complete author lists.

**Verification status:** Cannot obtain complete author lists without web access. Safety rule: "Do not guess missing authors." Author must obtain complete lists from publisher/arXiv records.

**BibTeX compatibility:** Traditional BibTeX supports `and others` convention, but `unsrtnat` style compatibility should be confirmed before using it.

---

## F. HistGradientBoosting Citation Fix (main.tex)

**Current main.tex line 160:**
```
histogram gradient boosting (scikit-learn \texttt{HistGradientBoostingRegressor}; general scikit-learn library reference \cite{pedregosa2011})
```

**Planned correction:**
- Keep `pedregosa2011` as general scikit-learn library reference only
- Add a versioned scikit-learn documentation reference for `HistGradientBoostingRegressor` (scikit-learn 1.9.1, as pinned in `requirements.txt`)

**Evidence:**
- Source code `analysis/QML/scripts/qml_main.py:58` uses `from sklearn.ensemble import HistGradientBoostingRegressor`
- Source code `analysis/QML/scripts/qml_external.py:148` uses `from sklearn.ensemble import HistGradientBoostingRegressor`
- `requirements.txt` pins `scikit-learn==1.9.1`

**Verification status:** pedregosa2011 (scikit-learn JMLR 2011) predates HistGradientBoostingRegressor (added ~scikit-learn 0.21, ~2019). The 2011 paper does not describe this estimator.

---

## G. bowles2024 — Preprint Status

**Current entry:**
```
@article{bowles2024,
  author  = {Bowles, J. and Ahmed, S. and Schuld, M.},
  title   = {Better than classical? The subtle art of benchmarking quantum machine learning models},
  journal = {Preprint},
  year    = {2024},
  eprint  = {2403.07059},
  archiveprefix = {arXiv},
}
```

**Planned correction:** Keep as preprint unless authoritative journal publication is verified.

**Verification status:** Cannot verify without web access. Left unchanged as preprint per safety rule: "Do not manufacture a journal publication."

---

## Summary of Required Edits

| Entry | Edit Type | Verification Required? | Can Proceed Without Web Access? |
|-------|-----------|----------------------|---------------------------------|
| thanasilp2024 | Journal version update | Yes | No |
| qrc2024 | Journal version + author list | Yes | No |
| rydbergattr2025 | Journal version + title + author list | Yes | No |
| holm1979 | Add issue number | Partial (JSTOR access needed) | No |
| albrecht2023 | Fix "et al." author field | Yes | No |
| huang2021power | Fix "et al." author field | Yes | No |
| qrc2024 | Fix "et al." author field | Yes | No |
| havlicek2019 | Fix "et al." author field | Yes | No |
| pedregosa2011 | Fix "et al." author field | Yes | No |
| main.tex line 160 | Clarify HistGradientBoosting citation | No (already done in Stage 4) | Yes |
| bowles2024 | Keep as preprint | No | Yes |