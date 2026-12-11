# FINAL_REFERENCE_AUDIT — what the certificates are relative to

Source: `results/final.json` → `reference`; FINAL_TABLES §F13. The S2 values are quoted from the frozen
`analysis/S2/results/s2_final.json`, which was reproduced byte for byte (FINAL_PROTOCOL §0.1).

## 1. Three error sources, kept separate
| # | error | what bounds it | status |
|---|---|---|---|
| 1 | approximate-method error: GFN2-xTB after the frozen correction vs G4(MP2), \|δ̂ − δ\| | calibrated bound d = σ̂·q_GM | calibrated on QM9 (exchangeability); empirically transferred to X3 (§F2) |
| 2 | G4(MP2) reference uncertainty (G4(MP2) differences vs exact) | **nothing calibrated** | unknown for X3 |
| 3 | higher-level-reference disagreement (G4(MP2) vs W1-F12 differences) | empirical, 15 C8H8 pairs (S2) | quoted below |

## 2. Higher-level comparison
* **X3:** **NOT EXECUTED.** PAF64 gives only G4(MP2) values, and no higher-level (W1-F12/CCSD(T)/CBS) isomer
  energies were found for these molecules. No new G4(MP2)-vs-higher-level disagreement can be measured on the
  final benchmark.
* **Frozen S2** (C8H8, 15 pairs of the 6 QM9-matched isomers; different geometries), |ΔE_G4(MP2) − ΔE_W1-F12|:
  * median 0.753 kcal/mol;
  * 95th percentile 1.686;
  * maximum 1.826;
  * 0 order flips.
  * A confidence interval for q95 from 15 dependent pairs is not meaningful, so none is reported.
* **Published** (Karton & Martin 2012, 45 C8H8 isomers): RMSD 0.83, MAD 0.67, largest deviation −2.19 kcal/mol.

## 3. Relevance for the X3 certificates (descriptive)
* All 11 GM certificates on X3-A also satisfy |δ̂| > d + u*, with u* = 1.686 kcal/mol, the frozen S2 margin.
  10 of them are new relative to 2B.
* No GM certificate on X3-A has a G4(MP2) gap |δ| below u*. The certified gaps are large compared with the
  known G4(MP2)-vs-W1-F12 disagreement on C8H8.
* This does **not** make them exact-energy certificates. `S1Theory.certify_sound_with_reference_margin` needs
  |e_i − e_k| ≤ u for the true reference error. u* was estimated on a different, small population (15 C8H8
  pairs) and is not calibrated for PAH/PAF. For large non-benzenoid PAH isomers, the G4(MP2) error is untested.
* Reference uncertainty was **not** added to d. Adding an uncalibrated margin would not create a statistical
  guarantee, and it would be a post-hoc method change.

## 4. Frozen interpretation
**Certification is relative to G4(MP2).**
* Every X3 statement means "the certified order agrees with G4(MP2)".
* Exact-energy certification, reference-independent certification and higher-level-reference validity are
  **not established**.
* The S2 criterion X-H (2 of 184 certificates reversed by a higher reference, both on strained C8H8 cages) remains
  failed and is inherited into the final decision.
