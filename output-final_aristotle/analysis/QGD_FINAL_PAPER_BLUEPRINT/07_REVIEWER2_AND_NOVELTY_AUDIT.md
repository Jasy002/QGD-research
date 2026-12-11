# 07 — Reviewer #2 attack and novelty audit

## Part A. Reviewer #2: 18 objections

Each objection is set out under five headings:
* **Evidence:** what the project has;
* **Can answer:** what that evidence allows us to say;
* **Cannot answer:** what it does not settle;
* **Action:** what changes in the manuscript.

### 1. "There is no quantum advantage, so why publish?"
* **Evidence:** the full attribution battery.
* **Can answer:** the paper does not claim one. Its contribution is the attribution result itself and a reusable
  evaluation template.
* **Cannot answer:** whether *any* quantum representation could help.
* **Action:** state "no quantum advantage" in the abstract-level text, the Introduction and the Conclusion.

### 2. "Stronger classical methods win by 150–260 certificates."
* **Evidence:** frozen draw; 200 re-splits (99–100 %).
* **Can answer:** agreed, and reported in the main table.
* **Cannot answer:** multi-draw variability of the strong baselines (not re-run).
* **Action:** main table; disclose B3's data budget and B4's under-coverage.

### 3. "352 is a favourable draw."
* **Evidence:** 7 draws (262 ± 71); 20 draws (257.5 ± 40.3; max 315).
* **Can answer:** agreed. 352 sits above the MSE-arm distribution, and the paper says so.
* **Cannot answer:** nothing further.
* **Action:** Fig. 4 sits next to Table 2.

### 4. "Is the quantum representation useful at all?"
* **Evidence:** it beats B0 on the frozen draw and C11 under PD; it is matched by MF and beaten by U0 hybrids and strong
  learners.
* **Can answer:** useful as a Δ-learning descriptor relative to B0; no unique usefulness.
* **Cannot answer:** usefulness on other tasks.
* **Action:** the "quantum-derived ≠ quantum-advantageous" paragraph.

### 5. "Is it QML if nothing quantum is learned?"
* **Evidence:** Stage 1 classification: a fixed simulated feature map plus classical KRR.
* **Can answer:** QML only in the "quantum feature map + classical learner" sense; this is stated.
* **Cannot answer:** —
* **Action:** state it in the Method section; qualify "QML" wherever it appears.

### 6. "Classical simulation, not hardware."
* **Evidence:** ≤ 9 qubits (QM9), ≤ 14 (X1), exact.
* **Can answer:** agreed. No hardware claim is made. The finite-shot stress test approximates measurement statistics
  only.
* **Cannot answer:** hardware noise behaviour.
* **Action:** limitations 1, 2 and 12.

### 7. "Data leakage."
* **Evidence:** formula-disjoint split; 0 CAL/TEST molecules in training; TRAIN-only standardisation and tuning;
  independent audit.
* **Can answer:** none found.
* **Cannot answer:** researcher-level choices before an unverifiable timestamp; TEST reuse by earlier stages.
* **Action:** disclose; drop the tautological permutation check.

### 8. "G4(MP2) is not ground truth."
* **Evidence:** electronic G4(MP2) reference (ZPE re-added).
* **Can answer:** correctness is defined relative to G4(MP2); the reference is stated precisely.
* **Cannot answer:** orderings relative to experiment or to higher-level theory.
* **Action:** Problem formulation; limitation 6.

### 9. "The statistics are conditional on one split."
* **Evidence:** exact p; re-splits; calibration bootstrap; 20 draws.
* **Can answer:** agreed. The conditional result is reported next to the multi-draw results.
* **Cannot answer:** a full nested (draw × split) inference was not run.
* **Action:** §6 statistics flags S-F1 and S-F2.

### 10. "Generalisation?"
* **Evidence:** X1 (3 vs 4, power 0.37); X2 (one graph); element-class holdout.
* **Can answer:** no evidence of generalisation, and none is claimed.
* **Cannot answer:** behaviour on larger or other chemistries.
* **Action:** limitation 11.

### 11. "Computational cost."
* **Evidence:** 0.036 CPU-s per molecule for the simulation; KRR in minutes; mean ~750 two-qubit gates in the Trotter
  estimate; ≥ 10⁴ shots per time point needed to approach the noiseless count.
* **Can answer:** no cost justification. Classical alternatives are cheaper and better.
* **Cannot answer:** hardware cost.
* **Action:** state it in the Discussion.

### 12. "Hyper-parameter selection decides everything."
* **Evidence:** λ-profile range 359; PD vs MSE +125; grid edges.
* **Can answer:** agreed. Selection is the dominant non-quantum driver, and the paper reports it as a finding.
* **Cannot answer:** the optimum beyond the grid edge (PD, m = 1/64).
* **Action:** Robustness section; limitation 14.

