# 10 — Final paper thesis and manuscript-readiness decision

## Thesis set (sections A–I of the brief)

**A. One-sentence thesis.**
A quantum-derived graph-dynamics representation raised the number of conformally certified isomer orderings above a
baseline certifier in the frozen evaluation. Matched classical controls, multiple training draws and finite-shot tests
show that this gain is draw- and selection-dependent, is reproduced by classical limits of the same Hamiltonian, and is
exceeded by stronger classical learners.

**B. One-sentence method contribution.**
The method combines a fixed, classically simulated graph-dynamics feature map with kernel Δ-learning of the
bond-corrected GFN2-xTB error relative to G4(MP2), inside an unchanged graph-level split-conformal certification layer.
Its validity guarantee does not depend on whether the learner is quantum.

**C. One-sentence empirical contribution.**
On 181 held-out QM9 formula graphs (1,534 isomer pairs), QGD-Δ certified 352 pairs versus 287 for the baseline in the
frozen evaluation. Across 20 training draws it certified 257.5 ± 40.3 under the original selection criterion and
382.9 ± 25.8 under decision-aligned selection. Weisfeiler–Lehman, fingerprint and gradient-boosting models certified
523, 505 and 615.

**D. One-sentence quantum-attribution conclusion.**
No quantum-attributable gain was detected: the mean-field approximation of the same Hamiltonian was statistically
indistinguishable, and removing the interaction did not reduce certification. Equivalence with the mean-field control
was not established.

**E. One-sentence limitation.**
All results are exact classical simulations of at most 9 qubits on QM9 chemistry, with correctness defined relative to
G4(MP2). Under finite-shot estimation, certification fell below the baseline.

**F. One-sentence novelty claim.**
Within the literature searched, we did not identify a study that evaluates a quantum graph-dynamics representation for
Δ-learning at the level of conformally certified isomer-ordering decisions while simultaneously testing it against the
mean-field and non-interacting limits of the same Hamiltonian, strong classical learners, multiple training draws and
finite-shot estimation.

**G. Exact recommended title.**
**"Quantum Graph-Dynamics Δ-Learning for Certified Isomer Energy Ordering: A Matched-Control Empirical Evaluation"**

This is the submitted title, kept unchanged for continuity with the frozen abstract and because it already names the
genre accurately. It must first be checked against the submission record (K1: the closest draft in the project reads
"…Ranking…").

**H. Five claims we can safely make.**
1. In the frozen evaluation, QGD-Δ certified 352 isomer orderings (0 incorrect) versus 287 (2 incorrect) for the
   baseline certifier: +65, 95 % CI [39, 92], exact Holm-adjusted p = 4.4 × 10⁻⁶. This is conditional on the training
   draw and the calibration split.
2. Across 20 training draws this gain was not robust under the original selection criterion (257.5 ± 40.3; 5/20 above
   the baseline). With decision-aligned selection, a non-quantum change, it exceeded the baseline in 20/20 draws
   (382.9 ± 25.8).
3. The mean-field approximation of the same Hamiltonian certified a statistically indistinguishable number of pairs (358;
   −6, p = 0.62). No quantum-attributable gain was detected, and equivalence was not established.
4. Weisfeiler–Lehman, fingerprint and gradient-boosting models certified substantially more pairs (523, 505, 615).
5. At 1,000 shots per time point, certification fell below the baseline under both finite-shot protocols (242.9 ± 26.0;
   19.1 ± 7.8).

**I. Five claims we must never make.**
1. QGD-Δ demonstrates quantum advantage, or is quantum-enhanced.
2. QGD-Δ outperforms classical machine-learning models.
3. The certification improvement is caused by quantum correlations or entanglement.
4. QGD-Δ is the first quantum Δ-learning method or the first quantum graph-dynamics molecular representation.
5. QGD-Δ is hardware-ready, shot-robust, scalable to larger molecules, or generalises beyond the tested QM9 chemistry.

## Manuscript-readiness decision

# **PROCEED AFTER TARGETED CORRECTIONS**

**Why not PAUSE.** The evidence is coherent enough to write the paper:
* every number the paper needs has a verified source;
* the A/B/C verdicts are stable across the frozen, Stage 1 and Stage 2 evidence;
* the stochastic inconsistencies have verified replacements;
* the attribution question has a clear, reportable answer: "not detected, equivalence not shown".

No new experiment is needed. The open equivalence test (more draws, re-split averaging) would sharpen the answer to C
but would not change any claim the paper makes. It belongs in Future work, not on the critical path.

**Why not PROCEED unconditionally.** The following targeted corrections, which are documentation and provenance tasks
rather than experiments, must be completed first:
1. **Submitted abstract and title (K1).** Retrieve the exact submitted text and title from the conference record and
   store them, read-only, with the manuscript package.
2. **Pre-registration wording (K9).** Replace "pre-registered" with "specified in writing before execution;
   timestamps not independently verifiable", unless an external timestamp exists.
3. **Method descriptions (K2, K3, K16).** Per-molecule representation; mean-field *approximation*; electronic G4(MP2)
   reference.
4. **p-value provenance (K4).** Use the exact value from `results/exact_signflip_check.json`, with a footnote about the
   abstract's 0.0005.
5. **Finite-shot labelling (K5).** Use 242.9 ± 26.0 and 19.1 ± 7.8 as two labelled protocols; mark 246 as the historical
   value.
6. **Remove unverified values (K6, K7, K8).** Remove 392 and the six-draw list. Re-source the GFN2-xTB check to the
   classical S2 stage (median 0.0016 kcal/mol, demeaned within formula).
7. **Disclosures (K10, K11, K14; claim C27).** B4 under-coverage; B3 data budget; frozen-draw qualifier; B3LYP/TZP reversal.
8. **Reproducibility package.** A QGD lock file including scikit-learn; archived feature and prediction caches with
   checksums; Figures 1–5 and Tables 1–7 generated by script from the committed results; a note on the frozen
   `hash()` defect.
9. **Literature.** Verify every cited reference against its full text, especially 10.1063/5.0336022, 2509.09421 and
   2608.17750, because the project's audits screened abstracts only.
