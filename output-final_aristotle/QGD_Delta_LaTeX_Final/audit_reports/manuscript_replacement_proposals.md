# QGD-Delta — Stage 4.8.2: Manuscript Replacement Proposals

**Project root:** `C:\AristotleProjects\drug000_full\output-final_aristotle\`
**Audit type:** READ-ONLY source-level verification
**Date:** 2026-11-15

---

## Summary of Corrections Applied

All corrections are **wording clarifications only**. No scientific results, equations, methods, or conclusions were changed.

---

## Correction 1: Dataset Join Wording (§3.1 line 142)

### Current Wording (manuscript line 142)

> "MultiXC-QM9 [15] was inner-joined with the QM9-G4(MP2) data [13] on the QM9 index, giving 133,055 molecules containing C, H, N, O and F with 1–9 heavy atoms (**no molecule dropped**)."

### Problem

The phrase "**no molecule dropped**" is accurate for MultiXC-QM9 (0 rows dropped from that side) but **misleading** if read as "no molecules from either dataset were dropped." 803 QM9-G4(MP2)-only rows were excluded by the inner join.

### Evidence

| Metric | Value | Source |
|--------|-------|--------|
| MultiXC-QM9 input rows | 133,055 | `a0_data_provenance.json` line 4 |
| QM9-G4(MP2) input rows | 133,858 | `a0_data_provenance.json` line 5 |
| Inner join output rows | 133,055 | `a0_data_provenance.json` line 6 |
| MultiXC-QM9 rows dropped | 0 | `a0_data_provenance.json` line 19 |
| QM9-G4(MP2)-only rows excluded | 803 | 133,858 − 133,055 = 803 |
| Inner join on QM9 index | VERIFIED | `prep_qm9.py` line 20: `how="inner"` |

### Recommended Replacement

> "giving 133,055 molecules containing C, H, N, O and F with 1–9 heavy atoms (**no MultiXC-QM9 rows dropped**; 803 QM9-G4(MP2)-only molecules had no MultiXC-QM9 match and were excluded)."

Or more concisely:

> "giving 133,055 molecules containing C, H, N, O and F with 1–9 heavy atoms (**no MultiXC-QM9 rows dropped by the inner join**)."

---

## Correction 2: Ablation Cross-Reference (§4.4 line 408)

### Current Wording

> "(stored results: `results/controls/controls.json`, `stage1_controls.feature_blocks`)."

### Problem

`stage1_controls.feature_blocks` could be read as a separate file, when it is actually a **JSON key within** `results/controls/controls.json`.

### Source Evidence

| Item | Value | Source | Status |
|------|-------|--------|--------|
| Ablation counts (76/230, 349/302, 307/299) match `controls.json` | `controls.json` `stage1_controls.feature_blocks` | VERIFIED |

### Recommended Replacement

> "(stored results: `results/controls/controls.json`, key `stage1_controls.feature_blocks`)"

Or more concise:

> "(stored results: `results/controls/controls.json`)"

---

## Correction 3: X2 graph_coverage=0.0 Interpretation (§7.2 Table 6 Panel B)

### Current Wording

> "External X2 (C8H8, single graph, W1-F12 reference) | B0 180/2, Q1 211/1, B5MF 403/8, B5WL 552/1, B4 535/1, B3 531/0 | certified/wrong; single formula graph"

### Problem

graph_coverage=0.0 for all models on X2 could be misread as "all certificates are incorrect" or "conformal validity fails." In reality, graph_coverage measures whether all edges in a graph satisfy $|bc[i] - bc[k]| \le \sigma \cdot q_{GM}$. With 946 edges in a single graph, at least one edge exceeds the bound, so graph_coverage=0.0 for ALL models — including B3 which has 0 wrong certificates.

### Source Evidence

| Model | n_cert | n_wrong | graph_coverage | Source |
|-------|--------|---------|----------------|--------|
| B0 | 180 | 2 | 0.0 | `qml_external.json` line 167-168 |
| Q1 (QGD-Δ) | 211 | 1 | 0.0 | `qml_external.json` line 192-193 |
| B5MF | 403 | 8 | 0.0 | `qml_external.json` line 267-268 |
| B5WL | 552 | 1 | 0.0 | `qml_external.json` line 292-293 |
| B4 | 535 | 1 | 0.0 | `qml_external.json` line 242-243 |
| B3 | 531 | 0 | 0.0 | `qml_external.json` line 217-218 |

### Recommended Wording

> "External X2 (C8H8, single graph, W1-F12 reference) | B0 180/2, Q1 211/1, B5MF 403/8, B5WL 552/1, B4 535/1, B3 531/0 | certified/wrong; single graph; graph-level bound coverage 0.0 for all models (single graph, at least one edge exceeds conformal bound per graph; not a conformal validity statement)"

Or more concisely:

> "External X2 (C8H8, single graph, W1-F12 reference): certificate counts as shown; graph-level bound coverage 0.0 for all models (single graph, not a conformal validity statement)."

---

## Correction 4: X1 graph_coverage=0.95 Interpretation (§7.2 Table 6 Panel B)

### Current Wording

> "External X1 (40 graphs, 79 pairs, 10–14 heavy atoms) | B0 4, Q1 3, B5MF 17, B5WL 8, B4 7, B3 11 | MF coverage 0.75 with 2 wrong; underpowered"

### Problem

graph_coverage=0.95 could be misread as "95% of certificates are correct." In reality, graph_coverage measures the fraction of graphs where **all edges** satisfy $|bc[i] - bc[k]| \le \sigma \cdot q_{GM}$. QGD-Δ has graph_coverage=0.95 with 0 wrong certificates, while Mean-Field has graph_coverage=0.75 with 2 wrong certificates.

### Source Evidence

| Model | n_cert | n_wrong | graph_coverage | Source |
|-------|--------|---------|----------------|--------|
| B0 | 4 | 0 | 0.95 | `qml_external.json` line 17 |
| Q1 (QGD-Δ) | 3 | 0 | 0.95 | `qml_external.json` line 42 |
| B5MF | 17 | 2 | 0.75 | `qml_external.json` line 114 |
| B5WL | 8 | 0 | 0.95 | `qml_external.json` line 139 |
| B4 | 7 | 0 | 0.95 | `qml_external.json` line 90 |
| B3 | 11 | 0 | 0.925 | `qml_external.json` line 67 |

### Recommended Wording

> "External X1 (40 graphs, 79 pairs, 10–14 heavy atoms) | B0 4, Q1 3, B5MF 17, B5WL 8, B4 7, B3 11 | certified/wrong; graph-level bound coverage per graph: QGD-Δ 0.95, WL 0.95, fingerprint 0.95, gradient boosting 0.925, mean-field 0.75, B0 0.95"

Or more concisely:

> "External X1 (40 graphs, 79 pairs, 10–14 heavy atoms) | B0 4, Q1 3, B5MF 17, B5WL 8, B4 7, B3 11 | certified/wrong; graph-level bound coverage per graph as shown"

### Author Approval Required?

Yes — this is a clarification of what graph_coverage means.

---

## E. Summary of All Corrections

| # | Location | Original | Correction | Type |
|---|----------|----------|------------|------|
| 1 | §3.1 line 142 | "(no molecule dropped)" | "(no MultiXC-QM9 rows dropped; 803 QM9-G4(MP2)-only molecules had no MultiXC-QM9 match and were excluded)" | Wording clarification |
| 2 | §4.4 line 408 | "(`results/controls/controls.json`, `stage1_controls.feature_blocks`)" | "(`results/controls/controls.json`, key `stage1_controls.feature_blocks`)" | Cross-reference clarification |
| 3 | §7.2 Table 6 Panel B | X2 graph_coverage=0.0 without explanation | Add clarification that graph_coverage measures edge-level bound satisfaction, not certificate correctness | Interpretation clarification |
| 4 | §7.2 Table 6 Panel B | X1 graph_coverage=0.95 without context | Clarify graph_coverage measures fraction of graphs where all edges satisfy bound, not fraction of correct certificates | Interpretation clarification |

---

## F. Summary

| # | Correction | Type | Status |
|---|-----------|------|--------|
| CR1 | Dataset join wording clarification | Wording correction | Author approval required |
| CR2 | Ablation cross-reference clarification | Wording correction | Author approval required |
| CR3 | X2 graph_coverage interpretation clarification | Interpretation clarification | Author approval required |
| CR4 | X1 graph_coverage interpretation clarification | Interpretation clarification | Author approval required |

All four corrections are **wording clarifications only**. No scientific results, equations, or conclusions are changed. The manuscript's scientific content remains intact; only the presentation of certain values and references is clarified.

---
