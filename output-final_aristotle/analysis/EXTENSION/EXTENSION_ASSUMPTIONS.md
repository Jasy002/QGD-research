# EXTENSION_ASSUMPTIONS

## 1. Inherited (frozen) assumptions — unchanged

* **F1** Formula graphs are exchangeable between calibration (QM9 CAL) and deployment.
* **F2** Frozen graph-construction rule (nearest-Tanimoto partner per anchor, ≤ 10 anchors, same formula).
* **F3** Edge selection uses no deployment reference values (asserted by leakage checks).
* **F4** Correctness is defined relative to G4(MP2) (X1, X3, QM9) or W1-F12 (X2).
* **F5** The σ̂ model and the bond correction are fitted on TRAIN only.
* **F6** For the net-utility statement: the QM9 calibration reference data count as free (sunk).

## 2. Assumptions of each extension component

| component | assumption(s) | verifiable from data? | holds here? |
|---|---|---|---|
| B_w | covariate shift (same score law given graph covariates); likelihood ratio estimated accurately; **support overlap** | overlap: partly (classifier separability) | **no** for X1A/X3A (accuracy 1.000); yes for QM9T |
| B_tv | `TV(P, Q) ≤ ρ = 0.025` | no | unknown; the X3 misses suggest the shift is larger or of another type |
| LP bound (T1b) | coupling with `P(|R^Q − R^P| > ε) ≤ ρ` | no (needs labelled Q data) | unknown |
| C_comp / C_size | graphs i.i.d. (or exchangeable within group); groups pre-specified; `n_g ≥ 19` | group sizes: yes | CH class: `n_g = 8` → `+∞`; size bands 33 / 38 / 72 ✓; deployment sizes > 9 have no group |
| D_ref | `≥ 16` exchangeable (model, reference, target) calibration units at `α_ρ` ≥ 1/16; composite level `α_m + α_ρ` | yes | **no** (15 pairs from one formula) |
| D_emp | none (uncalibrated) | — | not a guarantee |
| E_flag / E_sigma | as C (edge groups inside graphs), each at `α/2`, union bound | yes | valid; no benefit |
| E_support | none beyond F1 inside the supported region | yes | valid; vacuous externally |
| F_bf | weights fixed before data | yes | yes (equal weights ⇒ BF) |
| F_adapt | — | — | **invalid** (T5b) |
| G | intersection of certificates: valid if any one component is valid | — | not retained |

## 3. Assumptions required by the one surviving variant (C_size)

1. Formula graphs are i.i.d. from the QM9-like population. It suffices that they are exchangeable within each
   heavy-atom band {≤7, 8, 9}.
2. The bands are pre-specified (they are, `config/ext_config.json`).
3. F2–F5.
4. Deployment graphs outside the bands receive no certificate. This is by construction, not an assumption.

Under 1–3: for every band `b`,
`P(all edges of a new band-b graph are covered | b) ≥ 1 − α`. This is the frozen
`DRQR.S1.graph_max_simultaneous_coverage` applied within the band. The marginal guarantee follows by
`DRQR.Ext.mondrian_marginal`.

## 4. Assumptions that are explicitly NOT made

* No exchangeability between QM9 and X1/X2/X3 is assumed for any extension claim.
* No independence between model and reference errors.
* No bounded density ratio for the large-molecule sets.
* No estimate of the shift magnitude.
