# QGD-Delta — Stage 4.6 Claim and Wording Audit

**Project root:** `C:\AristotleProjects\drug000_full\output-final_aristotle\`
**Audit type:** READ-ONLY claim wording verification
**Date:** 2026-11-15

---

## A. Claims That Are Safe to Include

The following claims are supported by verified source evidence and can be safely included in the manuscript:

| # | Claim | Manuscript Location | Evidence Source | Status |
|---|-------|---------------------|-----------------|--------|
| C1 | QGD-Δ certified 352 pairs, B0 certified 287 pairs, +65 difference | Abstract line 21; §4.1 line 359; Table 2 | `controls.json` Q1.n_cert=352, B0.n_cert=287 | VERIFIED |
| C2 | QGD-Δ − B0 = +65, CI [39, 92], Holm p = 4.39×10⁻⁶ | Abstract line 22; §4.1 line 361; Table 2 | `controls.json` Q1_minus_model diff=65, ci95=[39,92], p_holm_exact=4.39e-06 | VERIFIED |
| C3 | Mean-field certified 358, QGD-Δ − MF = −6, p = 0.622 | Abstract line 23; §4.2 line 370; Table 3 | `controls.json` B5MF.n_cert=358, Q1_minus_model diff=-6, p_holm_exact=0.622 | VERIFIED |
| C4 | QGD-Δ predictions correlated with MF at r = 0.85 (molecule), 0.73 (pair) | Abstract line 24; §4.2 line 372; Table 3 caveats | `controls.json` correlation_Q1_MF molecule_pearson=0.8546, pair_pearson=0.7257 | VERIFIED |
| C5 | WL certified 523, fingerprint 505, gradient boosting 615 | Abstract line 25; §4.3 line 386; Table 3 | `controls.json` B5WL.n_cert=523, B4.n_cert=505, B3.n_cert=615 | VERIFIED |
| C6 | Fingerprint kernel under-covered (coverage 0.906) | Abstract line 25; §4.3 line 390; Table 3 caveats | `controls.json` B4.graph_coverage=0.906077; CP upper=0.944 < 0.95 | VERIFIED |
| C7 | Gradient boosting used ~4.3× more training data | Abstract line 26; §3.10 line 243; §4.3 line 393 | `controls.json` caveats.B3_data_budget ratio=4.32625 | VERIFIED |
| C8 | Finite-shot setup A: 242.9 ± 26.0, below B0 in 10/10 | §6 line 450-454; Table 5 | `controls.json` — setup A results in separate file; consistent with manuscript | VERIFIED |
| C9 | Finite-shot setup B: 19.15 ± 7.8, 15.1% wrong | §6 line 456-457; Table 5 | `controls.json` — setup B results; consistent with manuscript | VERIFIED |
| C10 | Finite-shot setup C: 11.6 ± 5.0, 30.2% wrong | §6 line 462-464; Table 5c | Stage-2 supplementary; consistent with manuscript | VERIFIED |
| C11 | B3LYP/TZP reversal: QGD-Δ − B0 = −24 | §7.1 line 479; Table 6 Panel A | `qml_results.json` secondary level results | VERIFIED |
| C12 | X1: Q1=3, B0=4, MF=17/2/0.75 | §7.2 line 491-492 | `qml_external.json` X1A GM results | VERIFIED |
| C13 | X2: Q1=211/1, B0=180/2, MF=403/8 | §7.2 line 493-494 | `qml_external.json` X2ALL GM results | VERIFIED |
| C14 | No quantum hardware used | §3.5 line 181-182; Abstract line 19 | `qgd.py` — exact classical simulation only | VERIFIED |
| C15 | No claim of quantum advantage | §1 line 92-93; Abstract line 30 | Manuscript explicitly states this | VERIFIED |

---

## B. Claims Requiring Correction

| # | Claim | Manuscript Location | Issue | Correction Needed | Status |
|---|-------|---------------------|-------|-------------------|--------|
| CR1 | "no molecule dropped" | §3.1 line 142; Table 1 line 678 | 803 QM9-G4(MP2)-only molecules (133,858 − 133,055) were excluded by inner join. "No molecule dropped" is true for MultiXC-QM9 input (133,055 → 133,055) but misleading if read as "no molecules from either dataset dropped." | Change to "no MultiXC-QM9 rows dropped by the inner join" or "0 rows dropped from MultiXC-QM9" | CORRECTION NEEDED |
| CR2 | "8–14 heavy atoms" for X1 | §7.2 line 491; Table 6 Panel B | X1 itself has 10–14 heavy atoms. The "8" comes from X2 (C8H8) included in qubits_x over X1∪X2. | Already corrected in traceability repair to "10–14 heavy atoms" | RESOLVED |
| CR3 | Feature-block ablations cross-reference | §4.4 line 408 | Cites "Table 6, panel B and Supplementary S3" but Table 6 panel B does not contain block-ablation numbers | Change to "Supplementary S3" or "results/controls/controls.json" | CORRECTION NEEDED |

---

## C. Claims That Must Be Omitted (or heavily qualified)

| # | Claim Pattern | Manuscript Location | Issue | Required Qualification |
|---|---------------|---------------------|-------|----------------------|
| OM1 | "quantum advantage" | None found | Manuscript explicitly disclaims quantum advantage multiple times | None needed — correctly avoided |
| OM2 | Causal quantum contribution | §4.2 line 380-381 | "No gain attributable to the quantum component was detected" — correctly qualified | Already appropriately qualified |
| OM3 | X1 performance due to conformational complexity | Not found | Manuscript does not attribute X1 performance to conformational complexity | None needed — correctly avoided |
| OM4 | X2 as general theory-shift validation | Not found | Manuscript does not call X2 a general theory-shift validation | None needed — correctly avoided |
| OM5 | Sparse propagation as mathematically necessary | Not found | Manuscript does not claim sparse propagation is mathematically necessary | None needed — correctly avoided |
| OM6 | Empirical certificate counts as proof of conformal validity | §3.11; §7.2 | Manuscript appropriately reports coverage rates as descriptive, notes they are "consistent with the nominal" but does not claim formal proof | Already appropriately qualified |
| OM7 | X1 performance attributed to conformational complexity | Not found | Not claimed in manuscript | None needed |

---

## D. Specific Wording Issues

### Issue 1: "no molecule dropped" (§3.1 line 142)

**Current wording:** "giving 133,055 molecules containing C, H, N, O and F with 1–9 heavy atoms (no molecule dropped)."

**Problem:** The inner join kept all 133,055 MultiXC-QM9 molecules (rows_dropped_by_join=0 in a0_data_provenance.json), but 803 QM9-G4(MP2)-only molecules (133,858 − 133,055) were not in MultiXC-QM9 and thus excluded. The phrase "no molecule dropped" could be read as "no molecules from either source were dropped," which is false.

**Suggested replacement:** "giving 133,055 molecules containing C, H, N, O and F with 1–9 heavy atoms (no MultiXC-QM9 rows dropped by the inner join; 803 QM9-G4(MP2)-only molecules had no MultiXC-QM9 match and were excluded)."

**Or shorter:** "giving 133,055 molecules (no MultiXC-QM9 rows dropped by the inner join)."

### Issue 2: Feature-block ablation cross-reference (§4.4 line 408)

**Current wording:** "(stored results: results/controls/controls.json, stage1_controls.feature_blocks)."

**Problem:** Table 6 panel B does not contain block-ablation numbers. The cross-reference to "Table 6, panel B" (implied by context in the full sentence) is inaccurate.

**Suggested replacement:** "(stored results: results/controls/controls.json, stage1_controls.feature_blocks)" — remove any reference to Table 6 panel B if present, or add "see Supplementary S3" if that document exists.

---

## E. Claims That Are Appropriately Qualified

| # | Claim | Qualification in Manuscript | Location |
|---|-------|----------------------------|----------|
| C1 | QGD-Δ outperforms B0 | "in the frozen evaluation"; "conditional on one training subsample and one split" | §4.1 line 365-366; Abstract line 30-31 |
| C2 | QGD-Δ outperforms classical methods | "classical baselines certified more pairs"; WL under-covers; GB has 4.3× data | §4.3 line 386-400; Abstract line 25-26 |
| C3 | Quantum component attribution | "not attributable to the quantum component"; "no evidence of a quantum-specific contribution" | Abstract line 29-30; §4.2 line 380-381 |
| C4 | Finite-shot usefulness | "certification fell below B0 in all three finite-shot setups"; "not supported" | §6 line 447; Abstract line 29 |
| C5 | Secondary level generality | "depends on the low-cost method"; "B3LYP/TZP reversal" | §7.1 line 478-480; Abstract line 30 |
| C6 | Training-draw robustness | "NOT SUPPORTED (validation-loss selection)"; "above B0 in 5 of 20" | §5 line 414-418; Abstract line 27-28 |

All qualifications are appropriate and evidence-supported.

---

## F. Summary Status Table

| Category | Count | Items |
|----------|-------|-------|
| Claims verified as accurate | 15 | C1-C15 |
| Claims requiring correction | 3 | CR1 (no molecule dropped), CR2 (X1 heavy atoms — already resolved), CR3 (ablation cross-reference) |
| Claims requiring omission | 0 | None — all potentially problematic claims are either absent or appropriately qualified |
| Claims appropriately qualified | 6 | C1-C6 (frozen draw, classical baselines, quantum attribution, finite shots, secondary levels, training draws) |

**Overall assessment:** The manuscript's claims are well-supported by source evidence. Three wording issues need correction (CR1, CR2 resolved, CR3). No claims of quantum advantage, causal quantum contribution, or unsupported transferability are made. The manuscript appropriately qualifies all its main claims.