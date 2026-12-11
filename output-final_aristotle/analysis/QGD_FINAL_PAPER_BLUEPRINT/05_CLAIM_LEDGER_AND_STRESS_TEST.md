# 05 — Claim ledger and claim stress test

Abbreviations:
* Sources: F = frozen draw (`QML/results/qml_results.json`, reproduced); S1 = Stage 1 audit; S2 = Stage 2; X = exact
  recomputation in this blueprint.
* Confidence: H/M/L. Reviewer risk: H/M/L.

## 1. Claim ledger

| ID | Claim | Section | Evidence source | Experiment / version | Numerical support | Statistical support | Conf. | Risk | Final action |
|---|---|---|---|---|---|---|---|---|---|
| C01 | QGD-Δ certified more pairs than B0 in the frozen evaluation | Results | F; S1 reruns; X | frozen draw, MSE-CV, frozen grid | 352 vs 287 | +65 [39, 92]; exact Holm p 4.4 × 10⁻⁶ (abstract: 0.0005, floor) | H | M | **KEEP WITH QUALIFICATION** ("in the frozen evaluation"; conditional inference) |
| C02 | The improvement over B0 is a robust property of QGD-Δ | Results / Robustness | S1 (7 draws); S2 (20 draws) | MSE-CV | 262.4 ± 71.1 (2/7 > B0); 257.5 ± 40.3 (5/20) | descriptive | H (that it is *not* robust) | H | **REWRITE** → "not robust across training draws under the original criterion" |
| C03 | With decision-aligned selection, QGD-Δ exceeds B0 in every draw | Robustness | S2 E1/E3 | PD-CV, 20 draws | 382.9 ± 25.8; 20/20 | PD − MSE +125.4 [103.9, 146.9] | H | M | **KEEP WITH QUALIFICATION** (secondary arm; non-quantum; fixed CAL/TEST split; grid edge) |
| C04 | QGD-Δ produced 0 incorrect certificates | Results | F | frozen draw | 0 vs 2 | binomial p = 0.5; redraws gave 0, 0, 5, 2, 1, 0, 1 | H (number) | H (if read as reliability) | **KEEP WITH QUALIFICATION** (number only; no reliability claim) |
| C05 | Conformal validity is preserved and learner-independent | Certification | S1 §15; `S1Theory.lean` | all | coverage 0.961 (Q1); re-split means 0.946–0.952; shuffled/random controls 0.945 | CP intervals | H | L | **KEEP** (state marginal, per-graph, exchangeability) |
| C06 | The improvement is attributable to the quantum component | Attribution | F; S1; S2 | all | −6; P5 −17.8 / +5.0 | not supported | H | — | **REMOVE** (never claim) |
| C07 | The improvement was *shown* not to be attributable to the quantum component | Attribution / abstract | F; S1; S2 | — | −6, p = 0.62; P5 inconclusive | not an equivalence test | M | H | **REWRITE** → "no quantum-attributable gain was detected; equivalence not established" |
| C08 | Mean-field control certified 358 (−6 vs Q1, p = 0.62) | Results | F; S1; X | frozen draw | 358; −6 [−26, 14] | exact p 0.622 | H | L | **KEEP** (wording: "mean-field approximation of the same Hamiltonian") |
| C09 | Q − MF is unstable in sign across specifications | Attribution | S1 a5/a5b/a3b; QML T/n/grid | mixed | −240 … +90 | exploratory, unadjusted | H | M | **KEEP WITH QUALIFICATION** (labelled exploratory) |
| C10 | Removing the interaction does not reduce certification | Attribution | S1 (U0 418); S2 P3/P6 | single draw; 20 draws | +66 (U0 vs Q1); P3 −120 / −54 | Holm-adjusted (S2) | H | M | **KEEP WITH QUALIFICATION** (U0 under-covers; carry the claim with C11⊕U0 vs C11⊕Q) |
| C11 | Stronger classical learners certify substantially more | Results | F; S1 re-splits | frozen draw; 200 re-splits | 523, 505, 615 vs 352 | exact p < 10⁻¹⁹; 99–100 % of re-splits | H | L | **KEEP** (add the B4 coverage and B3 data caveats) |
| C12 | QGD-Δ outperforms classical methods | anywhere | — | — | contradicted | — | — | — | **REMOVE** |
| C13 | QGD-Δ and MF predictions correlate at 0.85 | Attribution | F; S1 | frozen draw | 0.8546 (molecule); 0.726 (pair) | — | H | L | **KEEP WITH QUALIFICATION** ("molecule-level"; give the pair level) |
| C14 | QGD-Δ uses molecular-pair representations | Method | code | — | per molecule | — | H (false) | H | **REMOVE / REWRITE** → per-molecule; pairs by differencing |
| C15 | At 1,000 shots QGD-Δ certified 246 | Finite shots | F | unseeded | 246 | single draw | M | H | **REWRITE** → 242.9 ± 26.0 (seeded, 10 realisations), with 246 noted as the recorded abstract value |
| C16 | Finite-shot deployment of exact-trained models collapses | Finite shots | S2 FS1/FS2 | seeded | 19.1 ± 7.8; 15.2 % wrong | 20 realisations | H | L | **KEEP** (as a separate protocol) |
| C17 | QGD-Δ is shot-robust or hardware-ready | — | contradicted | — | — | — | — | — | **REMOVE** |
| C18 | Novelty: first quantum Δ-learning / first graph-dynamics molecular representation | Intro | literature audits | — | contradicted (10.1063/5.0336022; 2509.09421; 2608.17750) | — | — | H | **REMOVE** |
| C19 | Novelty: narrow evaluation/attribution combination "within the literature searched" | Intro / Related work | literature audits | abstract-level searches | — | — | M | M | **KEEP WITH QUALIFICATION** (state the search limits) |
| C20 | Accuracy: QGD-Δ reduces the differential residual relative to B0 | Results | F | frozen draw | MAE 3.39 → 2.72 | −0.67 [−0.88, −0.45] | H | L | **KEEP WITH QUALIFICATION** (frozen draw; MF 2.79, WL 1.96, GB 1.44) |
| C21 | Practical usefulness: QGD-Δ reduces expensive evaluations | Discussion | F; S2 | frozen draw; PD arm | test molecules needing G4(MP2): 2,256 → 2,155 (F); 643 avoided (PD) vs 560 (C11) | — | M | H | **KEEP WITH QUALIFICATION** (relative to B0 only; classical models avoid more; calibration references not costed; no wall-clock advantage) |
| C22 | Generalisation beyond the QM9 test formulas | Discussion | X1, X2, family holdout | — | X1 3 vs 4 (underpowered); X2 single graph | none | L | H | **KEEP WITH QUALIFICATION** as "not established" |
| C23 | Scalability to larger molecules or qubit counts | — | none (X3 not run) | — | — | — | — | H | **REMOVE** (state as a limitation) |
| C24 | Hardware relevance (Trotter gate counts, analog implementability) | Method / Limitations | `qgd.py: trotter_resources` | estimate | ~750 mean two-qubit gates | — | M (as an estimate) | H | **KEEP WITH QUALIFICATION** (estimate only; no circuit built or run) |
| C25 | The protocol was pre-registered | Methods | protocol files | — | timestamps unverifiable | — | L | H | **REWRITE** → "specified in writing before execution; timestamps not independently verifiable" |
| C26 | No data leakage | Methods | S1 §9 | — | 0 CAL/TEST molecules in training | — | H | M | **KEEP** (drop the tautological permutation check) |
| C27 | QGD-Δ improves certification at every approximate level | Results | F (secondary levels) | — | reversed at B3LYP/TZP (−24, p 0.036) | Holm | H (false) | H | **REWRITE** → report all levels, including the reversal |
| C28 | Decision-aligned selection is a novel or quantum contribution | Robustness | S2 lit. audit | — | overlap 3–4; helps MF too | — | H (false) | M | **REWRITE** → pipeline-level, non-quantum, not novel |
| C29 | "No-dynamics 24-number representation = 392" | anywhere | none | — | untraceable | — | — | H | **REMOVE** |
| C30 | Independent GFN2-xTB check agrees | Methods | classical S2 stage | tblite | median 0.0016 kcal/mol (demeaned, within formula) | — | H | L | **KEEP WITH QUALIFICATION** (correct the quantity and the source, K8) |

