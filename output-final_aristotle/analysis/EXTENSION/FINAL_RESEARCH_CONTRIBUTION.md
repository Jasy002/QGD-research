# FINAL_RESEARCH_CONTRIBUTION

## 1. Final scientific problem

The problem is to decide which pairwise energy orderings of molecular isomers need an expensive reference
calculation. Orderings that a cheap approximate method (GFN2-xTB; on QM9 also three DFT levels) already resolves are
certified relative to the reference G4(MP2), with a finite-sample graph-level guarantee on the probability of any
wrong certificate. Reference calculations are spent only on unresolved pairs.

## 2. Existing limitation

The frozen Certification Graph (status B, narrow conditional method) is valid only under exchangeability of formula
graphs between calibration (QM9, ≤ 9 heavy atoms, C/H/N/O/F) and deployment. It does not provide:
* coverage under strong shift (PAF64 graph coverage 0.875);
* group-conditional validity;
* validity relative to higher-level references or exact energies;
* any advantage over Bonferroni;
* savings that do not depend on free calibration data.

## 3. Gap that was actually addressed

Only G2 (conditional validity) was addressed positively, and only within the calibrated size range. This was done
with a pre-specified size-band (Mondrian) calibration of the graph-max score. G4 (decision-aware certification) and
G5 (graph-wide risk) were resolved negatively with proofs. G1, G3, G6, G7 and G8 remain open, each with a proved
impossibility or infeasibility reason.

## 4. New mathematical result, if any

No new mathematical theory. Sixteen elementary statements were machine-checked in Lean
(`RequestProject/ExtensionTheory.lean`):
* impossibility under arbitrary shift, and the Lévy–Prokhorov-coupling form of a shift allowance;
* density-ratio transfer;
* Mondrian ⇒ marginal, marginal ⇏ group, and the small-group threshold impossibility;
* tight model-plus-reference composition and the 15-pair infeasibility;
* Bonferroni tightness from marginal information;
* optimality of certify-all-resolvable within the valid class, and invalidity of data-adaptive risk allocation.

All are known or immediate from known results.

## 5. New algorithmic component, if any

One optional variant: size-band Mondrian max-score calibration (C_size), which uses the known Mondrian
construction. No new algorithmic framework was retained. The combined "risk-aware" framework was not retained, and
its name was discarded as a relabelling of existing concepts.

## 6. Empirical validation

* **Protocol and runs:** pre-registered protocol (commit `d3645bf`); one-component-at-a-time evaluation on QM9T
  (181 graphs), X1A (40), X2G (1, W1-F12) and X3A (16), plus the post-hoc X2 all-pairs set (946 pairs); two
  byte-identical runs.
* **C_size:** on QM9T, band-wise graph coverage went from 0.925–0.944 to 0.964–0.981, and the composition-class
  minimum from 0.857 to 0.929, at 287 → 190 certificates.
* **Caveat:** non-confirmatory, because all evaluation sets had been used for the baseline before.

## 7. Distribution-shift result

* Distribution-free validity under arbitrary shift is impossible (proved).
* Weighted conformal calibration is valid only with support overlap. Overlap fails for both larger-molecule sets
  (density-ratio classifier accuracy 1.000), so the method abstains on all of X1 and X3.
* TV-robust calibration (ρ = 0.025) leaves X3 coverage at 0.875.
* The additive form `d_cal + Δ_shift` is valid only as `σ̂(q + ε)` at level `1 − α − ρ` under an unverifiable
  coupling assumption.

## 8. Reference-uncertainty result

* Model and reference error compose only through the triangle inequality with **added** failure probabilities. This
  is tight: calibrating both parts at α can fail at 2α.
* With the 15 available G4(MP2)/W1-F12 pairs, no calibrated reference bound exists at α < 1/16.
* Certification remains relative to G4(MP2). The known X2 failures are approximate-method errors (24.8 and
  35.3 kcal/mol), not reference errors.

## 9. Decision-utility result

* Given the calibrated bound, certifying every resolvable pair minimises reference calculations among policies that
  stay within the guarantee (proved).
* Re-allocating the risk budget after seeing approximate gaps is invalid (proved: 76/400 vs 40/400). Empirically it
  produced 5 vs 2 wrong certificates.
* Pre-data weighted allocation is NP-hard in general but trivial at the frozen graph sizes, and it equals Bonferroni
  within a formula.
* No valid extension reduced reference calculations relative to the frozen method on QM9T.

## 10. Chemical applicability

* The method applies to C/H/N/O/F isomers within the calibrated population.
* The size-band variant certifies only molecules with ≤ 9 heavy atoms.
* Strained cages, benzocyclopropenes and high-energy non-benzenoid polycyclics are outside the reliable regime.
* A calibrated small-ring risk flag receives a narrower threshold in QM9 and doubles wrong certificates on the
  strained C8H8 set. The failure chemistry is not represented in calibration.
* Within-graph edge errors are nearly independent (ICC ≈ 0.06).

## 11. Novelty classification

* Core method (frozen): **D — New integration / application**.
* Every extension item (size-band variant, formal statements, negative findings): **E — Incremental application**.

## 12. Strongest defensible contribution

A classical, conservative filter that certifies isomer energy orderings relative to G4(MP2), with a Lean-checked
graph-level guarantee under formula-graph exchangeability. It comes with:
* an optional size-band-conditional guarantee within the calibrated size range;
* a machine-checked account of which extensions are impossible, infeasible with the available data, or invalid.

On the available data, the existing conditional method is essentially the strongest defensible formulation.

## 13. Remaining limitations

* No confirmatory external validation (16 of the 180 required external graphs).
* No valid shift robustness.
* No calibrated higher-level-reference validity.
* No failure-aware abstention that locates the known failures.
* No advantage over Bonferroni.
* Savings depend on free calibration data.
* The size-band variant is vacuous outside ≤ 9 heavy atoms.
* All extension evidence is non-confirmatory.
* Literature checked at abstract level only.

## 14. Claims explicitly prohibited

* universally valid; exact molecular energy (certification); reference-independent;
* quantum advantage; quantum-enhanced;
* first; best; optimal (unqualified); superior; outperforms;
* general chemical-space validity; guaranteed computational savings; broadly validated;
* distribution-free under arbitrary shift; new conformal theorem;
* shift-robust, reference-aware, failure-aware or cost-optimal certification;
* a new statistical method or framework;
* any euphemism implying one of these.

## 15. Exact manuscript-level contribution statement

"We present a calibrated certification graph that decides, for pairs of molecular isomers, whether an approximate
quantum-chemical method already resolves their energy order relative to the G4(MP2) reference, so that expensive
reference calculations are reserved for unresolved pairs. Using established max-score split-conformal calibration
over formula graphs, the procedure has a machine-checked guarantee: if calibration and deployment formula graphs are
exchangeable, all certificates in a new graph are correct with probability at least 0.95. An optional pre-specified
size-band calibration gives the same guarantee within each heavy-atom band of the calibration population, at the
cost of about one third of the certificates. We further prove, and confirm on the available data, that
distribution-free validity under arbitrary chemical shift, calibrated certification against a higher-level
reference with the available reference data, graph-wide risk bounds meaningfully tighter than Bonferroni, and
data-adaptive reallocation of the error budget are impossible, infeasible or invalid in this setting. The
contribution is an application of existing conformal methodology with a formally audited scope, not a new
statistical theory."
