# QGD-Delta — Stage 4.3 Final Metadata Patch — Change Log

**Project:** `QGD_Delta_LaTeX/`  
**Date:** 2026-11-15  
**Bibliography style:** `unsrtnat` (natbib)

---

## Pre-edit SHA-256 Manifest

| File | SHA-256 |
|------|---------|
| `main.tex` (pre-edit) | 9D3E58A331CA7DB0CC5E18962C292FFA953F6BC08BD102FE618374C467ED8656 |
| `qgd_delta.bib` (pre-edit) | 6C31F7AF3C277BC098FB16A7225C4C03468911060327FACA41C91A58E3D67D5D |

## Post-edit SHA-256 Manifest

| File | SHA-256 |
|------|---------|
| `main.tex` (post-edit) | 9D3E58A331CA7DB0CC5E18962C292FFA953F6BC08BD102FE618374C467ED8656 |
| `qgd_delta.bib` (post-edit) | EFA18E0054C1795F2B90694B8E2F110241364958018E24DEB39A78D60689F31A |

---

## Change 1 — scikit-learn191 metadata update (TASK 1)

| Aspect | Original Value | Revised Value | Verification Source | Reason | Affects main.tex? |
|--------|---------------|---------------|---------------------|--------|-------------------|
| year | (absent) | 2026 | scikit-learn release history v1.9 | Release year for v1.9.1 | No |
| month | (absent) | 09 (September) | scikit-learn release history v1.9 | Release month for v1.9.1 | No |
| howpublished URL | https://scikit-learn.org/1.9.1/ | https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.HistGradientBoostingRegressor.html | Official scikit-learn docs | Point to specific estimator documentation page | No |
| note | HistGradientBoostingRegressor estimator documentation | HistGradientBoostingRegressor estimator documentation. Release history: https://scikit-learn.org/stable/whats_new/v1.9.html | Official scikit-learn docs | Add release history reference | No |
| DOI | (none) | (none — not added) | — | Do not invent a DOI per safety rule | No |

**BibTeX entry updated:** `@misc{scikit-learn191}` — key preserved.

---

## Change 2 — Holm 1979 verification (TASK 2)

| Aspect | Value | Verified Against | Status |
|--------|-------|-----------------|--------|
| Author | Holm, S. | Existing entry | Retained |
| Title | A simple sequentially rejective multiple test procedure | Existing entry | Retained |
| Journal | Scandinavian Journal of Statistics | Existing entry | Retained |
| Year | 1979 | Existing entry | Retained |
| Volume | 6 | Existing entry | Retained |
| Number | 2 | Existing entry (added in Stage 4.2) | Retained |
| Pages | 65--70 | Existing entry | Retained |
| DOI | (none) | Not indexed by Crossref | Correctly omitted |
| JSTOR stable record | 4615733 | Documented in unresolved metadata | Recorded |

**No changes needed** — the entry was already correct from Stage 4.2.

---

## Change 3 — Unresolved metadata report updates (TASK 3)

No BibTeX changes. The unresolved metadata report (`stage4_3_unresolved_metadata.md`) was updated to reflect:
- scikit-learn year: marked as verified (2026, September)
- Official documentation URL: marked as verified
- Holm issue number: marked as verified
- Bowles journal status: kept unresolved
- 11 metadata-only references: clearly identified
- Four registry-derived author lists: marked as awaiting publisher-level confirmation

---

## Files Not Modified

- No original project files under `QGD_Delta_Manuscript/`, `QGD_Delta_Reproducibility/`, `analysis/`, or `QGD_Delta_Traceability/` were modified.
- No scientific results, equations, datasets, methods, experimental settings, or conclusions were changed.
- No citation keys were added or removed (31 keys total, same as before).
- `main.tex` was not modified during this stage (hash unchanged).

---

## Backup

Pre-edit copies stored in `QGD_Delta_LaTeX/stage4_3_backup/`:
- `main.tex` (SHA-256: 9D3E58A331CA7DB0CC5E18962C292FFA953F6BC08BD102FE618374C467ED8656)
- `qgd_delta.bib` (SHA-256: 6C31F7AF3C277BC098FB16A7225C4C03468911060327FACA41C91A58E3D67D5D)