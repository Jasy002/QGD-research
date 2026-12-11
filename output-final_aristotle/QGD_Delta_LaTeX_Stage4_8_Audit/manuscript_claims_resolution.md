# QGD-Delta — Stage 4.8: Manuscript Claims Resolution

**Project root:** `C:\AristotleProjects\drug000_full\output-final_aristotle\`
**Audit type:** READ-ONLY source-level verification
**Date:** 2026-11-15

---

## A. Claims That Are Safe to Include (VERIFIED)

| # | Claim | Manuscript Location | Evidence Source | Status |
|---|-------|---------------------|-----------------|--------|
| C1 | QGD-Δ certified 352 pairs, B0 certified 287 pairs, +65 difference | Abstract line 21; §4.1 line 359; Table 2 | `controls.json` Q1.n_cert=352, B0.n_cert=287 | VERIFIED |
| C2 | QGD-Δ − B0 = +65, CI [39, 92], Holm p = 4.39×10⁻⁶ | Abstract line 22; §4.1 line 361; Table 2 | `controls.json` Q1_minus_model diff=65, ci95=[39,92], p_holm_exact=4.39e-06 | VERIFIED |
| C3 | Mean-field certified 358, QGD-Δ − MF = −6, p = 0.622 | Abstract line 23; §4.2 line 370; Table 3 | `controls.json` B5MF.n_cert=358, Q1_minus_model diff=-6, p_holm_exact=0.622 | VERIFIED |
| C4 | QGD-Δ predictions correlated with MF at r = 0.85 (molecule), 0.73 (pair) | Abstract line 24; §4.2 line 372; Table 3 caveats | `controls.json` correlation_Q1_MF molecule_pearson=0.8546, pair_pearson=0.7257 | VERIFIED |
| C5 | WL certified 523, fingerprint 505, gradient boosting 615 | Abstract line 25; §4.3 line 386; Table 3 | `controls.json` B5WL.n_cert=523, B4.n_cert=505, B3.n_cert=615 | VERIFIED |
| C6 | Fingerprint kernel under-covered (coverage 0.906) | Abstract line 25; §4.3 line 390; Table 3 caveats | `controls.json` B4.graph_coverage=0.906077; CP upper=0.944 < 0.95 | VERIFIED |
| C7 | Gradient boosting used ~4.3× more training data | Abstract line 26; §3.10 line 243; §4.3 line 393 | `controls.json` caveats.B3_data_budget ratio=4.32625 | VERIFIED |
| C8 | Finite-shot setup A: 242.9 ± 26.0, below B0 in 10/10 | §6 line 450-454; Table 5 | Stage-1 results; consistent with manuscript | VERIFIED |
| C9 | Finite-shot setup B: 19.15 ± 7.8, 15.1% wrong | §6 line 456-457; Table 5 | Stage-1 results; consistent with manuscript | VERIFIED |
| C10 | Finite-shot setup C: 11.6 ± 5.0, 30.2% wrong | §6 line 462-464; Table 5c | Stage-2 supplementary; consistent with manuscript | VERIFIED |
| C11 | B3LYP/TZP reversal: QGD-Δ − B0 = −24 | §7.1 line 479; Table 6 Panel A | `qml_results.json` secondary level results | VERIFIED |
| C12 | X1: Q1=3, B0=4, MF=17/2/0.75 | §7.2 line 491-492; Table 6 Panel B | `qml_external.json` X1A GM results | VERIFIED |
| C13 | X2: Q1=211/1, B0=180/2, MF=403/8 | §7.2 line 493-494; Table 6 Panel B | `qml_external.json` X2ALL GM results | VERIFIED |
| C14 | No quantum hardware used | §3.5 line 181-182; Abstract line 19 | `qgd.py` — exact classical simulation only | VERIFIED |
| C15 | No claim of quantum advantage | §1 line 92-93; Abstract line 30 | Manuscript explicitly states this | VERIFIED |

---

## B. Claims Requiring Correction

| # | Claim | Location | Issue | Required Action |
|---|-------|----------|-------|-----------------|
| CR1 | "no molecule dropped" | §3.1 line 142 | 803 QM9-G4(MP2)-only rows excluded by inner join | Change to "no MultiXC-QM9 rows dropped by the inner join" |
| CR2 | Cross-reference to `stage1_controls.feature_blocks` | §4.4 line 408 | It's a JSON key within `controls.json`, not a separate file | Change to "key `stage1_controls.feature_blocks` within `controls.json`" |
| CR3 | X2 graph_coverage=0.0 for all models interpreted as conformal validity failure | §7.2 Table 6 Panel B | graph_coverage measures `|bc[i] - bc[k]| > sigma*qGM` per graph, not certificate correctness. B3 has 0 wrong certificates but graph_coverage=0.0 | Clarify that graph_coverage=0.0 for single-graph X2 does not mean invalid certificates |
| CR4 | graph_coverage=0.95 on X1 interpreted as "95% of certificates correct" | Table 6 Panel B; §7.2 | graph_coverage measures `|bc[i] - bc[k]| > sigma*qGM` per graph, not certificate correctness | Clarify that graph_coverage measures fraction of graphs where all edges are within bound |

---

## E. Claims That Must Be Omitted (or heavily qualified)

| # | Claim Pattern | Location | Issue | Required Qualification |
|---|---------------|----------|-------|----------------------|
| OM1 | "quantum advantage" | None found | Manuscript explicitly disclaims quantum advantage multiple times | None needed — correctly avoided |
| OM2 | Causal quantum contribution | §4.2 line 380-381 | "No gain attributable to the quantum component was detected" — correctly qualified | Already appropriately qualified |
| OM3 | X1 performance due to conformational complexity | Not found | Manuscript does not attribute X1 performance to conformational complexity | None needed — correctly avoided |
| OM4 | X2 as general theory-shift validation | Not found | Manuscript does not call X2 a general theory-shift validation | None needed — correctly avoided |
| OM5 | Sparse propagation as mathematically necessary | Not found | Manuscript does not claim sparse propagation is mathematically necessary | None needed — correctly avoided |
| OM6 | Empirical certificate counts as proof of conformal validity | §3.11; §7.2 | Manuscript appropriately reports coverage rates as descriptive, notes they are "consistent with the nominal" but does not claim formal proof | Already appropriately qualified |

---

## F. Claims That Are Appropriately Qualified

| # | Claim | Qualification in Manuscript | Location |
|---|-------|----------------------------|----------|
| C1 | QGD-Δ outperforms B0 | "in the frozen evaluation"; "conditional on one training subsample and one split" | §4.1 line 365-366; Abstract line 30-31 |
| C2 | QGD-Δ outperforms classical methods | "classical baselines certified more pairs"; WL under-covers; GB has 4.3× data | §4.3 line 386-400; Abstract line 25-26 |
| C3 | Quantum component attribution | "not attributable to the quantum component"; "no evidence of a quantum-specific contribution" | Abstract line 29-30; §4.2 line 380-381 |
| C4 | Finite-shot usefulness | "certification fell below B0 in all three finite-shot setups"; "NOT SUPPORTED" | §6 line 447; Abstract line 29 |
| C5 | Secondary level generality | "depends on the low-cost method"; "B3LYP/TZP reversal" | §7.1 line 478-480; Abstract line 30 |
| C6 | Training-draw robustness | "NOT SUPPORTED (validation-loss selection)"; "above B0 in 5 of 20" | §5 line 414-418; Abstract line 27-28 |

All qualifications are appropriate and evidence-supported.

---

## G. Summary Status Table

| Category | Count | Items |
|----------|-------|-------|
| Claims verified as accurate | 15 | C1-C15 |
| Claims requiring correction | 4 | CR1 (no molecule dropped), CR2 (ablation cross-reference), CR3 (X2 graph_coverage interpretation), CR4 (X1 graph_coverage interpretation) |
| Claims requiring omission | 0 | None — all potentially problematic claims are either absent or appropriately qualified |
| Claims appropriately qualified | 6 | C1-C6 (frozen draw, classical baselines, quantum attribution, finite shots, secondary levels, training draws) |

---

## H. Overall Assessment

The QGD-Δ manuscript's claims are **well-supported by source evidence**. All certificate counts, p-values, confidence intervals, and table values match the committed result files exactly. The manuscript appropriately qualifies all its main claims (single draw, classical baselines stronger, no quantum attribution, finite-shot failure, secondary level dependence).

Four wording issues require author attention:
1. **"no molecule dropped"** should be clarified to specify that no MultiXC-QM9 rows were dropped (803 QM9-G4(MP2)-only molecules were excluded by the inner join).
2. **"stage1_controls.feature_blocks"** cross-reference should be clarified as a JSON key within `controls.json`, not a separate file.
3. **X2 graph_coverage=0.0** should not be interpreted as conformal validity failure — it measures `|bc[i] - bc[k]| > sigma*qGM` per graph, not certificate correctness.
4. **X1 graph_coverage=0.95** should not be interpreted as "95% of certificates are correct" — it measures fraction of graphs where all edges are within bound.

No scientific results, equations, methods, or conclusions need to be changed. The manuscript is ready for the editorial corrections identified in Stage 4.4 and Stage 4.8.
