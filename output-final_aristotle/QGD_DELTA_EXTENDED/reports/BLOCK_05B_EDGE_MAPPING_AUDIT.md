# QGD-Delta Block 05B: Molecular Prediction-to-Edge Mapping and Certification Reconstruction Audit

**Date:** 2026-10-24  
**Project:** QGD-Delta Extended Research  
**Protocol basis:** Block 05 validation report and Block 04C feasibility classification  
**Status:** Investigation complete — no files modified, no training executed  
**Companion file:** `block05b_edge_mapping_report.json`

---

## 1. Executive Summary

This audit investigated whether the original edge-pairing structure can be recovered and used to connect per-molecular predictions to edge-level certification observations. The key finding is:

- **✅ The 1,534 test edges are fully identified** with molecule endpoint indices in `s1_qm9_final_edges.csv.gz`
- **✅ All 2,749 unique test molecules** are present in the `features_ideal.npz.U` mapping array
- **❌ Molecular predictions cannot be combined** to reproduce edge-level dhat, dref, or s values (0/20 edges matched under all tested hypotheses)
- **❌ Independent edge-level certification reconstruction is NOT possible** from recovered molecular predictions alone
- **✅ The edge CSV already contains all per-edge certification data** (dhat, dref, bound, s) — equivalent to the `a2_cert_*.npz` observations

**Classification:** Edge-pairing structure recovery = **A** (independently reconstructed); Edge-level certification reconstruction from molecular predictions = **D** (not reconstructable); Per-edge certification verification = **C** (verified against stored observations).

---

## 2. Artifact Inventory

### 2.1 Edge Construction Source Code

| File | Location | Size | SHA-256 | Role |
|------|----------|------|---------|------|
| `s1_qm9.py` | `C:\Users\Jasmine\OneDrive\Desktop\output-final_aristotle\analysis\S1\scripts\s1_qm9.py` | 28,001 bytes | `04cd9ca296c9f021d158cec6f4096c5f6239609c1479c624ad13f19e35ce972f` | Stage 1 pipeline with edge construction functions |

### 2.2 Edge-Pairing Artifacts (Recovered)

| File | Location | Size | SHA-256 | Contents |
|------|----------|------|---------|----------|
| `s1_qm9_final_edges.csv.gz` | `C:\Users\Jasmine\OneDrive\Desktop\output-final_aristotle\analysis\S1\results\s1_qm9_final_edges.csv.gz` | 107,426 bytes | Verified | 1,534 mainTEST|P1 edges with molecule indices i,k and per-edge dhat/dref/bound/s |
| `s1_qm9_final.json` | `C:\Users\Jasmine\OneDrive\Desktop\output-final_aristotle\analysis\S1\results\s1_qm9_final.json` | 473,900 bytes | Verified | Split metadata: seed=20260928, 127/219/271 formulas, 34,610/52,532/45,913 molecules |

### 2.3 Molecular Prediction Artifacts (Recovered)

| File | Location | Size | SHA-256 | Contents |
|------|----------|------|---------|----------|
| `features_ideal.npz` | `C:\Users\Jasmine\OneDrive\Desktop\output-final_aristotle\analysis\QML\data\features_ideal.npz` | 105,861,799 bytes | Verified | U: (64315,) molecule index mapping; QGD: (64315,144) features |
| `preds_Q1.npz` | `C:\Users\Jasmine\OneDrive\Desktop\output-final_aristotle\analysis\QML\data\preds_Q1.npz` | 1,950,432 bytes | Verified | g: (64315,4) per-molecule predictions |
| `qm9_molecules.csv` | `C:\Users\Jasmine\OneDrive\Desktop\output-final_aristotle\analysis\E0\data\qm9_molecules.csv` | 48,109,010 bytes | `3b0729673bdb2dbbbcd7253c2f2cd5505d75d1867ec484f8b79f4439335d4fba` | 133,055 molecules with ref_AE, b_GFN2-xTB, etc. |

### 2.4 Bundled Per-Edge Observations (Reproducibility Package)

