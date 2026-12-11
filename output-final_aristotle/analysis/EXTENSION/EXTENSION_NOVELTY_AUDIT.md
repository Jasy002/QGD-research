# EXTENSION_NOVELTY_AUDIT (Part XX; repeated against the final formulation)

The final formulation is: the frozen Certification Graph (A), plus an optional size-band Mondrian calibration
(C_size), plus a set of proved impossibility / tightness / optimality statements. Re-audit queries (final
formulation) are in `literature/topic_search.json` (the last four queries). No work on conformal certification of
molecular isomer energy orderings was returned (abstract-level search only; see the access limitations in
`EXTENSION_LITERATURE_AUDIT.md` §0).

## Contribution 1 — Size-band Mondrian max-score calibration (C_size)

* **Prior work:** Mondrian conformal prediction (Vovk et al. 2005; Vovk 2012); group-conditional coverage (Romano
  et al. 2020; Gibbs et al. 2023/2025); hierarchical / group-level exchangeability (Dunn et al. 2022; Lee et al.
  2023/2026).
* **Already known:** calibrating a conformal threshold separately in pre-specified disjoint groups gives group-wise
  validity.
* **What this project adds:** the application of that construction to the frozen graph-max score, with heavy-atom
  bands as groups. The result is a formal size-band-conditional graph-level guarantee within the QM9 size range.
* **Why the difference matters:** molecular size is the dominant shift axis in this project, and the band guarantee
  makes coverage explicit per size instead of marginal.
* **Evidence:** QM9T band coverage 0.964–0.981 (A: 0.925–0.944), at a 34 % loss of certificates. The pre-registered
  survival rule was met. The frozen Bonferroni comparator meets the same rule.
* **Remaining limitation:** it is vacuous outside the calibrated sizes (0 certificates on X1/X3). Its evidence is
  non-confirmatory (QM9T was seen before), and it offers no protection against unrepresented chemistry (X2ALL: 2
  wrong certificates remain).
* **Novelty category: E — Incremental application.**

## Contribution 2 — Impossibility / tightness / optimality statements (Lean)

* **Prior work:** impossibility of distribution-free validity under arbitrary shift and of pointwise conditional
  coverage (Barber et al. 2023; Vovk 2012; Foygel Barber et al. 2021); LP / TV / density-ratio robust conformal
  (Aolaritei et al. 2025; Cauchois et al. 2020; Tibshirani et al. 2019); tightness of Bonferroni; union-bound
  composition; post-selection invalidity (the logic behind Jin & Candès 2023).
* **Already known:** all of the mathematics.
* **What this project adds:** machine-checked statements specialised to the certification pipeline, with explicit
  hypotheses. These are the 16 theorems in `DRQR.Ext`, for example "15 reference pairs cannot calibrate at
  α < 1/16" and "data-adaptive α allocation: 76/400 vs 40/400". They tie each extension verdict to a formal reason.
* **Why the difference matters:** they turn claims such as "shift-aware", "reference-aware" or "decision-optimal"
  into statements with exact assumptions, or show the claims to be unattainable.
* **Evidence:** Lean build, no `sorry`, standard axioms only (`EXTENSION_LEAN_AUDIT.md`).
* **Remaining limitation:** each statement is elementary, and none is a new theorem.
* **Novelty category: E — Incremental application** (formal documentation of known facts in this setting). It is
  **not** A. It is not B either, because no new statistical methodology results.

## Contribution 3 — Negative empirical findings

* **Prior work:** none specific to this pipeline.
* **What this project adds:**
  * support-overlap failure makes weighted conformal vacuous for all larger-molecule sets;
  * calibrated chemical risk flags receive *narrower* thresholds and worsen the strained-cage set;
  * within-graph dependence is negligible (ICC ≈ 0.06), which explains the absence of a max-score advantage over
    Bonferroni;
  * a reference-aware bound is infeasible with the available W1-F12 data;
  * the only cost-reducing re-allocation is invalid and produced more wrong certificates.
* **Evidence:** `EXTENSION_RESULTS.md`, reproducible to the byte.
* **Remaining limitation:** non-confirmatory (all data seen before); small external sets.
* **Novelty category: E — Incremental application.**

## The frozen core contribution

It is unchanged: **D — New integration / application** (max-score split-conformal calibration of differential
isomer-energy errors over formula graphs; FINAL_NOVELTY_AUDIT).

## Rejected candidates

| candidate | reason for rejection |
|---|---|
| shift-aware certification theorem | known (LP / TV / weighted CP); vacuous on the data |
| conditional chemical coverage theorem | known (Mondrian); only size bands survive, as an application |
| reference-uncertainty composition theorem | elementary; not attainable with the data |
| graph-dependent risk theorem | no dependence to exploit; Bonferroni tight from marginals |
| decision-constrained certification theorem | trivial within the framework; adaptive variants invalid |
| cost-aware certification theorem | would change the frozen graph rule; complexity only |
| "Risk-Aware Certification Graph" | equals existing concepts (risk control + Mondrian + robust CP + deferral); name discarded; no framework retained (G not retained) |