### 13. "Finite shots destroy it."
* **Evidence:** 242.9 ± 26.0; 19.1 ± 7.8.
* **Can answer:** agreed, reported with both protocols.
* **Cannot answer:** whether a shot-aware standardisation would fix it (not run).
* **Action:** Section 12; future work.

### 14. "Prior-art overlap."
* **Evidence:** 2509.09421 (overlap 4–5); 10.1063/5.0336022 (overlap 4); 2107.03247; 2211.16337; 2608.17750; 2412.06758.
* **Can answer:** the method family is conceded. Only the evaluation and attribution combination is claimed, narrowly.
* **Cannot answer:** completeness of the search (no Scholar, Scopus, WoS or patents; abstract-level screening).
* **Action:** Related work; novelty statement with the search limits.

### 15. "Insufficient novelty."
* **Evidence:** novelty audit (Part B).
* **Can answer:** the contribution is evidential (an attribution study); the venue choice should reflect this.
* **Cannot answer:** reviewer taste.
* **Action:** position the paper as an evaluation or negative-result study.

### 16. "Pre-registration is unverifiable."
* **Evidence:** single squashed commit.
* **Can answer:** the protocols exist and the mechanical rule outcomes (C, E) are recorded.
* **Cannot answer:** timestamps.
* **Action:** reword (K9).

### 17. "The interaction-off and no-dynamics controls beat QGD-Δ only at lower coverage."
* **Evidence:** coverage 0.88–0.93; gate-passing C11⊕U0 > C11⊕Q.
* **Can answer:** agreed. The conclusion rests on the gate-passing comparison.
* **Cannot answer:** why these controls under-cover (not investigated).
* **Action:** qualifier in the Attribution section.

### 18. "The abstract contained errors."
* **Evidence:** Stage 1 abstract audit (K2, K3, K13).
* **Can answer:** the full paper uses corrected method descriptions without contradicting the abstract's conclusions.
* **Cannot answer:** —
* **Action:** see `09_ABSTRACT_ALIGNMENT.md`.

## Part B. Novelty audit

The basis is the project's literature audits:
* QML stage: 1,352 records;
* Stage 2: 822 records;
* Stage 3: 2,610 records.

Screening was by title and abstract, with no full text, and Google Scholar, Scopus, WoS and patent databases were not
searched. Every reference below is as recorded in those audits and must be checked against its full text before citation.

**A. What is genuinely new (at the level of what was searched).**
* No single study was found that combines:
  * a graph-dynamics quantum feature map;
  * a differential (isomer-pair) Δ-error target;
  * graph-level simultaneous conformal certification;
  * attribution against the same-Hamiltonian mean-field limit, non-interacting and no-dynamics limits, strong
    classical learners, 20 training draws and finite-shot estimation.
* Empirical facts specific to this study:
  * the decision-level gain is reproduced by the mean-field limit, by composition descriptors and by non-interacting
    dynamics;
  * the gain is training-draw dependent under MSE selection;
  * deploying exact-trained features on shot estimates collapses certification.

**B. What is known.**
* Quantum-evolution and graph-dynamics kernels (2107.03247, 2211.16337, 2509.09421, 2608.17750).
* Quantum reservoirs for molecules (2412.06758, 2609.11071).
* Quantum-kernel Δ-learning of semiempirical errors (J. Chem. Phys. 2026, 10.1063/5.0336022).
* Conformal prediction in QML and molecular ML (2304.03398, 2511.18225, 2310.12033).
* Classical Δ-ML.
* QML benchmarking showing that tuned classical models usually win (2403.07059, 2409.04406).
* Decision- or conformal-aware model selection (2110.09192 and related).

**C. Combinations of known components.** QGD-Δ itself (graph-dynamics features + KRR Δ-learning + conformal certification);
PD-CV; the hybrid concatenation.

**D. Empirical evaluation contribution.** A decision-level (certificate-count) evaluation, rather than a regression-error
evaluation, of a quantum-derived representation, with a reproduced frozen result, independent reimplementation and
multi-draw robustness.

**E. Attribution contribution.** An ablation ladder that isolates the quantum ingredient (no dynamics → single-site
dynamics → mean-field interaction → beyond mean field), with fixed readout, learner and certifier. It is reported
together with a pre-specified equivalence margin, which was not met.

**Single narrow novelty statement:**

> *"Within the literature searched (arXiv, Crossref and OpenAlex queries; title and abstract screening), we did not
> identify a study that evaluates a quantum graph-dynamics representation for Δ-learning at the level of conformally
> certified isomer-ordering decisions while simultaneously testing it against the mean-field and non-interacting limits
> of the same Hamiltonian, strong classical learners, multiple training draws and finite-shot estimation."*

Forbidden: "first-ever", "no previous work", "unprecedented", "novel quantum representation", "first quantum
Δ-learning".
