# FINAL_DISTRIBUTION_SHIFT — QM9 calibration population vs final external test X3

Source: `results/final.json` → `shift`; FINAL_TABLES §F12.

| dimension | QM9 CAL (calibration) | X3 (PAF64, test) | direction |
|---|---|---|---|
| molecular size (heavy atoms) | mean 8.81, all QM9 in 1–9 | mean 25.1, range 16–35 | **disjoint ranges** |
| formula composition (element fractions C/H/N/O/F) | 0.349 / 0.523 / 0.052 / 0.075 / 0.001 | 0.614 / 0.188 / 0 / 0 / 0.198 | no N/O; F grows 150× |
| rings / aromatic rings per molecule | 1.77 / 0.13 | 4.74 / 3.90 | far more polycyclic aromatic |
| chemical families | 15 element×ring families, mostly CHNO/CHO rings | CH-aromatic 0.484, F-aromatic 0.516 | family TV distance **0.990** |
| structural fingerprints: nearest-neighbour Morgan Tanimoto to QM9 CAL | – | median **0.211**, q95 0.384 | essentially no close analogue |
| graph properties: edges per graph | 8.37 | 4.50 | smaller graphs (S2 X1-A rule) |
| edge-feature SMD vs CAL | – | mean heavy atoms +3.76, Tanimoto +1.93, same scaffold −2.05 (others within ±0.71; full list in F12) | extrapolation of σ̂ model |
| σ̂ (median) | 1.362 | 1.471 | similar |
| \|δ̂\| (median) | 4.48 | 3.37 | similar |
| approximate-energy error s (median; q95; mean) | 1.83; 10.19; 3.15 | 1.13; 9.94; 2.27 | similar scale, heavy tail present |

**Pre-registered classification (FINAL_PROTOCOL §8): C — STRONG DISTRIBUTION SHIFT.** The heavy-atom ranges are
disjoint, the median nearest-neighbour Tanimoto is 0.211 < 0.5, and the family TV is 0.990 > 0.5.

## Interpretation limits
* The exchangeability assumption of the Lean theorems (`graph_max_simultaneous_coverage`, `pipeline_correct_prob`)
  does **not** hold between QM9 calibration graphs and X3 graphs. The guarantee is therefore not a theorem for
  X3.
  * `S2Theory.coverage_transfer` gives coverage ≥ k/N − δ only for a total-variation shift bound δ, and δ is
    unknown here. The family TV of 0.99 suggests the bound is vacuous.
* The observed X3 coverage (0.875, CP [0.617, 0.984]) is **empirical transfer evidence** on one strongly shifted
  population. It is not a validation of the conformal guarantee.
* The approximate-error scale s on X3 happens to be comparable to QM9 CAL (median 1.13 vs 1.83). That similarity
  is the likely reason the bound transferred. It cannot be assumed for other chemistries.
* No generalization beyond "PAH/PAF isomers with 16–35 heavy atoms, B3LYP/6-31G(2df,p) geometries, GFN2-xTB
  approximate level, G4(MP2) reference" is claimed.
