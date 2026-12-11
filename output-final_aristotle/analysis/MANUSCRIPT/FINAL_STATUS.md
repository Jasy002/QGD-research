# FINAL STATUS

## FINAL STATISTICAL VALIDITY STATEMENT

Under exchangeability of formula graphs (including their size distribution), with the composition correction and
scale model fitted on independent training formulas and the same graph-construction rule, the graph-max
threshold guarantees that all edges of a new formula graph are covered simultaneously with probability at least
k/(n+1) = 137/144 ≈ 0.951 (n = 143 calibration graphs, α = 0.05); consequently the probability of any wrong
certificate in the graph is at most 7/144 ≈ 0.049, for any data-dependent selection of edges within the graph.
This is the standard split-conformal argument applied to a graph-level maximum, machine-checked in Lean 4 at the
level of the abstract statement. The guarantee is marginal over calibration draws (calibration-conditional 5 %
quantile 0.919), not group-wise, and not valid under distribution shift. Inside QM9, where exchangeability holds by
design, graph coverage was 0.923–0.967 at four approximate levels (all CP intervals contain 0.95), which is a
consistency check rather than independent evidence. Comparisons across levels and methods are descriptive and not
adjusted for multiplicity.

## FINAL EXTERNAL-VALIDATION STATEMENT

External validation is **limited and underpowered**. On X1 (40 graphs, 10–14 heavy atoms) graph coverage was 0.95
with 4 certificates and none wrong, but the certification gain (3.8 %) was below the pre-registered 5 % threshold
and power was 0.371. On PAF64 (X3; 16 graphs, strong shift) graph coverage was 14/16 = 0.875 (CP 0.617–0.984),
11 certificates, none wrong; the pre-registered target of ≥ 180 external graphs was not met and power was 0.211, so
0.875 cannot be distinguished from 0.95 or 0.90. On the adversarial C8H8 set with W1-F12 reference (one all-pairs
graph outside the calibrated rule), 2 of 180 certificates were wrong and the independent 2B bound dominated. None of
the external populations is exchangeable with the calibration population, so no guarantee applies to them. The
external results do not constitute broad external validation.

## FINAL LIMITATIONS

1. Certificates are relative to G4(MP2), not exact energies (reference disagreement 1.686 kcal/mol at the 95th
   percentile from only 15 pairs; 1 kcal/mol margin lowers QM9 coverage to 0.851–0.939).
2. Guarantee requires formula-graph exchangeability; holds by design only for the random QM9 split.
3. Marginal, not group-wise or calibration-conditional; aromatic (0.667 at PBE/SZ) and hydrocarbon (0.714–0.857)
   subsets under-covered; polyynes form an adversarial class.
4. No guarantee under shift; all shift-aware extensions failed; size-band calibration only abstains.
5. External validation limited and underpowered (X1 power 0.371, X3 0.211; 180-graph target not met).
6. QM9 re-used after earlier exploratory stages; extension results exploratory.
7. Domain: small organic molecules (≤ 9 heavy atoms in calibration), single conformers, electronic energies.
8. Tightness only for similarity-selected pairs (all C8H8 pairs: median d/(2B) 1.534).
9. Savings (2–31 % vs 2B) exclude 36,801 calibration evaluations; wall-clock cost not measured.
10. No demonstrated advantage over Bonferroni; no comparison with learned UQ models.
11. Multiplicity unadjusted; levels share test graphs.
12. Lean verifies abstract statements, not the Python implementation; several formal negative results are small
    counterexamples.
13. Literature screening at title/abstract level only.
14. No quantum computation; quantum relevance untested.

## FINAL DECISION

**B = MINOR DOCUMENTATION OR PRESENTATION FIXES**

Justification:
* The frozen, narrow claim set (C1–C15) is internally consistent with the evidence, statistics, formal results and
  literature positioning; no fatal finding; **NO MAJOR EXPERIMENTAL BLOCKER REMAINS** for the narrow claim.
* The manuscript, tables, figures and supplementary plan are consistent with the ledger (automated number trace,
  overclaim scan and manual audit).
* Not A, because submission still requires: the abstract (to be generated from the user-provided format, by
  instruction), author/funding/competing-interest statements, journal-style reference formatting, and template
  conversion. In addition, the literature audit was title/abstract-level; a full-text check of the closest works
  (rows 1–7 of LITERATURE_POSITIONING.md) is recommended before submission. These are documentation or
  presentation items and cannot change a scientific claim.
* Not C or D: the core claim, as narrowed, is supported; stronger claims (broad external validity, shift robustness,
  superiority over Bonferroni, exact-energy correctness, quantum relevance) are explicitly not made.

Venue note (editorial, non-scientific): the contribution fits a computational-chemistry-methods or
chemical-informatics journal better than a statistics or quantum-computing venue.

**Research-development cycle: STOPPED.** The evidence is sufficient for the narrow claim; further experiments are
needed only for stronger claims that this manuscript does not make.
