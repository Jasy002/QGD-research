# QGD-Delta — Stage 4.3 Final Validation Report

**Date:** 2026-11-15  
**Project:** `QGD_Delta_LaTeX/`  
**Bibliography style:** `unsrtnat` (natbib)

---

## Pre-edit / Post-edit SHA-256 Hash Comparison

### main.tex

| Stage | File Path | SHA-256 | Changed? |
|-------|-----------|---------|----------|
| Pre-edit (backup) | `stage4_3_backup/main.tex` | 9D3E58A331CA7DB0CC5E18962C292FFA953F6BC08BD102FE618374C467ED8656 | — |
| Post-edit (working) | `main.tex` | 9D3E58A331CA7DB0CC5E18962C292FFA953F6BC08BD102FE618374C467ED8656 | **No** |

### qgd_delta.bib

| Stage | File Path | SHA-256 | Changed? |
|-------|-----------|---------|----------|
| Pre-edit (backup) | `stage4_3_backup/qgd_delta.bib` | 6C31F7AF3C277BC098FB16A7225C4C03468911060327FACA41C91A58E3D67D5D | — |
| Post-edit (working) | `qgd_delta.bib` | EFA18E0054C1795F2B90694B8E2F110241364958018E24DEB39A78D60689F31A | **Yes** (Task 1 metadata update) |

### Backup Integrity

| File | SHA-256 | Matches Pre-edit Hash? |
|------|---------|------------------------|
| `stage4_3_backup/main.tex` | 9D3E58A331CA7DB0CC5E18962C292FFA953F6BC08BD102FE618374C467ED8656 | YES |
| `stage4_3_backup/qgd_delta.bib` | 6C31F7AF3C277BC098FB16A7225C4C03468911060327FACA41C91A58E3D67D5D | YES |

---

## Automated Validation Checks

| # | Check | Result | Details |
|---|-------|--------|---------|
| 1 | Cite keys in main.tex | 31 unique keys | All resolved |
| 2 | BibTeX entries in qgd_delta.bib | 31 unique entries | All present |
| 3 | All cite keys resolve | **PASS** | Every `\cite{}` key has a matching `@entry` |
| 4 | Duplicate BibTeX keys | **PASS** | 0 duplicates found |
| 5 | Orphan bibliography entries | **PASS** | 0 entries never cited |
| 6 | Literal "et al." in author fields | **PASS** | 0 occurrences |
| 7 | DOI fields | 26 total | All valid DOI strings |
| 8 | scikit-learn191 duplicate | **PASS** | Key appears exactly 1 time |
| 9 | DOI format validity | **PASS** | All DOIs follow `10.xxxx/...` pattern |
| 10 | Holm 1979 entry | **PASS** | journal, year 1979, volume 6, number 2, pages 65--70, no DOI |
| 11 | scikit-learn191 entry | **PASS** | year 2026, month 09, official URL, no invented DOI |

**OVERALL: ALL CHECKS PASSED**

---

## Original Project File Integrity

| File | SHA-256 | Matches Baseline? |
|------|---------|-------------------|
| `QGD_Delta_Manuscript/01_FINAL_MANUSCRIPT.md` | 0154D528912089B9236602292E788C1FDF42E660111349E66E9E93ECBED4976B | YES |
| `QGD_Delta_Manuscript/source/manuscript_template.md` | FF8F181FE4BF568EFF2D4E5E31733127CBB71BD740C4325DC76A4C8A3490D8DA | YES |
| `QGD_Delta_Reproducibility/results/references/reference_verification.json` | 78B7480E5319F06E9E60F9CBF457FB367A20226FDC7E8BB45EE64CC613C77BB7 | YES |
| `QGD_Delta_Reproducibility/data/data_manifest.csv` | E5AF51C98E49D9354F155E7958E78377D6B0DBA5F389DFF56ADCD0ACDD6F43F1 | YES |
| `analysis/STAGE1_AUDIT/results/a0_data_provenance.json` | AC0F48A17D9CF57FE22FE8C8497969A55909C641CE907F9E543BFE33B3588BE8 | YES |

**All original project files confirmed unchanged.**

---

## Scientific Content Integrity

- **main.tex:** Not modified during Stage 4.3 (hash unchanged from pre-edit)
- **qgd_delta.bib:** Only bibliographic metadata updated (no scientific content)
- **No equations modified**
- **No scientific results changed**
- **No methods altered**
- **No experimental settings changed**
- **No conclusions modified**

---

## Bibliography Entry Summary

