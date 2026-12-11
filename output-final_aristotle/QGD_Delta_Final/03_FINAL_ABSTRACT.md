> **SUPERSEDED.** This folder holds an earlier version of the paper package. It still contains wording that was later
> corrected (isomer definition, finite-shot calibration features and exchangeability, X1 heavy-atom range, "regenerates
> every number"). The current manuscript is `QGD_Delta_Manuscript/01_FINAL_MANUSCRIPT.md`; see
> `FINAL_TRACEABILITY_REPAIR_REPORT.md` at the project root.

# 03 — Final abstract and submission-history record

## 1. Status of the submitted title and abstract (correction item 1)

The exact text of the abstract as submitted to the conference (ICSTS-2026) is **not stored anywhere in the project**,
and the authors have not (yet) supplied it. What can be established from the repository:

| Item | Evidence | Status |
|---|---|---|
| Closest stored draft | `analysis/QML/ICSTS2026_QML_ABSTRACT.md` (reproduced verbatim in §2; SHA-256 below) | available, **not verified as the submitted text** |
| Title wording | the draft says "…Certified Isomer Energy **Ranking**…"; the frozen scientific record says "…Certified Isomer Energy **Ordering**…" | unresolved; the manuscript uses "Ordering" as the working title |
| Two phrases attributed to the submitted text by the earlier audit | "molecular-pair representations" and a mean-field model "using the same dynamics" | not present in the stored draft; the submitted text therefore differed from the draft in at least these places |
| Historical p-value | Holm-adjusted p = 0.0005 (draft and frozen record) | preserved as the historical value; explained in the manuscript (§6.10) |
| Historical finite-shot value | 246 certificates at 1,000 shots (draft) | preserved as the historical value; not regenerable (salted hash seed); superseded by setup A (242.9 ± 26.0) |

**Action required by the authors:** paste the exact submitted title and abstract (e.g. from the submission confirmation)
into §2 below, replacing the draft, and keep the correction table in §3. Nothing else in the manuscript depends on the
exact submitted wording.

## 2. Closest stored draft (verbatim; NOT verified as the submitted text)

Source file: `analysis/QML/ICSTS2026_QML_ABSTRACT.md` — SHA-256 `cef71b4369c823ad7c773fd8606677a3a139f7e1cff9553a267c033e3c52dc9c`

> **Quantum Graph-Dynamics Δ-Learning for Certified Isomer Energy Ranking: A Matched-Control Empirical Evaluation**
>
> [Author Name(s)]
> [Affiliation(s)]
> Corresponding author: [e-mail address]
>
> <!-- ABSTRACT START -->
> In hybrid quantum–classical screening, expensive high-accuracy calculations are needed only for molecules whose energies could change a downstream ranking decision. Deciding which of two isomers is lower in energy is one such decision: a low-cost method can settle the order when the uncertainty in its predicted energy difference is small enough, and only unresolved pairs need an expensive reference. Whether quantum machine learning (QML) can make this selective escalation more efficient, and whether any gain comes from the quantum component itself, remains an open empirical question.
>
> We examined whether a QML representation increases the number of isomer orderings that can be certified relative to G4(MP2) without escalation, and whether any increase is attributable specifically to its quantum component. The method, QGD-Δ, derives features from simulated interacting quantum dynamics on the molecular graph, with one qubit per heavy atom, and uses them in a Δ-model that predicts the GFN2-xTB error relative to G4(MP2) for each isomer pair. These predictions enter an unchanged, frozen classical certification-graph procedure (B0), which calibrates simultaneous bounds over formula-level graphs by split conformal calibration and certifies a pair only when its predicted gap exceeds its bound. The protocol and decision rule were pre-registered. QGD-Δ was compared with B0, with a classical mean-field version of the same dynamics, and with established classical learners.
>
> Evaluation used the frozen QM9 test split of 181 formula graphs and 1,534 isomer pairs. Primary results were obtained in noiseless classical simulation, and finite-shot sampling was examined separately. All simulations involved at most 14 qubits; no quantum hardware was used.
>
> B0 certified 287 pairs with 2 wrong certificates, whereas QGD-Δ certified 352 pairs with none, an increase of 65 certificates (95% CI [39, 92]; Holm-adjusted p = 0.0005). This improvement is relative to B0 only. The matched classical mean-field model certified 358 pairs; the difference for QGD-Δ was −6 (p = 0.62), so no gain attributable to the quantum component was detected. A Weisfeiler–Lehman graph kernel, a fingerprint kernel and gradient boosting certified 523, 505 and 615 pairs, respectively. A kernel audit found no evidence that the QGD-Δ kernel was better aligned with the target than its classical controls, and QGD-Δ predictions correlated at 0.85 with those of the mean-field model.
>
> With 1,000 shots per time point, QGD-Δ certified 246 pairs, fewer than B0. On a small external set, QGD-Δ produced 3 certificates against 4 for B0, which is insufficient for a firm statistical conclusion. Correctness is defined relative to G4(MP2), and the findings are confined to the tested QM9 chemistry.
>
> QGD-Δ improved certification relative to B0 under noiseless simulation, but the matched classical control showed no significant disadvantage relative to QGD-Δ, and stronger classical baselines certified substantially more pairs. The study therefore does not establish a quantum-specific performance advantage. It provides a matched-control evaluation that separates gains over a fixed baseline from gains attributable to a quantum component, a distinction relevant to assessing QML proposals for resource allocation in computational chemistry.
> <!-- ABSTRACT END -->
>
> **Keywords:** Quantum machine learning; Isomer energy ranking; Conformal certification; Matched classical control; Δ-learning

## 3. Corrections between the historical abstract and the final manuscript

| Historical wording / value | Final manuscript | Reason |
|---|---|---|
| "The protocol and decision rule were pre-registered." | "The analysis protocol … states that it was written before the runs; the order of writing cannot be independently verified, and the study is not described as formally preregistered." | Repository history is a single squashed commit; no external timestamped registration (correction item 2) |
| "a Δ-model that predicts the GFN2-xTB error … for each isomer pair"; submitted text reportedly "molecular-pair representations" | "Each molecule has its own representation; pair corrections are formed as differences of per-molecule predictions." | The implementation is per-molecule (`qgd.py`, `qml_eval.py`) (correction item 3) |
| "relative to G4(MP2)" | "relative to an electronic G4(MP2) reference" (0 K AE with the scaled ZPE added back) | precise reference definition (correction item 3) |
| "a classical mean-field version of the same dynamics"; reportedly "using the same dynamics" | "a mean-field approximation of the same Hamiltonian" | MF uses a product-state approximation of the dynamics generated by the same Hamiltonian, not the same dynamics (correction item 3) |
| Holm-adjusted p = 0.0005 | exact raw p = 2.2 × 10⁻⁶; Holm-adjusted p = 4.39 × 10⁻⁶; historical value explained as the 10⁴-permutation resolution floor | correction item 4 |
| "With 1,000 shots per time point, QGD-Δ certified 246 pairs" | setup A: 242.9 ± 26.0 (10 seeded runs); setup B separately: 19.15 ± 7.8, 15% incorrect | 246 not regenerable; the two setups are distinct experiments (correction item 5) |
| "All simulations involved at most 14 qubits" | "at most 9 qubits (14 for X1)" | same fact, stated per data set |
| (not in draft) | draw dependence (257.5 ± 40.3; 5/20 above B0), decision-aligned selection (382.9 ± 25.8, pipeline-selection result only), B3LYP/TZP reversal (−24), fingerprint under-coverage (0.906), gradient-boosting data budget (≈ 4.3×) | later evidence and required disclosures (correction item 7) |

No scientific conclusion of the historical abstract is contradicted: the frozen numbers (287/2, 352/0, +65 [39, 92],
358, −6 with p = 0.62, 523, 505, 615, r = 0.85) are reproduced exactly; the final manuscript adds qualifications and
corrects method descriptions.

## 4. Final abstract (identical to §2 of 01_FINAL_MANUSCRIPT.md)

**Quantum Graph-Dynamics Δ-Learning for Certified Isomer Energy Ordering: A Matched-Control Empirical Evaluation**

In hybrid quantum–classical screening, an expensive reference calculation is only needed for molecules whose energies
could change a downstream decision. We study one such decision, the energy ordering of two isomers, and ask whether a
quantum-derived molecular representation lets a fixed certification procedure settle more orderings without the
reference calculation, and whether any gain can be attributed to its quantum component. In QGD-Δ, each molecule is
represented by measurement statistics of simulated interacting dynamics on its heavy-atom graph (one qubit per heavy
atom); a kernel Δ-model trained on these per-molecule features predicts the GFN2-xTB error relative to an electronic
G4(MP2) reference, and pair corrections are formed as differences of per-molecule predictions. The predictions enter an
unchanged split-conformal certification procedure (B0) that bounds all pair residuals of a formula graph simultaneously
and certifies a pair only when its corrected gap exceeds its bound. On a held-out QM9 test split of 181 formula groups
and 1,534 isomer pairs, with all quantum features computed by exact classical simulation and no quantum hardware, B0
certified 287 pairs (2 incorrect) and QGD-Δ 352 (0 incorrect): +65 certificates (95% graph-cluster bootstrap CI [39, 92];
exact sign-flip test, Holm-adjusted p = 4.4 × 10⁻⁶). This gain was not attributable to the quantum component: a
mean-field approximation of the same Hamiltonian certified 358 pairs (difference −6, p = 0.62), the molecule-level
correlation of the two models' predictions was 0.85, and switching the interaction off did not reduce performance.
Classical learners certified more pairs (Weisfeiler–Lehman kernel 523, fingerprint kernel 505, gradient boosting 615);
the fingerprint kernel under-covered on this split and gradient boosting used about 4.3 times more training data. The
frozen result depended on the training draw: over 20 repeated draws QGD-Δ certified 257.5 ± 40.3 pairs under
validation-loss model selection (above B0 in 5 of 20) and 382.9 ± 25.8 under a decision-aligned selection rule that
improved the matched controls similarly. At 1,000 shots per evolution time, certification fell below B0 in two separately
reported settings: 242.9 ± 26.0 when training and deployment both used shot-estimated features, and 19.15 ± 7.8 with a
15% incorrect-certificate rate when an exactly trained model was deployed on shot-estimated features. With B3LYP/TZP as
the low-cost level the gain over B0 reversed (−24). QGD-Δ improved the original certification pipeline in the frozen
evaluation, but the study provides no evidence of a quantum-specific contribution, and classical baselines remain
preferable for this task.

Word count: 399. If a venue imposes a shorter limit, shorten the method description first; do not
remove the attribution, draw-dependence, finite-shot, reversal or baseline caveats.
