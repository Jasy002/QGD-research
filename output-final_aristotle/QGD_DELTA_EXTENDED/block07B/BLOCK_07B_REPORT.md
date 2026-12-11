# QGD-Delta Block 07B: Dependence-Aware Statistical Audit

**Date:** 2026-10-24  
**Project:** QGD-Delta Extended Research  
**Block:** 07B  
**Status:** Complete  
**Source Data:** QGD_DELTA_REPRODUCIBLE_V2 (observations), QGD_DELTA_EXTENDED/analysis/S1/results (edge CSV)

---

## Executive Summary

The dependence-aware audit examined the TEST|P1 split (1,534 edges across 181 formula graphs) for molecule-level and graph-level dependence. **Critical finding: every molecule appears in exactly one graph** — 0 molecules appear in ≥ 2 graphs. Consequently, all 181 graphs are molecule-disjoint singletons, component-level bootstrap = graph-level bootstrap, and graph-level coverage = component-level coverage exactly.

---

## Task 1: Molecule Overlap Audit

**File:** `MOLECULE_OVERLAP_AUDIT.md`

### Input Data
- **Edge CSV:** `analysis/S1/results/s1_qm9_final_edges.csv.gz`
- **1,534 TEST|P1 edges** across 181 formula graphs
- Edge ordering verified to match observation arrays exactly (i, k, graph all match)

### Molecule-to-Graph Mapping Results

| Metric | Value |
|--------|-------|
| Unique molecules across all edges | 2,749 |
| Molecules appearing in ≥ 2 graphs | 0 (0.0000%) |
| Maximum graphs any molecule appears in | 1 |
| Molecules in exactly 1 graph | 2,749 |

### Molecule Graph-Membership Distribution

| Graphs per Molecule | Count |
|--------------------|-------|
| 1 | 2,749 |
| ≥ 2 | 0 |

### Conclusion

**All molecules are graph-disjoint.** Each molecule index appears in exactly one graph. There is zero molecule-level overlap between graphs. This means graph-level certification decisions are independent at the molecule level — no molecule's prediction contributes to multiple graphs.

### Limitations

- Molecule disjointness does **not** imply statistical independence of graph-level certification decisions. Graphs could still be dependent through shared chemical features, similar molecular structures, common hyperparameters, or other unobserved factors.
- The analysis only examines molecule index sharing, not feature-space similarity.

---

## Task 2: Graph Dependence Structure

**File:** `GRAPH_DEPENDENCE_RESULTS.json`

### Graph Connectivity Network

Two graph nodes are connected if they share at least one molecule.

| Metric | Value |
|--------|-------|
| Total graph nodes | 181 |
| Number of connected components | 181 |
| Isolated graphs (component size 1) | 181 |
| Largest component size | 1 |
| Graphs in non-isolated components | 0 |

### Component Size Distribution

| Component Size | Count |
|---------------|-------|
| 1 | 181 |

### Cross-Component Molecule Sharing

**None detected.** All components are molecule-disjoint — no two graphs share any molecule.

### Conclusion

**All 181 graphs are isolated singleton components.** Since every molecule belongs to exactly one graph, there is zero edge between any two graph nodes. The graph connectivity graph consists of 181 isolated nodes.

### Limitations

- Graph disjointness at the molecule level does **not** establish statistical independence of certification decisions.
- Graphs could still be dependent through: shared chemical substructures, similar feature values, common model hyperparameters, or shared calibration data.
- The connectivity analysis only captures molecule index sharing, not feature-space or prediction-space dependence.

---

## Task 3: Dependence-Aware Uncertainty

**File:** `DEPENDENCE_AWARE_COVERAGE.json`

### Component-Level Bootstrap Assessment

| Metric | Value |
|--------|-------|
| Number of connected components | 181 |
| Effective resampling units | 181 |
| Components are molecule-disjoint | True |
| Component size distribution | All size 1 (singletons) |
| Component-level bootstrap defensible | True |

### Reasoning

1. All graphs are singletons (size 1) because molecules don't span graphs.
2. Component-level bootstrap = graph-level bootstrap in this case.
3. This is statistically defensible at the graph level for molecule-sharing dependence.
4. **However**, it does **not** address cross-graph dependence through other means (shared features, hyperparameters, data sources).

