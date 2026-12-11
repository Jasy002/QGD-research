**Quantum Graph-Dynamics Δ-Learning for Certified Isomer Energy Ranking: A Matched-Control Empirical Evaluation**

[Author Name(s)]
[Affiliation(s)]
Corresponding author: [e-mail address]

<!-- ABSTRACT START -->
In hybrid quantum–classical screening, expensive high-accuracy calculations are needed only for molecules whose energies could change a downstream ranking decision. Deciding which of two isomers is lower in energy is one such decision: a low-cost method can settle the order when the uncertainty in its predicted energy difference is small enough, and only unresolved pairs need an expensive reference. Whether quantum machine learning (QML) can make this selective escalation more efficient, and whether any gain comes from the quantum component itself, remains an open empirical question.

We examined whether a QML representation increases the number of isomer orderings that can be certified relative to G4(MP2) without escalation, and whether any increase is attributable specifically to its quantum component. The method, QGD-Δ, derives features from simulated interacting quantum dynamics on the molecular graph, with one qubit per heavy atom, and uses them in a Δ-model that predicts the GFN2-xTB error relative to G4(MP2) for each isomer pair. These predictions enter an unchanged, frozen classical certification-graph procedure (B0), which calibrates simultaneous bounds over formula-level graphs by split conformal calibration and certifies a pair only when its predicted gap exceeds its bound. The protocol and decision rule were pre-registered. QGD-Δ was compared with B0, with a classical mean-field version of the same dynamics, and with established classical learners.

Evaluation used the frozen QM9 test split of 181 formula graphs and 1,534 isomer pairs. Primary results were obtained in noiseless classical simulation, and finite-shot sampling was examined separately. All simulations involved at most 14 qubits; no quantum hardware was used.

B0 certified 287 pairs with 2 wrong certificates, whereas QGD-Δ certified 352 pairs with none, an increase of 65 certificates (95% CI [39, 92]; Holm-adjusted p = 0.0005). This improvement is relative to B0 only. The matched classical mean-field model certified 358 pairs; the difference for QGD-Δ was −6 (p = 0.62), so no gain attributable to the quantum component was detected. A Weisfeiler–Lehman graph kernel, a fingerprint kernel and gradient boosting certified 523, 505 and 615 pairs, respectively. A kernel audit found no evidence that the QGD-Δ kernel was better aligned with the target than its classical controls, and QGD-Δ predictions correlated at 0.85 with those of the mean-field model.

With 1,000 shots per time point, QGD-Δ certified 246 pairs, fewer than B0. On a small external set, QGD-Δ produced 3 certificates against 4 for B0, which is insufficient for a firm statistical conclusion. Correctness is defined relative to G4(MP2), and the findings are confined to the tested QM9 chemistry.

QGD-Δ improved certification relative to B0 under noiseless simulation, but the matched classical control showed no significant disadvantage relative to QGD-Δ, and stronger classical baselines certified substantially more pairs. The study therefore does not establish a quantum-specific performance advantage. It provides a matched-control evaluation that separates gains over a fixed baseline from gains attributable to a quantum component, a distinction relevant to assessing QML proposals for resource allocation in computational chemistry.
<!-- ABSTRACT END -->

**Keywords:** Quantum machine learning; Isomer energy ranking; Conformal certification; Matched classical control; Δ-learning
