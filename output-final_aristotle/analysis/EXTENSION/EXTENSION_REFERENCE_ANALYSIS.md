# EXTENSION_REFERENCE_ANALYSIS (gap G3)

## 1. Three targets, never conflated

| target | definition | what the frozen method guarantees | what this extension adds |
|---|---|---|---|
| **A. G4(MP2)** | order of the G4(MP2) reference energies | graph-level coverage ≥ 1 − α under formula-graph exchangeability (frozen S1/S2 theorems) | nothing new; unchanged |
| **B. W1-F12** (or another higher-level reference) | order of the higher-level energies | nothing | a valid *form* of guarantee (T3a/T3c) that is **not attainable** with the available data (T3d); descriptive checks only |
| **C. exact / physical** | order of the exact (unknown) energies | nothing | nothing; no data exist. Only the deterministic margin statement (frozen `certify_sound_with_reference_margin`, `certified_sign_vs_target`) with an **assumed** reference error bound |

## 2. Error decomposition

Model error `m = δ̂ − δ_G4`, reference error `ρ = δ_G4 − δ*`, total `t = δ̂ − δ* = m + ρ`. The **identity** holds for
the signed errors. For bounds only the **inequality** `|t| ≤ |m| + |ρ|` holds.

| dependence regime | valid composite bound | proof |
|---|---|---|
| arbitrary / worst case | `P(|t| > a + b) ≤ P(|m| > a) + P(|ρ| > b)`; calibrate `a` at `α_m`, `b` at `α_ρ`, `α_m + α_ρ = α` | `reference_composition` (Lean) |
| calibrating both parts at `α` | **invalid**: failure can be `2α` | `composition_tight` (Lean) |
| independence | the union bound remains valid. A smaller joint quantile (for example of `|m| + |ρ|` by convolution) needs the two marginal laws **and** the independence assumption; neither is identifiable here | not pursued |
| joint calibration | calibrate the total score `|δ̂ − δ*|/σ̂` directly on graphs with target-level references (then target B *is* the reference) | requires ≥ 19 target-level graphs; none exist |

## 3. The data

* Higher-level (W1-F12) and G4(MP2) values are both available for **15 pairs**, formed from 6 C8H8 molecules that
  are also in QM9 (`../S2/results/s2_x2_reference_pairs.csv`).
* `|δ_G4 − δ_W1|`: 95th percentile 1.686 kcal/mol (descriptive).
* A calibrated bound `u` at `α_ρ` needs rank `⌈16(1 − α_ρ)⌉ ≤ 15`, i.e. `α_ρ ≥ 1/16`. At the pre-registered
  `α_ρ = 0.025`, `u = +∞` (`fifteen_pairs_insufficient`). The pairs share molecules and all come from one formula,
  so they are not even exchangeable with deployment graphs.
* Calibration cost of the reference component: 6 molecules at W1-F12 level on top of G4(MP2)
  (`extra_calibration_reference = 6`).

## 4. Results

| component | target | X2G certs / wrong | X2ALL (post hoc) certs / wrong | QM9T certs | status |
|---|---|---|---|---|---|
| A (frozen) | G4(MP2)-calibrated, judged vs W1-F12 on X2 | 1 / 0 | 180 / 2 | 287 | frozen |
| D_ref (calibrated, `α_m = α_ρ = 0.025`) | W1-F12 | 0 / 0 | 0 / 0 | 0 | vacuous, as predicted analytically (T3d) |
| D_emp (`u = 1.686`, **uncalibrated**) | W1-F12 (sensitivity) | 1 / 0 | 167 / 2 | 234 | **not a guarantee** |

The two X2ALL wrong certificates, X2-17/X2-18 and X2-39/X2-41, both involve molecules with 3- or 4-membered rings.
There the GFN2-xTB differential error is 24.8 and 35.3 kcal/mol, while the frozen bound is 16.4 and 12.7 kcal/mol.
They are **model-error failures**: widening by any plausible reference margin (1.7 kcal/mol) does not remove them.
This confirms the S2 conclusion.

## 5. Verdict on G3

* The composition theorem is valid and tight, but it is elementary (the triangle inequality plus a union bound). It
  is not new.
* A calibrated reference-aware certificate is **not attainable** on the project's data. D_ref fails the
  pre-registered rule (no finite bound). D_emp is excluded by construction.
* **Gap G3 remains open.** Certification is relative to G4(MP2) (target A) only. Closing G3 needs ≥ 19
  higher-level-reference formula graphs exchangeable with deployment (≥ 39 if `α` is split in two).
