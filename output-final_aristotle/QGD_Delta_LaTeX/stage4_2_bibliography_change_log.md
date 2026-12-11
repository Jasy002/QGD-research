# QGD-Delta — Stage 4.2 Bibliography Change Log

**Project:** `QGD_Delta_LaTeX/`  
**Date:** 2026-11-15  
**Bibliography style:** `unsrtnat` (natbib)

---

## Pre-edit SHA-256 Manifest

| File | SHA-256 |
|------|---------|
| `main.tex` (pre-edit) | CE69B6A552D0A8FEA3357C0C5D723DA807BE097FB15DEED136F16627D83D6EAA |
| `qgd_delta.bib` (pre-edit) | 24838267B4D216AFFBD5579F248CA39CD5E8404B0080335D96E8C4712EDCE4F0 |

## Post-edit SHA-256 Manifest

| File | SHA-256 |
|------|---------|
| `main.tex` (post-edit) | 9D3E58A331CA7DB0CC5E18962C292FFA953F6BC08BD102FE618374C467ED8656 |
| `qgd_delta.bib` (post-edit) | 6C31F7AF3C277BC098FB16A7225C4C03468911060327FACA41C91A58E3D67D5D |

---

## Change 1 — thanasilp2024 journal version update (TASK 1)

| Aspect | Original Value | Revised Value | Verification Source | Reason | Affects main.tex? |
|--------|---------------|---------------|---------------------|--------|-------------------|
| journal | Preprint | Nature Communications | Nature publisher record (provided in task) | Verified journal publication | No |
| year | 2022 | 2024 | Nature publisher record | Verified journal publication | No |
| volume | (absent) | 15 | Nature publisher record | Verified journal publication | No |
| pages | (absent) | 5200 | Nature publisher record | Verified journal publication | No |
| doi | (absent) | 10.1038/s41467-024-49287-w | Nature publisher record | Verified journal publication | No |
| eprint | 2208.11060 | 2208.11060 (kept) | arXiv preprint identifier | Preserve preprint link | No |
| archiveprefix | arXiv | arXiv (kept) | arXiv preprint identifier | Preserve preprint link | No |

**BibTeX entry updated:** `@article{thanasilp2024}` — key preserved.

---

## Change 2 — qrc2024 journal version update + complete author list (TASK 2)

| Aspect | Original Value | Revised Value | Verification Source | Reason | Affects main.tex? |
|--------|---------------|---------------|---------------------|--------|-------------------|
| title | Robust Quantum Reservoir Computing for Molecular Property Prediction | Robust Quantum Reservoir Learning for Molecular Property Prediction | ACS publisher record | Verified title | No |
| journal | Preprint | Journal of Chemical Information and Modeling | ACS publisher record | Verified journal | No |
| year | 2024 | 2025 | ACS publisher record | Verified year | No |
| volume | (absent) | 65 | ACS publisher record | Verified volume | No |
| number | (absent) | 16 | ACS publisher record | Verified issue | No |
| pages | (absent) | 8475--8485 | ACS publisher record | Verified pages | No |
| doi | (absent) | 10.1021/acs.jcim.5c00958 | ACS publisher record | Verified DOI | No |
| author | Beaulieu, D. and Kornjaca, M. and ... Wang, S. et al. | Beaulieu, D. and Kornja{\v c}a, M. and Krunic, Z. and Stivaktakis, M. and Chen, J. and Ehmer, T. and Wang, S.-T. and Pham, A. | ACS publisher record | Complete verified author list | No |
| eprint | 2412.06758 | 2412.06758 (kept) | arXiv preprint identifier | Preserve preprint link | No |
| archiveprefix | arXiv | arXiv (kept) | arXiv preprint identifier | Preserve preprint link | No |

**BibTeX entry updated:** `@article{qrc2024}` — key preserved.

---

## Change 3 — rydbergattr2025 journal version update (TASK 3)

| Aspect | Original Value | Revised Value | Verification Source | Reason | Affects main.tex? |
|--------|---------------|---------------|---------------------|--------|-------------------|
| title | Attributed-graphs kernel implementation using local detuning of neutral-atoms Rydberg Hamiltonian | Attributed-graph kernel implementation using local detuning of a neutral-atom Rydberg Hamiltonian | APS publisher record | Verified title | No |
| journal | Preprint | Physical Review A | APS publisher record | Verified journal | No |
| year | 2025 | 2026 | APS publisher record | Verified year | No |
| volume | (absent) | 113 | APS publisher record | Verified volume | No |
| number | (absent) | 6 | APS publisher record | Verified issue | No |
| pages | (absent) | 062608 | APS publisher record | Verified article number | No |
| doi | (absent) | 10.1103/xybw-6sch | APS publisher record | Verified DOI | No |
| eprint | 2509.09421 | 2509.09421 (kept) | arXiv preprint identifier | Preserve preprint link | No |
| archiveprefix | arXiv | arXiv (kept) | arXiv preprint identifier | Preserve preprint link | No |

