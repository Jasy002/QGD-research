# 02 — Scientific positioning, contribution audit, research questions, hypotheses

## 1. Central question (unchanged from the brief)

> Can a quantum-derived molecular representation improve selective certification of inexpensive molecular energy
> ordering, and can any observed improvement be attributed specifically to the quantum component rather than to the
> underlying representation or learning machinery?

## 2. The A / B / C distinction (must appear in the Introduction, Results, Attribution, Discussion and Conclusion)

| Statement | Evidence | Verdict | Paper wording |
|---|---|---|---|
| **A.** QGD-Δ improves over the original certification baseline (B0) | Frozen draw: 352 vs 287, +65 [39, 92], exact Holm p = 4.4 × 10⁻⁶. Seven Stage 1 draws (frozen criterion): above B0 in 2/7. Twenty Stage 2 draws: MSE criterion 5/20; decision-aligned (PD) criterion 20/20. 200 re-splits of the frozen models: positive in 98.5 %. Reversed at B3LYP/TZP | **Supported in the frozen evaluation.** Not robust across training draws under the frozen selection criterion. Robust across draws only with decision-aligned selection, which is not a quantum effect | "In the frozen evaluation, QGD-Δ certified 65 more pairs than the baseline certifier. This gain depended on the training draw under the original selection criterion and was consistently reproduced only with decision-aligned model selection." |
| **B.** QGD-Δ performs better than classical controls | Better than B0 (frozen draw), and better than C11 only in the PD arm. Not better than MF (−6; P5 inconclusive). Below WL (−171), fingerprint (−153), GB (−263), U0/ND24 (below gate) and C11⊕U0 | **No** against the matched and stronger classical controls. Yes only against the weakest classical reference (B0) and, arm-dependently, against C11 | "Stronger classical learners certified substantially more pairs than QGD-Δ." |
| **C.** The improvement is caused by quantum computation | MF matches (−6, p = 0.62; Stage 2 P5 inconclusive, not equivalent). Removing the interaction does not hurt (U0, C11⊕U0). Q1's performance sits in the element-occupation block (349 of 352) | **Not established.** The data lean against it, but equivalence is not shown | "No quantum-attributable gain was detected. Equivalence with the mean-field control was not established." |

**Guard rule for the manuscript.** Any sentence that reports A must sit within one sentence of the qualifier "relative to the
baseline certifier only". No sentence may place "quantum" and "improvement" together without the C verdict.

## 3. Positioning

* **Is:** a controlled empirical evaluation of a quantum-derived graph-dynamics representation, applied to selective
  molecular energy-ordering certification. It uses matched classical controls, multi-draw robustness, finite-shot
  stress testing and an explicit attribution analysis. Its guiding question is *"where does the observed benefit come
  from?"*
* **Is not:** a quantum-advantage paper, a "QML beats classical chemistry" paper, or a superiority claim for QGD-Δ.
* **Genre:** an evaluation and attribution study whose principal results are a positive result relative to a fixed
  baseline and negative or inconclusive results on attribution. It fits a specialist computational-chemistry or
  QML-methodology venue, or a benchmarks / negative-results track.

## 4. Research contribution audit

| Contribution | Evidence | Strength | Status | Safe wording | Unsafe wording |
|---|---|---|---|---|---|
| QGD-Δ representation (graph Ising-type dynamics, 144-d readout) | Implemented and independently re-implemented (≤ 1.8 × 10⁻¹⁵). Literature: same family as quantum-evolution and local-detuning kernels (arXiv 2107.03247, 2211.16337, 2509.09421; overlap 4–5 with 2509.09421) and Ising-dynamics graph features (2608.17750) | Low as a method contribution | **SUPPORTED WITH QUALIFICATION** (as an instance of a known family) | "We instantiate a graph-dynamics feature map of the quantum-evolution-kernel family for molecular Δ-learning" | "a novel quantum representation"; "first quantum graph-dynamics molecular representation" |
| Selective certification framework (B0) | The frozen classical certification-graph method from the project's separate classical study. Validity is machine-checked as an abstract statement (`S1Theory.lean`) | Inherited, not a QGD contribution | **DIRECTLY SUPPORTED** (as prior or companion work) | "We use an unchanged, previously specified certification layer" | "our quantum certification framework" |
| Conformal uncertainty | Graph-max split conformal, rank 137/143; holds for any TRAIN-fitted g | Standard technique, correctly applied | **DIRECTLY SUPPORTED** | "Validity does not depend on the learner, quantum or not" | "QGD-Δ provides certified guarantees"; "quantum conformal" |
| Matched classical mean-field control | Same H, parameters, time grid, readout layout, kernel, grid, subsample and decision layer; differs only in the dynamics (product state) | Strong design element | **DIRECTLY SUPPORTED** | "a same-Hamiltonian mean-field control isolates correlations beyond mean field" | "same dynamics"; "proves the gain is classical" |
| Stronger classical baselines (WL, fingerprint, GB) | Frozen draw and 200 re-splits; B3 has more data; B4 under-covers on the frozen split | Strong | **DIRECTLY SUPPORTED** | "stronger classical learners certified 505–615 pairs" | hiding them in the supplement; omitting B4's coverage or B3's data budget |
| Training-draw robustness | 7 Stage 1 draws; 20 Stage 2 draws × 2 selection arms | Strong (and unfavourable to the headline) | **DIRECTLY SUPPORTED** | "the frozen-draw gain was not robust under the original criterion" | "robust improvement" without naming the arm |
| Decision-aligned selection (PD-CV) | +125 for Q; neutral for C11 and U0; MF falls below the gate; not novel (overlap 3–4) | Moderate, pipeline-level | **SUPPORTED WITH QUALIFICATION** | "a pipeline-level (non-quantum) correction" | "quantum enhancement"; "novel selection criterion" |
| Finite-shot analysis | Two protocols, seeded: 242.9 ± 26.0; 19.1 ± 7.8 | Strong (negative) | **DIRECTLY SUPPORTED** | "certification fell below the baseline under finite-shot estimation" | "shot-robust"; "hardware-ready" |
| Quantum attribution analysis | MF, U0, ND24, C11, feature blocks, hybrids, low data, strata | Strong design; inconclusive on equivalence | **SUPPORTED WITH QUALIFICATION** | "no quantum-attributable gain was detected; equivalence not established" | "showed the gain is not quantum" as a proven null; "quantum advantage" |
| Quantum advantage / hardware relevance | None | — | **NOT SUPPORTED → remove from the narrative** | — | any such claim |

