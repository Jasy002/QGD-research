# FINAL_CHEMICAL_ROBUSTNESS — difficult-chemistry stratification and failure clusters

Sources: FINAL_TABLES §F4 (strata), §F5 (per formula), §F6 (failure records); `results/final_failures.csv`,
`results/final_x3_edges.csv`, `data/x3_molecules.csv`. Strata are the structure-only definitions of
FINAL_PROTOCOL §7. An edge is in a stratum if either molecule is. **All strata have power ≤ 0.21, so every
statement here is descriptive.**

## 1. Strata (X3-A, GM vs BF)
| stratum | graphs | edges | GM graphs covered | GM edge cov. | GM cert / wrong | BF graphs covered | median / max s (kcal/mol) |
|---|---|---|---|---|---|---|---|
| strained (non-planar PAF) | 8 | 32 | 8 | 1.000 | 3 / 0 | 8 | 1.52 / 11.11 |
| polycyclic | 16 | 72 | 14 | 0.958 | 11 / 0 | 13 | 1.13 / 12.01 |
| unusual π (non-benzenoid all-sp2 ring) | 8 | 26 | 6 | 0.885 | 10 / 0 | 5 | 1.65 / 12.01 |
| conjugated | 16 | 72 | 14 | 0.958 | 11 / 0 | 13 | 1.13 / 12.01 |
| hydrocarbon (PAH) | 7 | 36 | 6 | 0.944 | 5 / 0 | 5 | 1.06 / 10.17 |
| aromatic | 16 | 72 | 14 | 0.958 | 11 / 0 | 13 | 1.13 / 12.01 |
| perfluorinated (PAF) | 9 | 36 | 8 | 0.972 | 6 / 0 | 8 | 1.36 / 12.01 |
| no unusual π | 13 | 46 | 13 | 1.000 | 1 / 0 | 13 | 1.03 / 7.37 |

* The polycyclic, conjugated and aromatic strata are the whole set. They cannot be separated from the aggregate
  because every X3 molecule is a PAH or PAF.
* All GM coverage failures occur in the **unusual-π** stratum. Without unusual-π molecules, edge coverage is
  1.000 (13 graphs).
* Strained (non-planar) PAFs show no coverage failure in 8 graphs.
* There are no 3- or 4-membered rings in X3. Small-ring strain is **not tested** here; it was the S2 X2
  failure class.

## 2. Failure cluster (the only one): high-energy non-benzenoid C22 isomers
| edge | formula | structure of the high-energy partner | G4(MP2) gap δ (kcal/mol) | δ̂ (GFN2-xTB, corrected) | s = \|δ̂ − δ\| | d_GM | bound failed | wrong order from approximate energy | certified? correct? |
|---|---|---|---|---|---|---|---|---|---|
| X3-H-C22X12_5 – _1 | C22H12 | one five-membered ring carrying a non-aromatic C=C (cyclopenta-fused); ΔE_iso 30.3 kcal/mol | −30.26 | −20.50 | 9.75 | 5.09 | yes | no | yes, correct order |
| X3-H-C22X12_6 – _2 | C22H12 | five-membered ring with an exocyclic/quinoidal C=C; ΔE_iso 48.8 | −42.38 | −32.20 | 10.17 | 3.70 | yes | no | yes, correct order |
| X3-F-C22X12_6 – _2 | C22F12 | perfluoro analogue of the previous one; ΔE_iso 40.3 | −37.98 | −25.97 | 12.01 | 4.01 | yes | no | yes, correct order |

For each item required by the brief:
1. **Molecules:** as listed. The partners (C22X12_1, C22X12_2) are fully benzenoid, six hexagons.
2. **Formulas:** C22H12 and C22F12.
3. **Structural characteristics:**
   * planar (deviation < 0.5 Å), so not strained;
   * one non-benzenoid five-membered ring with a formally non-aromatic C=C (RDKit perceives 5 aromatic rings
     of 6);
   * a high relative energy (30–49 kcal/mol above the most stable isomer).
4. **Approximate-method error:** GFN2-xTB under-estimates the destabilization of these isomers by 9.8–12.0
   kcal/mol after the frozen bond correction. That is the upper tail of the QM9 CAL distribution (QM9 CAL s: q95
   10.19; FINAL_TABLES §F12).
5. **Did the certification bound fail?** Yes (s > d_GM on 3 edges; 2 of 16 graphs uncovered). σ̂ was small for
   these pairs (d = 3.7–5.1 against a median d of 11.3). The frozen scale model treated them as similar pairs,
   and the error was not anticipated.
6. **Did the approximate energy cause a wrong ordering?** No. In all three edges the sign of δ̂ equals the sign
   of δ, because the true gap is far larger than the error. The certificates issued on these edges are correct.
   The failure is a **coverage failure without a decision failure**.
7. **Is the reference responsible?** **NOT ASSESSABLE**: X3 has no higher-level reference. Non-benzenoid,
   possibly multi-reference isomers are a class where G4(MP2) itself may be less reliable. This is not tested
   here.
8. **Reported without modifying the method:** no threshold, scale model or graph rule was changed.

## 3. Wrong orders by the approximate method (not certified)
* 8 of 72 X3-A edges have sign(δ̂) ≠ sign(δ) (FINAL_TABLES §F6).
* All have |δ̂| ≤ 1.24 kcal/mol and |δ| ≤ 1.89 kcal/mol, so none was certified by any method.
* This matches the design intent: near-degenerate pairs stay UNRESOLVED.

## 4. Comparison with earlier known failure families
| family | earlier evidence | final X3 evidence |
|---|---|---|
| strained cages, benzocyclopropenes (small rings) | S2 X2: 2 wrong certificates vs W1-F12 | not represented in X3 (no 3/4-rings) |
| non-planar (sterically strained) PAFs | – | 8 graphs, all covered, 0 wrong |
| unusual π / non-benzenoid | S1 aromatic holdout 0.667 at PBE/SZ | 3 uncovered edges (2 graphs), 0 wrong certificates |
| hydrocarbons | S1: 0.71–0.86 graph coverage | PAH: 6/7 graphs covered, 0 wrong |
| conjugated triple-bond chains | S1 adversarial class | not represented in X3 |

**Conclusion (descriptive):** on 16 polycyclic aromatic isomer graphs, the frozen method made no false certificate.
Its coverage failures cluster in high-energy non-benzenoid isomers, where the GFN2-xTB error exceeds the
structure-based bound. Chemical robustness beyond PAH/PAF isomers is not established. Small-ring strain and
triple-bond chains were not tested in this stage.
