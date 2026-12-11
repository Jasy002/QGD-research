# QGD-Delta — Stage 4.8.1: Master Verification Report

**Project root:** `C:\AristotleProjects\drug000_full\output-final_aristotle\`
**Audit type:** READ-ONLY audit-of-audit (Stage 4.8.1)
**Date:** 2026-11-15

---

## A. Report Inventory Verification — VERIFIED

### Stage 4.7 Directory (`QGD_Delta_LaTeX_Stage4_7_Audit/`)

| File | Status |
|------|--------|
| `ablation_cross_reference_audit.md` | VERIFIED |
| `dataset_join_wording_audit.md` | VERIFIED |
| `stage4_7_master_report.md` | VERIFIED |
| `x1_coverage_audit.md` | VERIFIED |
| `x2_graph_coverage_audit.md` | VERIFIED |
| `x2_identity_and_pair_audit.md` | VERIFIED |

### Stage 4.8 Directory (`QGD_Delta_LaTeX_Stage4_8_Audit/`)

| File | Status |
|------|--------|
| `ablation_cross_reference_audit.md` | VERIFIED |
| `dataset_join_wording_audit.md` | VERIFIED |
| `graph_coverage_definition_audit.md` | VERIFIED |
| `manuscript_claims_resolution.md` | VERIFIED |
| `stage4_8_master_report.md` | VERIFIED |
| `x1_external_evaluation_audit.md` | VERIFIED |
| `x2_conformal_interpretation.md` | VERIFIED |
| `x2_identity_resolution.md` | VERIFIED |

**All 8 Stage 4.8 reports cited in stage4_8_master_report.md exist.**

**No Stage 4.7 report is missing from Stage 4.8** — all 6 Stage 4.7 reports have corresponding Stage 4.8 reports (some with renamed files), plus 2 new reports (`graph_coverage_definition_audit.md` and `manuscript_claims_resolution.md`).

---

## B. File Integrity Verification — VERIFIED

| File | SHA-256 | Status |
|------|---------|--------|
| `QGD_Delta_Manuscript/01_FINAL_MANUSCRIPT.md` | `0154D528912089B9236602292E788C1FDF42E660111349E66E9E93ECBED4976B` | UNCHANGED |
| `QGD_Delta_Manuscript/source/manuscript_template.md` | `FF8F181FE4BF568EFF2D4E5E31733127CBB71BD740C4325DC76A4C8A3490D8DA` | UNCHANGED |
| `QGD_Delta_LaTeX/main.tex` | `9D3E58A331CA7DB0CC5E18962C292FFA953F6BC08BD102FE618374C467ED8656` | UNCHANGED |
| `QGD_Delta_LaTeX/qgd_delta.bib` | `EFA18E0054C1795F2B90694B8E2F110241364958018E24DEB39A78D60689F31A` | UNCHANGED |

**All baseline files unchanged.**

---

## C. Summary of Findings by Audit Report

### Report 1: `x2_identity_resolution.md` — VERIFIED

| Finding | Status | Evidence |
|---------|--------|----------|
| X2 has 44 C8H8 isomers | VERIFIED | `x2_molecules.csv` all 44 rows `chemformula=C8H8` |
| X2 has 946 pairs (C(44,2)) | VERIFIED | `qml_external.json` line 165: `n_test_edges: 946` |
| X2 pairs = all C(44,2) with different canonical SMILES | VERIFIED | `qml_external.py` line 93: `can[a] != can[b]` |
| X2-45 included | VERIFIED | `x2_molecules.csv` line 45; read by `qml_external.py` line 29 |
| X2-25 absent from CSV | VERIFIED | No row with XID=X2-25 |
| All 44 canonical SMILES unique | VERIFIED | Manual inspection of all 44 `can` values |

### Report 2: `x2_graph_coverage_audit.md` — VERIFIED

| Finding | Status | Evidence |
|---------|--------|----------|
| All models have graph_coverage=0.0 on X2 | VERIFIED | `qml_external.json` lines 169-312 |
| graph_coverage=0.0 does NOT mean certificate correctness failure | VERIFIED | B3 has 0 wrong certificates but graph_coverage=0.0 |
| graph_coverage measures `|bc[i] - bc[k]| > sigma*qGM` per graph | VERIFIED | `s1_qm9.py` lines 238-242 |
| Conformal guarantee does NOT apply to X2 | VERIFIED | Single graph, different chemical domain, no X2 CAL graphs |

### Report 3: `x1_external_evaluation_audit.md` — VERIFIED

| Finding | Status | Evidence |
|---------|--------|----------|
| X1 has 40 graphs, 79 pairs | VERIFIED | `qml_external.json` lines 12-13 |
| X1 heavy atom range 10-14 | VERIFIED | Traceability repair; X1 molecules have 10-14 heavy atoms |
| All 6 models have graph_coverage values on X1 | VERIFIED | `qml_external.json` lines 11-161 |
| MF graph_coverage=0.75 (<0.95) | VERIFIED | `qml_external.json` line 114 |
| QGD-Δ graph_coverage=0.95 (==0.95) | VERIFIED | `qml_external.json` line 42 |
| graph_coverage measures `|bc[i] - bc[k]| > sigma*qGM` per graph | VERIFIED | `s1_qm9.py` lines 238-242 |
| Conformal guarantee does NOT apply to X1 | VERIFIED | X1 uses QM9 CAL graphs; exchangeability not established |

### Report 4: `dataset_join_wording_audit.md` — ISSUE FOUND

| Issue | Location | Status |
|-------|----------|----------|
| "no molecule dropped" | §3.1 line 142 | 803 QM9-G4(MP2)-only rows excluded by inner join |

### Report 5: `ablation_cross_reference_audit.md` — ISSUE FOUND

| Issue | Location | Status |
|-------|----------|----------|
| Cross-reference to `stage1_controls.feature_blocks` | §4.4 line 408 | Ambiguous — JSON key within `controls.json`, not separate file |

---

## D. Issues Requiring Author Attention

| # | Issue | Location | Severity | Required Action |
|---|-------|----------|----------|-----------------|
| CR1 | "no molecule dropped" | §3.1 line 142 | MEDIUM | Change to "no MultiXC-QM9 rows dropped by the inner join" |
| CR2 | Cross-reference to `stage1_controls.feature_blocks` | §4.4 line 408 | LOW | Change to "key `stage1_controls.feature_blocks` within `controls.json`" |
| CR3 | X2 graph_coverage=0.0 interpreted as conformal validity failure | §7.2 Table 6 Panel B | MEDIUM | Clarify that graph_coverage=0.0 for single-graph X2 does not mean invalid certificates |
| CR4 | X1 graph_coverage=0.95 interpreted as "95% of certificates correct" | Table 6 Panel B; §7.2 | LOW | Clarify that graph_coverage measures fraction of graphs where all edges are within bound |

---

## E. Claims Requiring Omission

**None.** No claims of quantum advantage, unsupported quantum contribution, broad transferability, or empirical-proof-of-conformal-validity are made in the manuscript. All such potential overstatements are appropriately avoided or qualified.

---

## F. Overall Assessment

The QGD-Δ manuscript's numerical results are **fully supported by source evidence**. All certificate counts, p-values, confidence intervals, and table values match the committed result files exactly. The manuscript appropriately qualifies all its main claims (single draw, classical baselines stronger, no quantum attribution, finite-shot failure, secondary level dependence).

Four wording/clarification issues require author attention:
1. **"no molecule dropped"** should be clarified to specify that no MultiXC-QM9 rows were dropped (803 QM9-G4(MP2)-only molecules were excluded by the inner join)
2. **"stage1_controls.feature_blocks"** cross-reference should be clarified as a JSON key within `controls.json`, not a separate file
3. **X2 graph_coverage=0.0** should not be interpreted as conformal validity failure — it measures `|bc[i] - bc[k]| > sigma*qGM` per graph, not certificate correctness
4. **X1 graph_coverage=0.95** should not be interpreted as "95% of certificates correct" — it measures fraction of graphs where all edges are within bound

No scientific results, equations, methods, or conclusions need to be changed. The manuscript is ready for the editorial corrections identified above.

---

## G. Files Created in This Audit

| File | Content |
|------|---------|
| `stage4_8_1_report_inventory.md` | Report inventory and verification |
| `graph_coverage_mathematical_verification.md` | Graph coverage mathematical definition from source code |
| `x2_chemical_identity_verification.md` | X2 molecule identity verification |
| `dataset_join_independent_verification.md` | Dataset join wording issue and correction |
| `external_conformal_assumptions_audit.md` | X1/X2 conformal assumptions analysis |
| `manuscript_claims_vs_auditor_interpretation.md` | All claims status with corrections |
| `numerical_consistency_check.md` | Numerical consistency check |
| `stage4_8_1_master_report.md` | This master report |

---

**End of Stage 4.8.1 audit. All source files remain unmodified. All findings are evidence-based with exact source paths and line numbers.**