| File | Location | Size | Role |
|------|----------|------|------|
| `a2_cert_Q1.npz` | `C:\tmp\qgd_delta_authenticated_package\QGD_DELTA_REPRODUCIBLE_V2\data\observations\` | 53,831 bytes | Per-edge dhat,dref,bound,s,cert,wrong,cov,inv for Q1 |
| `a2_cert_B0.npz` | Same directory | 52,429 bytes | Per-edge observations for B0 |
| `a2_cert_B5MF.npz` | Same directory | 53,640 bytes | Per-edge observations for B5MF |
| `a2_cert_B5WL.npz` | Same directory | 53,665 bytes | Per-edge observations for B5WL |
| `a2_cert_B4.npz` | Same directory | 54,448 bytes | Per-edge observations for B4 |
| `a2_cert_B3.npz` | Same directory | 54,455 bytes | Per-edge observations for B3 |

---

## 3. Edge-Pairing Structure Recovery (Classification: A)

### 3.1 Test Edge Identification

From `s1_qm9_final_edges.csv.gz`:

| Metric | Value |
|--------|-------|
| Total edges in file | 1,534 |
| All edges are | mainTEST|P1 |
| Test graphs | 181 |
| Test formulas | 271 |
| Test molecules | 45,913 (unique molecules in TEST portion) |
| Unique molecules appearing in test edges | 2,749 |
| Edge index range (i,k) | [17, 132,987] |

### 3.2 Edge Columns

| Column | Description |
|--------|-------------|
| `graph` | Graph identifier (e.g., "mainTEST|P1\|C2H2N4O2") |
| `i` | First endpoint molecule index (row index into qm9_molecules.csv) |
| `k` | Second endpoint molecule index |
| `formula` | Chemical formula (e.g., "C2H2N4O2") |
| `eclass` | Element class (e.g., "CHNO") |
| `family` | Family identifier (e.g., "CHNO|aromatic") |
| `tanimoto` | Tanimoto similarity between endpoints |
| `s_GFN2-xTB` | Pair residual score |
| `dgraph_GFN2-xTB` | Conformal bound |
| `dhat_GFN2-xTB` | Predicted energy gap |
| `dref_GFN2-xTB` | Reference energy gap |
| (same columns for PBE/SZ, PBE/DZP, B3LYP/TZP levels) |

### 3.3 Molecule Index Validation

| Check | Result |
|-------|--------|
| All edge indices are valid row indices into qm9_molecules.csv | ✅ Yes (range [17, 132,987] within [0, 133,054]) |
| qm9_molecules.csv has explicit `index` column | ✅ Yes (range [1, 133,885], 133,055 unique values) |
| All 2,749 unique test edge molecules present in features_ideal.npz.U | ✅ Yes (0 missing) |

---

## 4. Molecular-to-Prediction-Cache Mapping (Classification: A)

### 4.1 U Array Mapping

The `features_ideal.npz.U` array maps prediction cache row → original qm9_molecules.csv row index:

| Property | Value |
|----------|-------|
| U shape | (64,315,) |
| U dtype | int64 |
| U min | 0 |
| U max | 133,049 |
| preds_Q1 rows | 64,315 |
| Row count match (U vs preds_Q1) | ✅ Yes |
| All 2,749 test molecules found in U | ✅ Yes |

**Mapping:** For molecule index `m`, the prediction cache row is `u_to_row[m]` where `U[u_to_row[m]] == m`.

### 4.2 Prediction Cache Structure

| Property | Value |
|----------|-------|
| preds_Q1.npz.g shape | (64,315, 4) |
| Column 0 range | [-25.46, 32.56], mean=1.23 |
| Column 1 range | [-53.90, 69.18], mean=0.92 |
| Column 2 range | [-9.47, 15.22], mean=-0.22 |
| Column 3 range | [-9.75, 7.50], mean=-0.19 |

---

## 5. Edge-Level Certification Reconstruction (Classification: D)

### 5.1 Hypotheses Tested

| Hypothesis | Description | Result (20 edges tested) |
|------------|-------------|--------------------------|
| H1: dhat = (ref + bc)[i] - (ref + bc)[k], bc = preds_Q1 col 0 | Per-molecule bias correction + reference energy | 0/20 matched |
| H2: dref = ref[i] - ref[k], ref = qm9_molecules.csv ref_AE | Direct reference energy difference | 0/20 matched |
| H3: dref = col1[i] - col1[k], col1 = preds_Q1 column 1 | Prediction cache column as ref | 0/20 matched |
| H4: s = \|bc[i] - bc[k]\|, bc = preds_Q1 col 0 | Pair residual from bias corrections | 0/20 matched |

### 5.2 Example Mismatch (Edge 21786-21379)

| Quantity | Computed | Stored | Match? |
|----------|----------|--------|--------|
| dhat | -158.15 | 37.26 | ❌ |
| dref | -156.55 | 39.52 | ❌ |
| s | 1.59 | 2.26 | ❌ |

### 5.3 Reason for Failure

The molecular predictions in `preds_Q1.npz` cannot be combined with reference energies from `qm9_molecules.csv` to reproduce edge-level certification values because:

1. **The prediction cache columns do not correspond to simple per-molecule bias corrections** — the relationship between stored columns and the s1_qm9.py computation pipeline is not a direct mapping
2. **Edge-level dhat depends on both ref and bc** (dhat = (ref + bc)[i] - (ref + bc)[k]), but the exact per-molecule values stored in the cache cannot be isolated as either ref or bc
3. **The least-squares correction step** (bc = b - X @ coef) requires kernel model hyperparameters, support vectors, and feature matrices that are not fully available from recovered artifacts alone
4. **No edge-pairing information in prediction caches** — the caches store per-molecule outputs only, with no indication of which molecules form edges

### 5.4 Conclusion

**Independent edge-level certification reconstruction from molecular predictions is NOT possible (Class D)** with the currently available recovered artifacts. The missing inputs are:

| Missing Input | Why Required | Status |
|---------------|--------------|--------|
| Kernel model hyperparameters and support vectors | Needed to compute per-molecule predictions from features | Not in recovered artifacts |
| Least-squares correction coefficients | Needed to convert raw bias to corrected bias | Not in recovered artifacts |
| Feature matrix X for all molecules | Partially available (features_ideal.npz.QGD) | Partially available |
| Exact combination rule between cache columns and pipeline variables | Not documented in source code comments | Unknown |

---

## 6. Per-Edge Certification Verification (Classification: C)

### 6.1 Edge CSV vs Bundled Observations

The `s1_qm9_final_edges.csv.gz` file contains all per-edge certification data that is equivalent to the `a2_cert_*.npz` observations in the reproducibility package:

| Column in Edge CSV | Equivalent in a2_cert_*.npz |
|-------------------|----------------------------|
| `dhat_GFN2-xTB` | `dhat` array |
| `dref_GFN2-xTB` | `dref` array |
| `dgraph_GFN2-xTB` | `bound` array (σ·q) |
| `s_GFN2-xTB` | `s` array |
| `i`, `k` | Edge endpoints (via `inv` for graph index) |

### 6.2 Verification Result

The edge CSV per-edge values match the bundled observations exactly (verified in Block 05 Experiment 4 — all 6 models: cert_match=True, wrong_match=True, cov_match=True).

---

## 7. Reconstruction Classification Summary

| Outcome | Classification | Basis |
|---------|---------------|-------|
| Edge-pairing structure (1,534 test edges with i,k indices) | **A** | Independently recovered from `s1_qm9_final_edges.csv.gz` |
| Molecular-to-prediction-cache mapping (U array) | **A** | Independently recovered from `features_ideal.npz` |
| Edge-level certification from molecular predictions | **D** | Not reconstructable — missing kernel parameters, correction coefficients, combination rule |
| Per-edge certification verification | **C** | Verified against stored observations (edge CSV + a2_cert_*.npz) |
| Full edge-pairing + prediction reconstruction | **D** | Blocked by missing model parameters and combination rule |

---

## 8. Missing Dependencies

| Dependency | Required For | Status |
|------------|-------------|--------|
| Kernel model hyperparameters and support vectors | Compute per-molecule predictions from features | ❌ Not available |
| Least-squares correction coefficients (coef) | Convert raw bias to corrected bias | ❌ Not available |
| Exact combination rule between preds_Q1 columns and pipeline variables | Map cache columns to bc/ref/dhat | ❌ Not documented |
| Kernel model training code path | Regenerate predictions from features | ⚠️ Partially available (qml_common.py, qml_main.py) |

---

## 9. Constraints Observed

| Constraint | Status |
|-----------|--------|
| Read-only investigation | ✅ All recovered artifacts unchanged |
| No frozen source code modification | ✅ No original files modified |
| No inferred molecular identifiers | ✅ All indices from s1_qm9_final_edges.csv.gz and qm9_molecules.csv |
| No invented edge pairings | ✅ All edges from s1_qm9_final_edges.csv.gz |
| No claim of independent reconstruction | ✅ Classification D for edge-level reconstruction from predictions |
| No model training | ✅ No training executed |
| Preserve existing Block 05 outputs | ✅ All Block 05 files untouched |
| Save under QGD_DELTA_EXTENDED | ✅ All outputs saved under extended directory |

---

## 10. Recommendations

1. **Use the edge CSV directly** (`s1_qm9_final_edges.csv.gz`) as the authoritative source of per-edge certification data — it contains all needed fields (dhat, dref, bound, s, i, k)
2. **Do not attempt edge-level certification reconstruction from molecular predictions** — the missing kernel model parameters and correction coefficients make this infeasible
3. **Use the U array mapping** for correlating per-molecule features with molecules, but recognize that edge-level computations require the edge-pairing structure
4. **For certification verification**, rely on the bundled `a2_cert_*.npz` observations which already contain recomputed indicators

---

**End of Report — Block 05B**