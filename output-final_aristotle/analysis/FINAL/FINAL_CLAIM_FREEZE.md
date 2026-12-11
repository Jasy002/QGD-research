# FINAL_CLAIM_FREEZE — frozen manuscript claims

Status: **B — RESEARCH ESTABLISHED ONLY AS A NARROW CONDITIONAL METHOD** (pre-registered S2 rule applied to X3-A;
FINAL_TABLES §F15; Lean `DRQR.Final.final_status_observed`).

## 1. Frozen claims (the only ones permitted)
1. **Method.** A classical filter certifies the order of isomer energies relative to G4(MP2). It uses an
   approximate calculation (GFN2-xTB here; three DFT levels on QM9 only), a composition/bond correction, a
   structure-dependent scale, and one multiplier calibrated on the maximum normalized error of each formula graph.
   Uncertified pairs are sent to the reference calculation.
2. **Formal guarantee (Lean-checked, conditional).** If calibration and deployment formula graphs are
   exchangeable, then with probability ≥ k/N (≥ 0.95 at the chosen rank) every edge of a new graph is covered
   and every certificate agrees with the reference. This survives any edge selection that does not use test
   reference information.
3. **In-distribution evidence (QM9, C/H/N/O/F, ≤ 9 heavy atoms).**
   * Graph coverage was 0.923–0.967 over four approximate levels.
   * At most 2 of 181 test graphs contained a wrong certificate.
   * At GFN2-xTB, PBE/DZP and B3LYP/TZP, 14–23 % of pairs were newly certified relative to the independent
     bound; at PBE/SZ, 2.3 %.
4. **External evidence (underpowered).** On two independent isomer benchmarks outside the QM9 size range,
   GFN2-xTB level, G4(MP2) reference:
   * X1 (40 formula graphs): coverage 0.95;
   * X3 (16 formula graphs, polycyclic aromatic, strong distribution shift): coverage 0.875 (CP 0.617–0.984);
   * no certificate contradicted G4(MP2) (0/4 and 0/11);
   * power to distinguish 0.95 from 0.90 coverage: 0.37 and 0.21.
5. **Utility (conditional).** Assuming the public QM9 G4(MP2) calibration data are free, the filter needed 12.3 %
   (X3), 3.2 % (X1) and 16–31 % (QM9, three levels) fewer expensive evaluations than the independent bound.
6. **Failure classes.** Documented failure classes:
   * strained small-ring cages and benzocyclopropenes (2 wrong certificates vs W1-F12);
   * high-energy non-benzenoid PAH/PAF isomers (bound exceeded, no wrong certificate);
   * some hydrocarbon families (QM9).
7. **Reference relativity.** Certificates are relative to G4(MP2). The G4(MP2)–W1-F12 differential disagreement
   on 15 C8H8 pairs reached 1.83 kcal/mol (q95 1.69), and exact-order soundness would require a bound on it that
   is not established.

## 2. Killed claims (automatically removed; must not reappear, including as euphemisms)
| claim | reason |
|---|---|
| "universally valid" | exchangeability-conditional; strong-shift test underpowered |
| "exact molecular energy certification" | reference-relative only (FINAL_REFERENCE_AUDIT) |
| "quantum advantage" / "quantum-enhanced" | no quantum computation performed |
| "first" | novelty audit does not support it (class D) |
| "general chemical-space validity" / "broadly generalizable" | two small external sets, one approximate level; failure classes exist |
| "guaranteed computational savings" | net utility is positive only if calibration data are free |
| "superior to Bonferroni" | equal on X3, fewer certificates on X1 (FINAL_BASELINE_COMPARISON) |
| "new conformal prediction theorem" | theorems formalize standard arguments |
| "reference-independent certification" | reference-relative |
| "exactly correct molecular energies" | not a claim the method can make |
| "externally validated" / "robust external validation" (unqualified) | the 180-graph requirement failed (16 graphs) |
| "optimal", "best", "outperforms" | no winner declared |

Forbidden euphemisms include "near-universal", "chemically general", "essentially exact", "quantum-ready
advantage", "statistically superior", "robustly validated" and "validated across chemical space".

## 3. Items that remain open (not claims)
* A powered (≥ 180-graph) external validation. **NOT EXECUTED:** no accessible data set exists
  (FINAL_PROTOCOL §0.2).
* External validation at DFT levels. **NOT EXECUTED:** the ADF Slater-basis levels cannot be recomputed here.
* A higher-level reference for large PAH/PAF isomers. **NOT EXECUTED:** no data found.

## 4. Freeze statement
The manuscript claims are frozen at §1 with the kill list of §2. The evidence is sufficient to freeze these
**narrow, conditional** claims. It is not sufficient for any stronger claim.
