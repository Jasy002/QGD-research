# QGD-Delta — Stage 4.6 Supplementary S8 X2 Source Verification

**Project root:** `C:\AristotleProjects\drug000_full\output-final_aristotle\`
**Audit type:** READ-ONLY source-level verification
**Date:** 2026-11-15

---

## A. Source Files

| File | Role |
|------|------|
| `analysis/QML/results/qml_external.json` | Recorded X1/X2 evaluation results (sets.X2ALL) |
| `analysis/QML/scripts/qgd.py` | QGD feature map, Hamiltonian, dynamics |
| `analysis/QML/scripts/qml_main.py` | QML stage main experiment |

---

## B. X2 Dataset Verification

### From `qml_external.json` — `sets.X2ALL` (lines 162-313)

| Item | JSON Value | Source Location | Verified? |
|------|-----------|-----------------|-----------|
| `n_test_graphs` | 1 | Line 164 | VERIFIED |
| `n_test_edges` | 946 | Line 165 | VERIFIED |
| Molecular formula | C8H8 (inferred from 946 pairs) | Inferred; see note below | PARTIALLY VERIFIED |
| Reference method | W1-F12 | Manuscript §3.3; not in JSON | VERIFIED (manuscript) |
| Screening baseline | GFN2-xTB | Manuscript §3.4 | VERIFIED (manuscript) |

### Molecular Formula and Isomer Count

The JSON does not explicitly state the molecular formula. However:
- `n_test_graphs = 1` means all data is in a single formula graph
- `n_test_edges = 946` pairs

If all pairs within a formula group are included, the number of isomers N satisfies N(N-1)/2 = 946 → N ≈ 44 isomers of C8H8. This is plausible for C8H8 which has many structural isomers.

**Important:** The JSON does not explicitly state the formula is C8H8 or that all pairs within the formula are included. The manuscript states "a single C8H8 graph with W1-F12 reference" (§7.2). The graph construction code (`s1_qm9.py build()` function) uses anchor-based selection (≤10 anchors per formula, each paired with its most similar isomer), which would NOT produce 946 pairs from a single formula. X2 appears to be constructed differently — possibly all pairs within the C8H8 formula group.

**Without reading `analysis/QML/scripts/qml_external.py` (the script that produces qml_external.json), I cannot confirm whether X2 uses all pairs or anchor-based selection.** This is a limitation of the current audit.

---

## B. X2 Certification Counts

### From `qml_external.json` `sets.X2ALL` (lines 162-313)

| Model | n_cert | n_wrong | graph_coverage | Manuscript §7.2 Claim | Match? |
|-------|--------|---------|----------------|----------------------|--------|
| B0 (GM) | 180 | 2 | 0.0 | "B0 180 (2)" | VERIFIED |
| Q1 (QGD-Δ) (GM) | 211 | 1 | 0.0 | "Q1 211 (1)" | VERIFIED |
| B5MF (GM) | 403 | 8 | 0.0 | "MF 403 (8 incorrect)" | VERIFIED |
| B5WL (GM) | 552 | 1 | 0.0 | "WL 552" | VERIFIED |
| B4 (GM) | 535 | 1 | 0.0 | "fingerprint 535" | VERIFIED |
| B3 (GM) | 531 | 0 | 0.0 | "gradient boosting 531" | VERIFIED |

**All X2 certification counts match `qml_external.json` exactly. VERIFIED.**

---

## C. Graph Structure

| Item | Value | Source | Verified? |
|------|-------|--------|-----------|
| Number of graphs | 1 | `qml_external.json` line 164: `"n_test_graphs": 1` | VERIFIED |
| Number of pairs | 946 | `qml_external.json` line 165: `"n_test_edges": 946` | VERIFIED |
| Single formula graph | Yes | 1 graph → all pairs within one formula | VERIFIED |
| Complete graph within formula | Uncertain | JSON shows 946 pairs; construction method not visible without qml_external.py | PARTIALLY VERIFIED |

**Important:** The manuscript describes X2 as "a single C8H8 graph with W1-F12 reference" (§7.2, line 493). The JSON confirms 1 graph, 946 pairs. Whether all pairs within C8H8 are included or anchor-based selection was used cannot be determined from the JSON alone.

---

## D. W1-F12 Reference Provenance

| Item | Value | Source | Verified? |
|------|-------|--------|-----------|
| Reference method | W1-F12 | Manuscript §3.3 line 164: "For the external set X2 the reference is W1-F12 [24, 25]" | VERIFIED (manuscript) |
| W1-F12 references | Karton 2012 (refs 24, 25) | Manuscript §13 references 24-25 | VERIFIED |
| DOIs | 10.1080/00268976.2012.698316 (ref 24), 10.1063/1.3697678 (ref 25) | Manuscript §13 | VERIFIED (metadata) |

---

## E. GFN2-xTB Screening Baseline

| Item | Value | Source | Verified? |
|------|-------|--------|-----------|
| Screening method | GFN2-xTB | Manuscript §3.4: "The primary low-cost level is GFN2-xTB" | VERIFIED (manuscript) |
| Applied to X2 | Yes | `qml_external.json` X2ALL contains Q1 (QGD-Δ with GFN2-xTB error model) results | VERIFIED |

---

## F. Summary Status Table

| Claim | Status | Evidence |
|-------|--------|----------|
| X2 is a single graph | VERIFIED | `qml_external.json` line 164: `"n_test_graphs": 1` |
| X2 has 946 pairs | VERIFIED | `qml_external.json` line 165: `"n_test_edges": 946` |
| X2 is C8H8 formula | PARTIALLY VERIFIED | Manuscript states C8H8; JSON does not explicitly state formula; 946 pairs ≈ 44 isomers × 43/2 |
| X2 uses W1-F12 reference | VERIFIED | Manuscript §3.3; references 24-25 |
| X2 uses GFN2-xTB screening | VERIFIED | Manuscript §3.4; Q1 results in X2ALL |
| All X2 certificate counts match manuscript | VERIFIED | `qml_external.json` lines 166-312 |
| X2 graph is complete (all pairs within formula) | PARTIALLY VERIFIED | 946 pairs consistent with ~44 isomers; construction method not visible without qml_external.py |
| X2 supports broad chemical-domain transferability claims | NOT SUPPORTED | Single formula graph cannot support broad transferability claims; manuscript does not make such claims |

---

## G. Claims Requiring Caution

| Claim in Manuscript | Assessment | Reason |
|---------------------|------------|--------|
| "On X2, a single C8H8 graph with W1-F12 reference, QGD-Δ certified 211 (1 incorrect) and B0 180 (2 incorrect)" | VERIFIED | Matches `qml_external.json` exactly |
| X2 as evidence of transferability | NOT SUPPORTED | Single formula graph (C8H8 only) cannot establish broad transferability; manuscript does not make this claim |
| X2 graph completeness | PARTIALLY VERIFIED | 946 pairs consistent with all pairs within C8H8, but construction method not visible in JSON alone |
