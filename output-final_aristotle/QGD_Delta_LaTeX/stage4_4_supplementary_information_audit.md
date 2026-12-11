# QGD-Delta — Stage 4.4 Supplementary Information Audit

**Project root:** `C:\AristotleProjects\drug000_full\output-final_aristotle\`
**Authoritative manuscript:** `QGD_Delta_Manuscript/01_FINAL_MANUSCRIPT.md`
**Audit type:** READ-ONLY editorial audit
**Date:** 2026-11-15

---

## A. Supplementary Information Plan (from Manuscript)

The manuscript lists S1-S10 as an "Supplementary Information (outline)" at lines 886-900:

| Item | Manuscript Lines | Content Reference | Status |
|------|-----------------|-------------------|--------|
| S1. Data provenance | 888 | data/README.md, data/checksums.txt | Outline only |
| S2. Certification layer | 889 | pair descriptors ψ_e, scale model, guarantee derivation | Outline only |
| S3. Feature definitions and feature-block ablations | 890 | results/controls/controls.json | Outline only |
| S4. Hyper-parameter grids and selected values | 891-892 | frozen grid, exploratory extended grid, Stage-2 grid, grid-edge rates | Outline only |
| S5. Complete statistics | 893 | docs/STATISTICS_REGISTRY.md | Outline only |
| S6. Stage-2 per-draw results, contrasts, low-data, strata | 894-895 | results/stage2/stage2_summary.json, stage2_supplementary.json | Outline only |
| S7. Finite-shot per-realisation results | 896-897 | docs/FINITE_SHOT_REGISTRY.md, results/stage2/stage2_supplementary.json | Outline only |
| S8. External sets X1 and X2 | 898 | No dedicated document | Outline only |
| S9. Values removed from the record | 899 | docs/EXPERIMENT_REGISTRY.md | Outline only |
| S10. Evidence registry and claim–evidence map | 900 | 04_FINAL_CLAIM_EVIDENCE_MAP.md | Outline only |

---

## B. Supplementary Information Completeness Matrix

| Item | Existing Document? | Manuscript Reference | Content Status | Action Required |
|------|-------------------|---------------------|----------------|-----------------|
| S1. Data provenance | YES | `data/README.md`, `data/checksums.txt` | Complete document exists | None (referenced correctly) |
| S2. Certification layer | NO dedicated document | Line 889: "pair descriptors ψ_e, scale model, derivation of the graph-level guarantee" | Outline only; content exists in code/result files | Create dedicated document OR clarify in manuscript that content is in code/result files |
| S3. Feature definitions and feature-block ablations | NO dedicated document | Line 890: `results/controls/controls.json` | Data exists in JSON; no narrative document | Create narrative document OR clarify pointer |
| S4. Hyper-parameter grids and selected values | NO dedicated document | Lines 891-892: grids, grid-edge rates | Content exists in config files and result JSONs | Create dedicated document OR clarify pointer |
| S5. Complete statistics | YES | `docs/STATISTICS_REGISTRY.md` | Document exists | None |
| S6. Stage-2 per-draw results | YES | `results/stage2/stage2_summary.json`, `stage2_supplementary.json` | Data files exist | None (data files referenced correctly) |
| S7. Finite-shot per-realisation results | YES | `docs/FINITE_SHOT_REGISTRY.md`, `results/stage2/stage2_supplementary.json` | Documents exist | None |
| S8. External sets X1 and X2 | NO dedicated document | Line 898: "External sets X1 and X2" | Data exists in `analysis/QML/results/qml_external.json` | Create dedicated document OR clarify pointer |
| S9. Values removed from record | YES | `docs/EXPERIMENT_REGISTRY.md` | Document exists | None |
| S10. Evidence registry and claim–evidence map | YES | `04_FINAL_CLAIM_EVIDENCE_MAP.md` | Document exists | None |

---

## C. Supplementary Items Referenced in Main Text

| Reference | Location | Supplementary Item | Document Exists? |
|-----------|----------|-------------------|-----------------|
| "Table 1" | §3.1 line 148 | Not supplementary (main table) | N/A |
| "Table 6" | §7.1 line 474 | Not supplementary (main table) | N/A |
| "Table 6c" | §7.3 line 499 | Not supplementary (main table) | N/A |
| "Table 6d" | §7.3 line 503 | Not supplementary (main table) | N/A |
| "Table 7" | §9 line 599 | Not supplementary (main table) | N/A |
| "results/controls/controls.json" | §4.4 line 408 | S3 source data | YES (file exists) |
| "stage1_controls.feature_blocks" | §4.4 line 408 | S3 source data | Path referenced, file existence not verified in this audit |
| "07_FINAL_REFERENCE_AUDIT.md" | §2 line 125 | Reference verification | YES (file exists) |
| "06_FINAL_LIMITATIONS.md" | §9 line 599 | Limitations detail | YES (file exists) |
| "05_FINAL_REPRODUCIBILITY_SUMMARY.md" | §10 line 615 | Reproducibility detail | YES (file exists) |
| "docs/CLAIM_EVIDENCE_MAP.md" | Table 7 line 838 | S10 content | YES (file exists) |

---

## D. Supplementary Information Gaps

| Gap | Severity | Impact | Recommendation |
|-----|----------|--------|----------------|
| S2 (Certification layer derivation) not a dedicated document | MEDIUM | The graph-level guarantee derivation (ψ_e, scale model) is described in §3.11 but not in a separate supplementary document | Create S2 document OR state in manuscript that derivation is in §3.11 and code |
| S3 (Feature definitions) not a dedicated document | LOW | Feature definitions are in §3.5-3.7; data in controls.json | No action needed if §3.5-3.7 is considered sufficient |
| S4 (Hyper-parameter grids) not a dedicated document | LOW | Grids are in §3.13 and config files | No action needed if §3.13 is considered sufficient |
| S8 (External sets X1/X2) not a dedicated document | MEDIUM | External set results are in §7.2 and Table 6; data in qml_external.json | Create S8 document OR clarify that results are in §7.2 |

---

## E. Manuscript References to Supplementary Items

The main text references supplementary items indirectly:

| Manuscript Reference | Location | Supplementary Item | Status |
|---------------------|----------|-------------------|--------|
| "Table 6" panel B contains robustness | §7.1 line 474 | Not S-numbered | N/A |
| "stored results: results/controls/controls.json" | §4.4 line 408 | S3 source data | File exists |
| "07_FINAL_REFERENCE_AUDIT.md" | §2 line 125 | Reference verification | File exists |
| "06_FINAL_LIMITATIONS.md" | §9 line 599 | Limitations detail | File exists |
| "05_FINAL_REPRODUCIBILITY_SUMMARY.md" | §10 line 615 | Reproducibility detail | File exists |
| "docs/CLAIM_EVIDENCE_MAP.md" | Table 7 line 838 | S10 content | File exists |

---

## F. Editorial Recommendations

1. **S2 (Certification layer):** The graph-level guarantee derivation is adequately covered in §3.11 (lines 247-264). Consider either:
   - Creating a dedicated S2 document that expands on the derivation, OR
   - Adding a note in the Supplementary outline that the derivation is in §3.11.

2. **S8 (External sets):** External set results are adequately covered in §7.2 (lines 482-495). Consider either:
   - Creating a dedicated S8 document with per-edge details, OR
   - Adding a note that X1/X2 results are in §7.2 and `analysis/QML/results/qml_external.json`.

3. **S1-S10 outline format:** The current outline format is acceptable for a journal-neutral submission. Individual journals may require supplementary files to be uploaded separately.

4. **No missing supplementary results detected.** All reported results have supporting data files or narrative sections.

---

## G. Completeness Assessment

| Criterion | Status | Notes |
|-----------|--------|-------|
| All S1-S10 items accounted for | YES | All 10 items listed in outline |
| Documents exist for referenced items | PARTIAL | S5, S6, S7, S9, S10 have documents; S2, S3, S4, S8 do not |
| Main text references supplementary data appropriately | YES | References to controls.json, qml_external.json, etc. are accurate |
| No missing supplementary results | YES | All reported results have supporting data |
