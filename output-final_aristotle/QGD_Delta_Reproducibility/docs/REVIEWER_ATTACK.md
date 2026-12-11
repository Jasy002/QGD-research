> **Superseded document.** Written for an earlier draft; section numbers and some wording refer to that draft. The
> current text is `../../QGD_Delta_Manuscript/01_FINAL_MANUSCRIPT.md`.

# Reviewer #2 attack (hostile pre-submission review)

For each objection: the attack, whether the manuscript (`01_FINAL_MANUSCRIPT.md`) already addresses it, where, the
clarification added during the close-out, and what remains unanswerable. No experiment was added to answer a reviewer.

| # | Objection | Addressed? | Where | Clarification added in close-out | Residual weakness (honest) |
|---|---|---|---|---|---|
| 1 | **Single training draw.** "352 is one lucky subsample." | Yes | Abstract; §7.3; §7.5; §9 (1); Fig. 4 | Abstract now reports 257.5 ± 40.3 (5/20 > B0) next to 352; §7.3 states that the frozen draw lies above the validation-loss distribution | Conceded: the pipeline improvement does not hold for typical draws under the primary selection |
| 2 | **Stage-2 instability.** "SD 40 with range 173–315 means the method is unstable; the decision-aligned rule is p-hacking." | Yes | §6.9; §7.3; Table 4 | PD-CV is described as a secondary, pre-specified criterion (by the protocol's own statement), applied identically to all representations, labelled a pipeline-selection result, with the 95% grid-edge rate disclosed | PD-CV and its grid were specified by the same team; timing unverifiable |
| 3 | **Mean-field control.** "MF is a straw man / not matched." | Yes | §6.5; §7.2; §7.3 | Defined as a mean-field approximation of the same Hamiltonian with identical features, kernel, data and decision layer; MF equals exact dynamics at U = 0 (unit test) | MF is one specific classical approximation; other classical surrogates (e.g. tensor networks) were not tested — but MF already matches QGD-Δ |
| 4 | **Classical baselines.** "Baselines were not tuned / were chosen to lose." | Yes | §6.6; §7.2 | The baselines win by 153–263 certificates; nothing in the paper relies on them losing | Baselines not re-drawn over 20 draws (L8) |
| 5 | **Gradient-boosting data advantage.** "615 is not comparable." | Yes | §6.6; §7.2; Table 3 ‡; Fig. 3 ‡ | ≈ 4.3× data stated in abstract, methods, table and figure; WL (data-matched, valid) named as the clean comparison | — |
| 6 | **Fingerprint under-coverage.** "505 is invalid." | Yes | §7.2; Table 3 †; Fig. 3 † | 0.906 [0.854, 0.944] with re-split mean 0.952; stated as not a nominal-validity comparison on this split | — |
| 7 | **Finite-shot degradation.** "The method collapses under sampling." | Yes | Abstract; §6.11; §7.4; Table 5; Fig. 5 | Two setups defined, reported separately, never pooled; calibration and deployment both use shot features in setups B and C, so the guarantee's exchangeability assumption holds (manuscript §3.15); the loss is in certificate count, not validity | Conceded; no mitigation (e.g. shot-aware training beyond setup A) tested |
| 8 | **No hardware experiment.** | Yes | Abstract; §6.4; §9 (8) | "no quantum hardware was used" in the abstract | Conceded |
| 9 | **No quantum advantage → why publish?** | Yes | §3; §8 "What the study contributes"; §11 | Contribution framed as a matched-control evaluation separating pipeline improvement from quantum attribution; negative attribution result stated in the abstract | Value depends on venue's appetite for negative/controlled results |
| 10 | **Classical simulation of the feature map.** "≤ 9 qubits is trivially classical; the 'quantum' features are classical features." | Yes | §6.4; §9 (8) | "QGD-Δ is a quantum-derived feature map followed by a classical learner; nothing quantum is trained"; regime is classically simulable | Conceded; the study cannot address hard-to-simulate regimes |
| 11 | **B3LYP/TZP reversal.** | Yes | Abstract; §7.6; Table 6a; §9 (5) | Reversal (−24 [−45, −3]) in the abstract | — |
| 12 | **Reference-method dependence.** "G4(MP2) is not truth." | Yes | §5; §6.2; §9 (6) | "electronic G4(MP2) reference" defined (ZPE added back); correctness relative to it | No higher-level or experimental validation beyond X2 (W1-F12, one graph) |
| 13 | **Dataset limitation.** "QM9 is small and saturated; pairs are cherry-picked." | Yes | §6.1; §7.5; §9 (7) | Similarity-selected pair rule stated; X1/X2 reported as underpowered | Conceded |
| 14 | **Preregistration wording.** "You claim preregistration without a registry." | Yes (fixed) | §6.9; §9 (10); 03 §3 | "pre-registered" removed; replaced by "protocol states it was written before the runs; not independently verifiable; not described as formally preregistered" | — |
| 15 | **Literature novelty.** "Quantum evolution kernels and quantum-kernel Δ-learning exist." | Yes | §4 Positioning | Novelty restricted to the evaluation design; components attributed to prior work [henry2021qek, albrecht2023, rydbergattr2025, qrc2024, kautish2026]; no systematic review claimed | A systematic review was not performed |
| 16 | **Reproducibility.** | Yes | §10; §12; package | 294 automated checks; deeper re-executions; seeds and pins; data manifest | 246 not regenerable; no licence yet; single platform |
| 17 | **Statistical validity.** "Pairs within graphs are dependent; one split; multiple comparisons." | Yes | §6.10; docs/STATISTICS_REGISTRY.md | Graph = unit; Holm over five comparators; conditional nature stated; 0 vs 2 incorrect explicitly given no inferential weight; non-significance ≠ equivalence | No nested draw × split inference (L15) |
| 18 | **p-value provenance.** "Abstract p = 0.0005, paper p = 4.4 × 10⁻⁶ — which is it?" | Yes | §6.10; §7.1; 03 §3; docs/STATISTICS_REGISTRY.md | Historical value explained as 5 × the 10⁴-permutation floor (an upper bound); exact enumeration script and brute-force test provided | — |

## Additional objections considered

* **"The +65 is just the bond-count correction / composition."** C11 alone gave 353 (2 incorrect) on the frozen draw and
  324.6 ± 23.9 over Stage-2 draws (validation-loss); QGD-Δ exceeded C11 only under PD-CV (+54.75) and MF did comparably.
  Stated in §7.2–7.3.
* **"Leakage through the scale model."** The scale model uses five-fold cross-fitted predictions on TRAIN edges (§6.8);
  checked in the code audit (D1).
* **"Molecules-needed count ignores calibration cost."** Stated in §6.9.

## Verdict of the hostile review

No objection requires a new experiment to keep the manuscript truthful. The objections that cannot be answered (1, 7,
8, 9, 10, 13) are conceded explicitly in the manuscript as limitations; none of them is contradicted by a claim in the
text.
