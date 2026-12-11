# QGD-Delta — Stage 4.2 Hash Validation

**Date:** 2026-11-15  
**Purpose:** Verify file integrity before and after Stage 4.2 bibliography edits

---

## SHA-256 Hash Comparison

### main.tex

| Stage | File Path | SHA-256 |
|-------|-----------|---------|
| Pre-edit (backup) | `QGD_Delta_LaTeX/stage4_2_backup/main.tex` | CE69B6A552D0A8FEA3357C0C5D723DA807BE097FB15DEED136F16627D83D6EAA |
| Post-edit (working) | `QGD_Delta_LaTeX/main.tex` | 9D3E58A331CA7DB0CC5E18962C292FFA953F6BC08BD102FE618374C467ED8656 |

**Result:** Hashes differ — main.tex was edited during Stage 4.2 (Tasks 6 and 7). This is expected.

### qgd_delta.bib

| Stage | File Path | SHA-256 |
|-------|-----------|---------|
| Pre-edit (backup) | `QGD_Delta_LaTeX/stage4_2_backup/qgd_delta.bib` | 24838267B4D216AFFBD5579F248CA39CD5E8404B0080335D96E8C4712EDCE4F0 |
| Post-edit (working) | `QGD_Delta_LaTeX/qgd_delta.bib` | 6C31F7AF3C277BC098FB16A7225C4C03468911060327FACA41C91A58E3D67D5D |

**Result:** Hashes differ — qgd_delta.bib was edited during Stage 4.2 (Tasks 1–5). This is expected.

### Backup Integrity

| File | SHA-256 | Matches Pre-edit Hash? |
|------|---------|------------------------|
| `stage4_2_backup/main.tex` | CE69B6A552D0A8FEA3357C0C5D723DA807BE097FB15DEED136F16627D83D6EAA | YES |
| `stage4_2_backup/qgd_delta.bib` | 24838267B4D216AFFBD5579F248CA39CD5E8404B0080335D96E8C4712EDCE4F0 | YES |

**Result:** Backups are intact and match the pre-edit working copies.

---

## Original Project File Integrity

| File | SHA-256 | Matches Stage 4.1 Baseline? |
|------|---------|------------------------------|
| `QGD_Delta_Manuscript/01_FINAL_MANUSCRIPT.md` | 0154D528912089B9236602292E788C1FDF42E660111349E66E9E93ECBED4976B | YES |
| `QGD_Delta_Manuscript/source/manuscript_template.md` | FF8F181FE4BF568EFF2D4E5E31733127CBB71BD740C4325DC76A4C8A3490D8DA | YES |
| `QGD_Delta_Reproducibility/results/references/reference_verification.json` | 78B7480E5319F06E9E60F9CBF457FB367A20226FDC7E8BB45EE64CC613C77BB7 | YES |
| `QGD_Delta_Reproducibility/data/data_manifest.csv` | E5AF51C98E49D9354F155E7958E78377D6B0DBA5F389DFF56ADCD0ACDD6F43F1 | YES |
| `analysis/STAGE1_AUDIT/results/a0_data_provenance.json` | AC0F48A17D9CF57FE22FE8C8497969A55909C641CE907F9E543BFE33B3588BE8 | YES |

**Result:** All original project files are confirmed unchanged. Hashes match Stage 4.1 baseline exactly.

---

## Citation Key Resolution Validation

| Check | Result |
|-------|--------|
| Cite keys in main.tex | 31 unique keys |
| BibTeX entries in qgd_delta.bib | 31 unique keys |
| All cite keys resolve to BibTeX entries | YES |
| Duplicate BibTeX keys | NONE |
| Orphan BibTeX entries (never cited) | NONE |
| Literal "et al." in author fields | NONE (0 occurrences) |
| Per-entry verification notes | NONE (removed from all entries) |

**Citation keys in main.tex:**
albrecht2023, angelopoulos2023, bannwarth2019, bowles2024, clopper1934, curtiss2007g4mp2, dunn2023, havlicek2019, henry2021qek, hirschfeld2020, holm1979, huang2021power, karton2012c8h8, karton2012w1f12, kautish2026, lei2018, nandi2023, narayanan2019chemsci, papadopoulos2002, pedregosa2011, pernot2022, qrc2024, ramakrishnan2014, ramakrishnan2015, rogers2010, rydbergattr2025, schuld2019, scikit-learn191, shervashidze2011, thanasilp2024, vovk2005

---

## DOI Validation

| Key | DOI | Source | Verified |
|-----|-----|--------|----------|
| thanasilp2024 | 10.1038/s41467-024-49287-w | Nature publisher record | Task-provided |
| qrc2024 | 10.1021/acs.jcim.5c00958 | ACS publisher record | Task-provided |
| rydbergattr2025 | 10.1103/xybw-6sch | APS publisher record | Task-provided |
| holm1979 | (none — no DOI) | JSTOR 4615733 | Not independently accessible |
| All others | (unchanged from Stage 4) | reference_verification.json | Project record |

**Result:** No invented DOIs. holm1979 correctly has no DOI (not indexed by Crossref).

---

## Summary

- **Files edited:** main.tex (2 changes), qgd_delta.bib (7 changes)
- **Files created:** stage4_2_backup/ (2 files), 4 report files
- **Original project files:** All confirmed unchanged (hash-verified)
- **Backup integrity:** Confirmed (hashes match pre-edit working copies)
- **Citation resolution:** All 31 keys resolve, no duplicates, no orphans
- **Author field formatting:** Zero literal "et al." occurrences
- **Verification notes:** None in submission-facing bibliography entries