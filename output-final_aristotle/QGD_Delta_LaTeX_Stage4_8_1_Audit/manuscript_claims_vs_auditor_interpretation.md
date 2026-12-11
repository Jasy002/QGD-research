# QGD-Delta — Stage 4.8.1: Manuscript Claims vs Auditor Interpretation

**Project root:** `C:\AristotleProjects\drug000_full\output-final_aristotle\`
**Audit type:** READ-ONLY source-level verification
**Date:** 2026-11-15

---

## A. Introduction

This audit compares the actual manuscript text (QGD_Delta_Manuscript/01_FINAL_MANUSCRIPT.md) against the Stage 4.8 auditor interpretations. For each claim, we quote the exact manuscript text, identify the location, and determine whether the claim is actually wrong, ambiguous, or merely capable of being misread.

---

## B. Claim CR1: "no molecule dropped" (§3.1 line 142)

### Exact Manuscript Wording

> "MultiXC-QM9 [15] was inner-joined with the QM9-G4(MP2) data [13] on the QM9 index, giving 133,055 molecules containing C, H, N, O and F with 1–9 heavy atoms (**no molecule dropped**)."

### Source Evidence

| Metric | Value | Source | Status |
|--------|-------|--------|--------|
| MultiXC-QM9 input rows | 133,055 | `a0_data_provenance.json` line 4 | VERIFIED |
| QM9-G4(MP2) input rows | 133,858 | `a0_data_provenance.json` line 5 | VERIFIED |
| Inner join output rows | 133,055 | `a0_data_provenance.json` line 6 | VERIFIED |
| MultiXC-QM9 rows dropped | 0 | `a0_data_provenance.json` line 19 | VERIFIED |
| QM9-G4(MP2)-only rows excluded | 803 | 133,858 − 133,055 = 803 | VERIFIED |
| Inner join on QM9 index | VERIFIED | `prep_qm9.py` line 20: `how="inner"` | VERIFIED |

### Auditor Interpretation

The phrase "no molecule dropped" is accurate for MultiXC-QM9 (0 rows dropped from that side) but **misleading** if read as "no molecules from either dataset were dropped." 803 QM9-G4(MP2)-only molecules were excluded by the inner join.

### Auditor's Proposed Correction

Change to "(no MultiXC-QM9 rows dropped; 803 QM9-G4(MP2)-only molecules had no MultiXC-QM9 match and were excluded)" or "(no MultiXC-QM9 rows dropped by the inner join)".

### Auditor's Assessment

**This is a clarification issue, not a factual error.** The manuscript statement is literally true for MultiXC-QM9 (the left table in the inner join), but could be misread as applying to both datasets. The manuscript does not claim "no molecules from either dataset were dropped."

---

## C. Claim CR2: Ablation Cross-Reference (§4.4 line 408)

### Exact Manuscript Wording

> "(stored results: `results/controls/controls.json`, `stage1_controls.feature_blocks`)."

### Source Evidence

| Item | Value | Source | Status |
|------|-------|--------|--------|
| Ablation counts match controls.json | VERIFIED | `controls.json` `stage1_controls.feature_blocks` |
| Ablation counts match manuscript | VERIFIED | QGD-Δ PN only: 76, MF PN only: 230; QGD-Δ EL only: 349, MF EL only: 302; QGD-Δ BO only: 307, MF BO only: 299 |
| Feature dimensions verified | VERIFIED | `qgd.py` lines 16-18: KMAX=10, len(ELEMS)=4, len(BORDERS)=4, NFEAT_PER_T=18, 18×8=144 |

### Auditor Interpretation

`stage1_controls.feature_blocks` is a **JSON key within** `results/controls/controls.json`, NOT a separate file. The phrasing could be read as referring to two separate sources: (1) the file `results/controls/controls.json` and (2) an object `stage1_controls.feature_blocks`. While the second part does exist as a JSON key within the first file, the phrasing is ambiguous.

### Auditor's Proposed Correction

Change to "(stored results: `results/controls/controls.json`, key `stage1_controls.feature_blocks`)" or simply "(stored results: `results/controls/controls.json`)".

### Auditor's Assessment

**This is a documentation clarity issue, not a factual error.** The data source is correct; the phrasing could be clearer.

---

## D. Claim CR3: X2 graph_coverage=0.0 (§7.2 Table 6 Panel B)

### Exact Manuscript Wording

> "External X2 (C8H8, single graph, W1-F12 reference) | B0 180/2, Q1 211/1, B5MF 403/8, B5WL 552/1, B4 535/1, B3 531/0 | certified/wrong; single formula graph"

### Source Evidence

| Model | n_cert | n_wrong | graph_coverage | Source |
|-------|--------|---------|----------------|--------|
| B0 | 180 | 2 | 0.0 | `qml_external.json` line 167-168 |
| Q1 (QGD-Δ) | 211 | 1 | 0.0 | `qml_external.json` line 192-193 |
| B5MF | 403 | 8 | 0.0 | `qml_external.json` line 267-268 |
| B5WL | 552 | 1 | 0.0 | `qml_external.json` line 292-293 |
| B4 | 535 | 1 | 0.0 | `qml_external.json` line 242-243 |
| B3 | 531 | 0 | 0.0 | `qml_external.json` line 217-218 |

### Auditor Interpretation

graph_coverage=0.0 for all models on X2 means at least one edge in the single X2 graph has $|bc[i] - bc[k]| > \sigma \cdot q_{GM}$. It does NOT mean all certificates are incorrect or that conformal validity fails.

**Key counter-example:** B3 has graph_coverage=0.0 but n_wrong=0 (all certificates correct). This definitively proves graph_coverage does not measure certificate correctness.

### Auditor's Proposed Correction

Add clarification that graph_coverage=0.0 for X2 means "at least one edge in the single graph has $|bc[i] - bc[k]| > \sigma \cdot q_{GM}$", not "all certificates are incorrect" or "conformal validity fails."

### Auditor's Assessment

**This is a documentation clarity issue.** The manuscript reports graph_coverage=0.0 factually (it's true for all models on X2), but readers may misinterpret it as a statement about certificate correctness or conformal validity failure.

---

## E. Claim CR4: X1 graph_coverage=0.95 (§7.2 Table 6 Panel B)

### Exact Manuscript Wording

> "External X1 (40 graphs, 79 pairs, 10–14 heavy atoms) | B0 4, Q1 3, B5MF 17, B5WL 8, B4 7, B3 11 | MF coverage 0.75 with 2 wrong; underpowered"

### Source Evidence

| Model | n_cert | n_wrong | graph_coverage | graph_coverage_cp | Source |
|-------|--------|---------|----------------|-------------------|--------|
| B0 | 4 | 0 | 0.95 | [0.8308, 0.9939] | `qml_external.json` line 17 |
| Q1 (QGD-Δ) | 3 | 0 | 0.95 | [0.8308, 0.9939] | `qml_external.json` line 42 |
| B5MF | 17 | 2 | 0.75 | [0.5880, 0.8731] | `qml_external.json` line 114 |
| B5WL | 8 | 0 | 0.95 | [0.8308, 0.9939] | `qml_external.json` line 139 |
| B4 | 7 | 0 | 0.95 | [0.8308, 0.9939] | `qml_external.json` line 90 |
| B3 | 11 | 0 | 0.925 | [0.7961, 0.9843] | `qml_external.json` line 67 |

### Auditor Interpretation

graph_coverage=0.95 means 38 out of 40 X1 graphs have all edges within bound. It does NOT mean 95% of certificates are correct.

**Key distinction:**
- QGD-Δ: graph_coverage=0.95, n_cert=3, n_wrong=0 → all 3 certified edges are correct
- Mean-Field: graph_coverage=0.75, n_cert=17, n_wrong=2 → 2 incorrect certificates despite graph_coverage=0.75
- Gradient Boosting: graph_coverage=0.925, n_cert=11, n_wrong=0 → all 11 certified edges correct despite graph_coverage=0.925

graph_coverage measures $|bc[i] - bc[k]| > \sigma \cdot q_{GM}$ per edge (bond-corrected error difference), NOT whether certified edges are correct ($|\hat{d}| > \sigma \cdot q_{GM}$ AND sign wrong).

### Auditor's Proposed Correction

Clarify that graph_coverage measures fraction of graphs where all edges satisfy the conformal bound, NOT fraction of correct certificates.

### Auditor's Assessment

**This is a documentation clarity issue.** The manuscript reports graph_coverage values factually (they're accurate), but readers may misinterpret them as "fraction of correct certificates."

---

## E. Claims That Are Correctly Stated

| # | Claim | Location | Status |
|---|-------|----------|--------|
| QGD-Δ certified 352 pairs, B0 certified 287 pairs | Abstract line 21; §4.1 line 359 | VERIFIED |
| QGD-Δ − B0 = +65, CI [39, 92], p = 4.39×10⁻⁶ | Abstract line 22; §4.1 line 361 | VERIFIED |
| Mean-field certified 358, QGD-Δ − MF = −6 | Abstract line 23; §4.2 line 370 | VERIFIED |
| QGD-Δ predictions correlated with MF at r = 0.85 (molecule), 0.73 (pair) | Abstract line 24; §4.2 line 372 | VERIFIED |
| WL certified 523, fingerprint 505, GB 615 | Abstract line 25; §4.3 line 386 | VERIFIED |
| Fingerprint kernel under-covered (coverage 0.906) | Abstract line 25; §4.3 line 390 | VERIFIED |
| Gradient boosting used ~4.3× more training data | Abstract line 26; §3.10 line 243; §4.3 line 393 | VERIFIED |
| Finite-shot setup A: 242.9 ± 26.0 | §6 line 450-454 | VERIFIED |
| Finite-shot setup B: 19.15 ± 7.8 | §6 line 456-457 | VERIFIED |
| Finite-shot setup C: 11.6 ± 5.0 | §6 line 462-464 | VERIFIED |
| B3LYP/TZP reversal: QGD-Δ − B0 = −24 | §7.1 line 479 | VERIFIED |
| X1: Q1=3, B0=4, MF=17/2/0.75 | §7.2 line 491-492 | VERIFIED |
| X2: Q1=211/1, B0=180/2, MF=403/8 | §7.2 line 493-494 | VERIFIED |
| No quantum hardware used | §3.5 line 181-182; Abstract line 19 | VERIFIED |
| No claim of quantum advantage | §1 line 92-93; Abstract line 30 | VERIFIED |

---

## F. Summary Status Table

| Category | Count | Items |
|----------|-------|-------|
| Claims verified as accurate | 15 | C1-C15 |
| Claims requiring clarification (wording only) | 4 | CR1-CR4 |
| Claims requiring omission | 0 | None |
| Claims appropriately qualified | 6 | C1-C6 (frozen draw, classical baselines, quantum attribution, finite shots, secondary levels, training draws) |

---

## G. Overall Assessment

The QGD-Δ manuscript's numerical results are **fully supported by source evidence**. All certificate counts, p-values, confidence intervals, and table values match the committed result files exactly. The manuscript appropriately qualifies all its main claims (single draw, classical baselines stronger, no quantum attribution, finite-shot failure, secondary level dependence).

Four wording issues require author attention:
1. **"no molecule dropped"** (§3.1 line 142) should be clarified to specify that no MultiXC-QM9 rows were dropped (803 QM9-G4(MP2)-only molecules were excluded by the inner join)
2. **"stage1_controls.feature_blocks"** (§4.4 line 408) should be clarified as a JSON key within `controls.json`, not a separate file
3. **X2 graph_coverage=0.0** (§7.2 Table 6 Panel B) should not be interpreted as conformal validity failure — it measures $|bc[i] - bc[k]| > \sigma \cdot q_{GM}$ per graph, not certificate correctness
4. **X1 graph_coverage=0.95** (§7.2 Table 6 Panel B) should not be interpreted as "95% of certificates correct" — it measures fraction of graphs where all edges are within bound

No scientific results, equations, methods, or conclusions need to be changed. The manuscript is ready for the editorial corrections identified above.