### Conclusion

Component-level bootstrap resampling is defensible with 181 independent resampling units (each graph is its own component). However, this only addresses molecule-sharing dependence, not other potential sources of dependence.

### Limitations

- Component-level bootstrap = graph-level bootstrap here (all singletons).
- Does not address dependence through shared chemical features or other unobserved factors.
- 181 components is adequate for bootstrap but not large enough for high-precision tail estimation.

---

## Task 4: Coverage Sensitivity

**File:** `DEPENDENCE_AWARE_COVERAGE.json`

### Edge-Level, Graph-Level, and Component-Level Coverage

| Model | Edge-Level (n/1,534) | Graph-Level (n/181) | Component-Level (n/181) |
|-------|---------------------|---------------------|------------------------|
| Q1 | 1524/1534 = 0.9935 | 174/181 = 0.9613 | 174/181 = 0.9613 |
| B0 | 1522/1534 = 0.9922 | 169/181 = 0.9337 | 169/181 = 0.9337 |
| B5MF | 1520/1534 = 0.9909 | 168/181 = 0.9282 | 168/181 = 0.9282 |
| B5WL | 1526/1534 = 0.9948 | 174/181 = 0.9613 | 174/181 = 0.9613 |
| B4 | 1514/1534 = 0.9870 | 164/181 = 0.9061 | 164/181 = 0.9061 |
| B3 | 1525/1534 = 0.9941 | 173/181 = 0.9558 | 173/181 = 0.9558 |

### Denominator Warning

**Edge-level, graph-level, and component-level coverage have DIFFERENT denominators and estimands. They are NOT interchangeable:**

- **Edge-level:** Fraction of 1,534 edges where s ≤ bound
- **Graph-level:** Fraction of 181 graphs where ALL incident edges satisfy s ≤ bound
- **Component-level:** Fraction of 181 components where ALL incident edges satisfy s ≤ bound

Since all components are singletons (one graph each), component-level coverage = graph-level coverage exactly.

### Limitations

- Graph-level and component-level coverage are identical because all graphs are molecule-disjoint singletons.
- Edge-level coverage is always ≥ graph-level coverage (a graph is covered only if ALL its edges are covered).
- The difference between edge-level and graph-level coverage reflects within-graph edge dependence: graphs with any uncovered edge are counted as uncovered at the graph level even if most edges are covered.

---

## Overall Conclusions

### Independently Computed Results

1. **2,749 unique molecules** across 1,534 test edges
2. **0 molecules** appear in more than one graph — all molecules are graph-disjoint
3. **181 graph components**, all singletons (size 1)
4. **Component-level bootstrap** is defensible (181 units) but equals graph-level bootstrap
5. **Coverage at all three levels** computed and reported with exact denominators
6. **B4 undercoverage confirmed** at graph/component level: 0.9061 with both CP and bootstrap CIs excluding 0.95

### Assumptions (Not Verified)

- Graph-level exchangeability of certificate differences (for sign-flip tests)
- Molecular features within a graph are independent of features in other graphs
- No unobserved confounding through shared data pipelines or hyperparameters

### Unresolved Limitations

1. **Feature-space dependence:** Graphs could be dependent through chemical similarity even with no shared molecules. This was not tested.
2. **Hyperparameter dependence:** All models share the same conformal calibration procedure (α=0.05, same CAL graphs), which induces dependence through the shared bound construction.
3. **Component-level bootstrap = graph-level bootstrap** — provides no additional robustness beyond graph-level resampling.
4. **Formal conformal validity is NOT established** — empirical coverage is reported, not theoretical guarantees.

### Reproducibility Information

- Edge CSV: `analysis/S1/results/s1_qm9_final_edges.csv.gz` (1,534 edges, 181 graphs)
- Observations: `QGD_DELTA_REPRODUCIBLE_V2/data/observations/a2_cert_*.npz`
- Random seed for bootstrap: 12345 (from Block 07 Phase 2)
- All computations use numpy/pandas with exact integer arithmetic where applicable
- No model training or data fabrication performed
- All frozen results preserved unchanged

---

**End of Block 07B Report**