| Key | Type | Year | Journal/Venue | DOI | Verification |
|-----|------|------|---------------|-----|--------------|
| bannwarth2019 | article | 2019 | JCTC | 10.1021/acs.jctc.8b01176 | Metadata only |
| vovk2005 | book | 2005 | Springer-Verlag | 10.1007/b106715 | Metadata only |
| papadopoulos2002 | inproceedings | 2002 | LNCS | 10.1007/3-540-36755-1_29 | Metadata only |
| lei2018 | article | 2018 | JASA | 10.1080/01621459.2017.1307116 | Full-text (keyword) |
| angelopoulos2023 | article | 2023 | Foundations Trends ML | 10.1561/2200000101 | Full-text (keyword) |
| ramakrishnan2015 | article | 2015 | JCTC | 10.1021/acs.jctc.5b00099 | Full-text (keyword) |
| henry2021qek | article | 2021 | Phys. Rev. A | 10.1103/PhysRevA.104.032416 | Full-text (keyword) |
| albrecht2023 | article | 2023 | Phys. Rev. A | 10.1103/PhysRevA.107.042615 | Full-text (keyword) |
| huang2021power | article | 2021 | Nat. Commun. | 10.1038/s41467-021-22539-9 | Full-text (keyword) |
| thanasilp2024 | article | 2024 | Nat. Commun. | 10.1038/s41467-024-49287-w | Publisher record |
| bowles2024 | article | 2024 | Preprint | (none) | Preprint |
| ramakrishnan2014 | article | 2014 | Scientific Data | 10.1038/sdata.2014.22 | Full-text (keyword) |
| narayanan2019chemsci | article | 2019 | Chem. Sci. | 10.1039/c9sc02834j | Metadata only |
| curtiss2007g4mp2 | article | 2007 | J. Chem. Phys. | 10.1063/1.2770701 | Metadata only |
| nandi2023 | article | 2023 | Scientific Data | 10.1038/s41597-023-02690-2 | Full-text (keyword) |
| hirschfeld2020 | article | 2020 | J. Chem. Inf. Model. | 10.1021/acs.jcim.0c00502 | Full-text (keyword) |
| pernot2022 | article | 2022 | J. Chem. Phys. | 10.1063/5.0084302 | Full-text (keyword) |
| dunn2023 | article | 2022 | JASA | 10.1080/01621459.2022.2060112 | Metadata only |
| clopper1934 | article | 1934 | Biometrika | 10.1093/biomet/26.4.404 | Metadata only |
| holm1979 | article | 1979 | Scand. J. Statist. | (none) | Known record |
| rydbergattr2025 | article | 2026 | Phys. Rev. A | 10.1103/xybw-6sch | Publisher record |
| qrc2024 | article | 2025 | JCIM | 10.1021/acs.jcim.5c00958 | Publisher record |
| schuld2019 | article | 2019 | PRL | 10.1103/PhysRevLett.122.040504 | Full-text (keyword) |
| havlicek2019 | article | 2019 | Nature | 10.1038/s41586-019-0980-2 | Full-text (keyword) |
| kautish2026 | article | 2026 | J. Chem. Phys. | 10.1063/5.0336022 | Metadata only |
| karton2012c8h8 | article | 2012 | Molecular Physics | 10.1080/00268976.2012.698316 | Metadata only |
| karton2012w1f12 | article | 2012 | J. Chem. Phys. | 10.1063/1.3697678 | Metadata only |
| shervashidze2011 | article | 2011 | JMLR | (none) | Full-text (keyword) |
| rogers2010 | article | 2010 | J. Chem. Inf. Model. | 10.1021/ci100050t | Metadata only |
| pedregosa2011 | article | 2011 | JMLR | (none) | Full-text (keyword) |
| scikit-learn191 | misc | 2026 | scikit-learn docs | (none) | Pinned version |

---

## Final Status

**Stage 4.3 validation: ALL CHECKS PASSED**

- 31 citation keys, all resolve
- 0 duplicate keys
- 0 orphan entries
- 0 literal "et al." in author fields
- 26 valid DOI fields
- Holm 1979 entry correct (no DOI invented)
- scikit-learn191 entry complete (year 2026, month 09, official URLs)
- Original project files unchanged
- Scientific content unchanged

**The manuscript is not claimed as publication-ready.** Unresolved items (bowles2024 journal version, 11 metadata-only references, 4 registry-derived author lists, Holm JSTOR access) are documented in `stage4_3_unresolved_metadata.md`.