## 2. Claim stress test (five strongest claims, weakened until defensible)

**Claim 1: performance.**
1. ✗ "QGD-Δ provides a quantum advantage for molecular energy ordering."
2. ✗ "QGD-Δ outperforms classical methods." It is beaten by WL, fingerprint and GB.
3. ✗ "QGD-Δ outperforms the classical certification baseline." Draw-dependent: 5/20 under the original criterion.
4. ✓ "In the frozen evaluation, QGD-Δ increased the certification count from 287 to 352 relative to the original
   baseline certifier (+65, 95 % CI 39–92, conditional on one training draw and one calibration split)."
5. ✓ (mandatory companion) "Across 20 training draws under the original selection criterion the count averaged
   257.5 ± 40.3, below the baseline. The increase was not attributable to a demonstrated quantum-specific advantage."

**Claim 2: attribution.**
1. ✗ "Quantum correlations drive the improvement."
2. ✗ "The improvement is proven to be classical."
3. ✓ "The matched mean-field approximation of the same Hamiltonian certified a statistically indistinguishable number
   of pairs (358 vs 352; over 20 draws Q − MF = −17.8 [−50.4, 15.0]). Equivalence within ±15 certificates was not
   established. No quantum-attributable gain was detected."

**Claim 3: robustness.**
1. ✗ "QGD-Δ robustly improves certification."
2. ✗ "With decision-aligned selection, QGD-Δ robustly improves certification thanks to its quantum features."
3. ✓ "With decision-aligned hyper-parameter selection, a non-quantum change to the training protocol that also helps
   classical dynamics features, QGD-Δ exceeded the baseline in 20 of 20 draws (382.9 ± 25.8) on the fixed CAL/TEST split."

**Claim 4: reliability.**
1. ✗ "QGD-Δ produces no incorrect certificates."
2. ✗ "QGD-Δ is more reliable than the baseline (0 vs 2 wrong)."
3. ✓ "All models satisfied the learner-independent conformal validity guarantee in expectation. On the frozen draw
   QGD-Δ issued 0 incorrect certificates (baseline 2), a difference without inferential weight. Over redraws it
   issued 0–5."

**Claim 5: operational relevance.**
1. ✗ "QGD-Δ is ready for near-term quantum hardware."
2. ✗ "QGD-Δ remains useful under realistic measurement budgets."
3. ✓ "When the representation was estimated from 1,000 shots per time point, certification fell below the baseline
   (242.9 ± 26.0 when trained on shot features; 19.1 ± 7.8 when an exact-trained model was deployed on shot features). All
   results are classical simulations of ≤ 9 qubits (QM9)."

(Additional) **Claim 6: novelty.**
1. ✗ "First quantum Δ-learning method."
2. ✗ "A novel quantum graph representation for chemistry."
3. ✓ "Within the literature searched, we did not identify a study that evaluates a quantum graph-dynamics Δ-learning
   representation at the level of conformally certified isomer-ordering decisions against the same-Hamiltonian
   mean-field limit, strong classical learners, multiple training draws and finite-shot estimation together."