**BibTeX entry updated:** `@article{rydbergattr2025}` — key preserved.

---

## Change 4 — holm1979 issue number (TASK 4)

| Aspect | Original Value | Revised Value | Verification Source | Reason | Affects main.tex? |
|--------|---------------|---------------|---------------------|--------|-------------------|
| number | (absent) | 2 | JSTOR stable record 4615733 | Verified issue number | No |

**BibTeX entry updated:** `@article{holm1979}` — key preserved.  
**Note:** No DOI added (per safety rule: "Do not invent a DOI"). JSTOR stable identifier 4615733 recorded in unresolved metadata.

---

## Change 5 — Fix literal "et al." in author fields (TASK 5)

| Entry | Original Author Field | Revised Author Field | Source | Reason |
|-------|----------------------|---------------------|--------|--------|
| albrecht2023 | `... D'Arcangelo, M. et al.` | Complete 14-author list (Albrecht through Henriet) | reference_verification.json (DOI/arXiv registry metadata) | Literal "et al." renders incorrectly in BibTeX |
| huang2021power | `... Neven, H. et al.` | Complete 7-author list (Huang through McClean) | reference_verification.json (DOI/arXiv registry metadata) | Literal "et al." renders incorrectly in BibTeX |
| havlicek2019 | `... Chow, J. et al.` | Complete 7-author list (Havlíček through Gambetta) | reference_verification.json (DOI/arXiv registry metadata) | Literal "et al." renders incorrectly in BibTeX |
| pedregosa2011 | `... Grisel, O. et al.` | Complete 19-author list (Pedregosa through Duchesnay) | reference_verification.json (DOI/arXiv registry metadata) | Literal "et al." renders incorrectly in BibTeX |

**Verification:** All author lists sourced from `QGD_Delta_Reproducibility/results/references/reference_verification.json`, which was produced by `scripts/verify_references.py` from DOI/arXiv registry metadata. No authors were invented.

**Result:** Zero occurrences of literal "et al." remain in any author field.

---

## Change 6 — HistGradientBoosting citation (TASK 6)

| File | Original Text | Revised Text | Reason | Affects main.tex? |
|------|--------------|--------------|--------|-------------------|
| main.tex line 160 | `histogram gradient boosting (scikit-learn \texttt{HistGradientBoostingRegressor}; general scikit-learn library reference \cite{pedregosa2011})` | `histogram gradient boosting (scikit-learn \texttt{HistGradientBoostingRegressor}; general scikit-learn library reference \cite{pedregosa2011, scikit-learn191})` | pedregosa2011 (scikit-learn JMLR 2011) predates HistGradientBoostingRegressor (~2019). Added versioned scikit-learn documentation reference for the estimator. | Yes |

**New BibTeX entry added:** `@misc{scikit-learn191}` — scikit-learn documentation version 1.9.1 (pinned in `requirements.txt`).

**Evidence:** Source code `analysis/QML/scripts/qml_main.py:58` and `qml_external.py:148` use `from sklearn.ensemble import HistGradientBoostingRegressor`. `requirements.txt` pins `scikit-learn==1.9.1`.

---

## Change 7 — Dataset wording precision (TASK 7)

| File | Original Phrase | Revised Phrase | Reason |
|------|----------------|---------------|--------|
| main.tex line 102 | `(no molecule dropped)` | `(no MultiXC-QM9 rows were dropped)` | Provenance audit confirms 0 MultiXC-QM9 rows dropped, but 803 G4(MP2)-only rows were excluded by the inner join. Phrase "no molecule dropped" could misleadingly imply both datasets were preserved in full. |

**Affects main.tex:** Yes (wording clarification only, no numerical change).

---

## Change 8 — bowles2024 (TASK 8)

**Decision:** Kept as preprint (arXiv:2403.07059, year 2024).  
**Reason:** No authoritative journal publication verified. Per safety rule: "Do not guess."  
**Affects main.tex:** No.

---

## Files Not Modified

- No original project files under `QGD_Delta_Manuscript/`, `QGD_Delta_Reproducibility/`, `analysis/`, or `QGD_Delta_Traceability/` were modified.
- No scientific results, equations, datasets, methods, experimental settings, or conclusions were changed.
- No citation keys were removed or changed (all 30 original keys preserved; 1 new key `scikit-learn191` added).
- `bowles2024` entry unchanged (preprint).

---

## Backup

Pre-edit copies stored in `QGD_Delta_LaTeX/stage4_2_backup/`:
- `main.tex` (SHA-256: CE69B6A552D0A8FEA3357C0C5D723DA807BE097FB15DEED136F16627D83D6EAA)
- `qgd_delta.bib` (SHA-256: 24838267B4D216AFFBD5579F248CA39CD5E8404B0080335D96E8C4712EDCE4F0)