## 5. Research questions (scope unchanged; refined wording proposed in italics)

* **RQ1.** Can QGD-Δ improve selective certification relative to the original certification framework?
  *Refinement: "…in the frozen evaluation, and how does this depend on the training draw and the model-selection
  criterion?"* RQ3 covers the robustness half, so RQ1 can stay as given.
* **RQ2.** Is the observed improvement specifically attributable to the quantum component?
  *Refinement: "…as tested against the mean-field approximation of the same Hamiltonian, the non-interacting limit,
  and no-dynamics and composition descriptors."*
* **RQ3.** How robust is QGD-Δ across training draws and model-selection strategies?
* **RQ4.** How does finite-shot estimation affect decision-level certification?
  *Refinement: "…under (i) training and deployment on shot-estimated features and (ii) training on exact features with
  deployment on shot-estimated features."*

## 6. Hypotheses: provenance and outcome

Provenance labels:
* **PS-QML**: specified in `QML_PROTOCOL.md` before the primary run (the timestamp is not independently verifiable, K9).
* **PS-S2**: specified in `STAGE2_ENHANCEMENT_PROTOCOL.md` before the Stage 2 runs (same caveat).
* **POST-HOC**: formulated after the results were seen (Stage 1 audit diagnostics, D2 grid).

| ID (paper) | Neutral hypothesis | Provenance | Test | Outcome |
|---|---|---|---|---|
| H1 | QGD-Δ changes the number of valid certificates relative to B0 (GFN2-xTB, frozen split) | PS-QML (primary endpoint, two-sided sign-flip test, Holm over 5) | +65, exact Holm p = 4.4 × 10⁻⁶ | **Supported on the frozen draw** |
| H2 | Any QGD-Δ difference from B0 persists against the matched mean-field control | PS-QML (decision rule B) | −6 [−26, 14], p = 0.62 | **Not supported** (no detectable quantum-specific difference) |
| H2′ | Q − MF is equivalent to zero within ±15 certificates across draws | PS-S2 (rung D, P5) | MSE −17.8 [−50.4, 15.0]; PD +5.0 [−22.7, 33.2] | **Inconclusive**: equivalence not shown |
| H3 | QGD-Δ differs from stronger classical comparators (WL, fingerprint, GB) | PS-QML (Holm family) | −171, −153, −263; all p < 10⁻¹⁹ (exact) | **QGD-Δ is significantly below all three** |
| H4 | The H1 result holds across training draws (frozen criterion) | POST-HOC in Stage 1 (seven draws); PS-S2 (20 draws, E1, reported as an estimate rather than a test) | 2/7; 5/20; mean 257.5 vs 287 | **Not supported** |
| H5 | Decision-aligned selection stabilises certification without validity loss | PS-S2 (H6) | Q: +125.4; SD ratio 0.64 [0.42, 0.99]; not uniform across representations | **Supported for QGD-Δ** (pipeline-level, non-quantum) |
| H6 | The conclusions survive 1,000-shot deployment | PS-S2 (H7); finite shots listed as a failure-first test in PS-QML without a direction | 242.9 ± 26.0 (train and deploy on shots); 19.1 ± 7.8 (exact-trained) | **Rejected**: certification falls below B0 |
| H7 | Quantum features give a low-data or molecular-class advantage over MF | PS-S2 (H8, H9) | Q − MF never supported | **Rejected** |
| H8 | The bond interaction (the only source of correlations) contributes certificates | PS-S2 (P3, P6, P8) | negative in both arms | **Rejected** (removing the interaction helps) |
| X1 | Shorter evolution or other grids favour Q over MF | POST-HOC (T = 2/4, D2 grid, Stage 1 a5 feature blocks) | sign flips (+90 … −44) | **Exploratory only.** Report as sign instability, never as a finding |

**Brief's example H3.** The wording "finite-shot estimation degrades certification" is directional and was not written in
that form before the results. Use the protocol-specified H6 ("the conclusions survive 1,000-shot deployment") instead.
