# STAGE 3 — High-novelty research question and solution discovery

**Scope.** This stage looks for at most one or two research questions that could be *added* to the frozen QGD-Δ
paper. It changes nothing in the paper, reruns nothing from Stage 1 or Stage 2, and starts no new experiment. Every
number quoted from earlier stages is a recorded value, with its source file named.

**Companion files**
* `STAGE3_LITERATURE_AUDIT.md`: the search record and the coded prior-art table.
* `scripts/s3_literature.py`, `scripts/s3_literature_supp.py` and `results/s3_literature*.json`: every query, hit count
  and retrieved record.
* `RequestProject/QGDStage3Selection.lean`: the gate rule of §4/§16 and the recorded gate outcomes. The kernel checks
  that the rule applied to those outcomes gives "NO EXTENSION". It checks the bookkeeping only, not the judgements.

---

## 1. Executive summary

**Decision: NO EXTENSION — KEEP THE EXISTING PAPER UNCHANGED.**

* **Candidates.** Twelve genuinely different candidate questions were generated (§3) and each was put through the
  novelty, strength, quantum-specificity, falsifiability, feasibility and minimal-change gates. **None passes all of
  them.**
* **Best-ranked candidate, C1 (feasible and compatible).** *Decision-aware finite-shot measurement with shot-matched
  conformal certification.* It follows directly from the limitation Stage 2 found: QGD-Δ collapses to 19.1 ± 7.8
  certificates at 1,000 shots, with 15.2 % wrong certificates. It fails two gates:
  * **Novelty.** Task-sensitive shot allocation for quantum kernels (arXiv 2605.14672, 2606.28833), finite-shot budget
    theory (2608.24891) and quantum conformal prediction under shot randomness (2304.03398, 2511.18225) already cover
    most of it.
  * **Usefulness.** Even complete success can at best restore the *noiseless* QGD-Δ pipeline. That pipeline is already
    matched or beaten by classical controls that need no measurements at all: mean-field 358, C11⊕MF 418.8,
    C11⊕U0 457.4, gradient boosting 615.
* **Most important candidate, C2 (scientifically strongest).** *Decision-certified stopping of quantum
  energy-difference estimation for referred pairs.* It is the one closest to the original research question ("stop
  the quantum computation once the relevant ranking is sufficiently resolved"). It is quantum-specific and falsifiable.
  It fails as an *extension*, however:
  * it is not a QML question;
  * the frozen paper has no quantum-computed reference tier;
  * testing it would mean replacing the G4(MP2) escalation target with active-space quantum-algorithm energies.

  It is recommended as a **separate follow-up study**, not as an addition to this paper.
* **Why the answer is structural, not a lack of ideas.** Stage 2 found no measurable quantum-specific contribution of
  the QGD representation: interaction contrasts were negative, and the mean-field contrast was centred near zero. Any
  new question about *what the quantum features add* is built on a component whose added value has already tested at
  zero. Any question where the quantum part *does* matter (C2, C5, C6) needs a different quantum object: a quantum
  estimator of energies, or quantum data. That falls outside a minimal change to this paper.

---

## 2. Prior-art findings (summary; full coding in `STAGE3_LITERATURE_AUDIT.md`)

Searches covered all 17 required areas (A–Q) plus six candidate-specific adversarial groups (X1–X6). The sources were
arXiv and OpenAlex, with Crossref where the OpenAlex budget ran out: 144 distinct queries and 2,610 unique retrieved
records. Screening was done on titles for every record and on abstracts for the close ones. **No full text was read.
Google Scholar, Scopus, Web of Science and patent databases were not accessible.** A missing hit is weak evidence of
absence.

Findings that matter for this stage:

| Area | Key finding (IDs as retrieved) | Consequence |
|---|---|---|
| A Quantum Δ-learning | Quantum-kernel Δ-learning of a semiempirical method is published (J. Chem. Phys. 2026, DOI 10.1063/5.0336022, already in Stage 2). Classical Δ-ML is the established paradigm (10.1021/acs.jctc.5b00099; 2410.11391) | "Quantum Δ-learning" is not a gap |
| B Quantum residual learning | Hybrid residual QNNs exist in many domains (2012.07772, 2511.20922, 2604.15626). Note: "QML corrects force fields" (2203.15525) and "FCHL … quantum machine learning" (1909.01946) use *QML* in the older chemistry sense of classical ML on quantum-chemistry data | A search-term confound. No quantum model-discrepancy work for electronic-structure errors beyond A |
| D Quantum graph dynamics | Quantum evolution kernels (Stage 2 S2/S3). **New:** 2608.17750, *Expressive power of the transverse-field Ising model for graph learning* (QDAGer), which feeds quantum-dynamical time-series features into a **graph-pair** Transformer | The QGD representation family is crowded. Related-work obligation for the frozen paper, with no change to its claims |
| E Complementarity / dequantization | Classical surrogates of QML models (2206.11740, 2506.09425, 2604.25631); tensor-network and random-Fourier-feature dequantization (2307.06937, 2309.11647, 2505.15902); the input-cost argument (2608.08433); benchmarking practice ("Better than classical?", 2403.07059) | Tests of "quantum information beyond classical" have established tools. Stage 2 already ran the matched-control version |
| F Quantum feature augmentation | Quantum reservoir computing for molecules (2412.06758, 2609.11071); hybrid quantum–classical kernels (Stage 2 E2) | Not a gap |
| G Decision-aware QML | No decision-focused quantum-learning paper for molecular ranking was retrieved. Conformal training/selection is established (Stage 2 E1-a) | The question is not quantum-specific (see C11) |
| H QML + conformal | Quantum conformal prediction under shot randomness (2304.03398); adaptive conformal prediction for drifting QPU noise (2511.18225); multi-output quantum conformal methods (2501.10414); anytime-valid auditing of finite-shot QML claims (2609.02781); calibration- and noise-aware attribution audit of QML (2608.18155) | QML uncertainty under shots is an active area. It removes most of C1's novelty |
| X1 Shot budgets | **Task-sensitive (non-uniform) shot allocation** for quantum-kernel classification (AQKA, 2605.14672) and GP regression (2606.28833); budget split between samples and shots with guarantees (2608.24891); "reliable classification, not precise kernel evaluation" (2210.06971); shot-count estimation for kernels (2407.15776) | **C1's core idea, allocating measurements by downstream decision sensitivity, is published for kernel entries.** What remains is per-input feature measurement and conformal pair certification |
| I/J/P Selective and multi-fidelity computation | Multi-fidelity ML and Bayesian optimisation for chemistry are mature (10.1088/2632-2153/ad2cef; 2407.17087; 10.1038/s43588-025-00833-6; 2409.07190); pool-based active learning for virtual screening (10.1039/d0sc06805e) | Selective escalation is established classically. The frozen paper's contribution is its certification layer, not selectivity itself |
| K Isomer ranking | Classical conformer and isomer energy assessment (10.1002/qua.26381). **Isomer splittings on quantum hardware:** benzyne ortho/meta/para (2103.06876); cyclic-ozone stability (2408.13244) | Quantum computation of isomer orderings exists. No coupling to ML triage or certified stopping was retrieved |
| X2 Quantum energy differences and stopping | Energy differences by robust phase estimation (2007.08697) and by quantum phase-*difference* estimation (2307.09825). **Best-arm identification to cut measurement cost** in adaptive VQE generator selection (2509.14917). Sequential quantum hypothesis testing (2104.14706, 2605.04915). Anytime-valid stopping rules in ML (2512.13123). Classical ranking & selection / OCBA (2209.11809), including budget allocation for virtual screening (2408.09537) | The building blocks of C2 exist separately. No retrieved study combines certified ML triage with anytime-valid per-pair stopping of quantum energy-difference estimation |
| L Excited states / conical intersections | Conical intersections on quantum hardware (2410.18910, 2402.12708, 2401.15565); SA-OO-VQE and non-adiabatic couplings (2009.11417, 2109.04576); QML for excited states from ground-state wavefunctions (2002.12925, 2412.09423) | Active area, partly done. Incompatible with the frozen ground-state task |
| M Barriers | Quantum-kernel Δ-learning of PM7 barrier heights (J. Chem. Phys. 2026, above); classical ML correction of semiempirical barriers (2208.02289) | Certified barrier ordering with quantum kernels is only a small step from published work |
| N/O Shift and low data | Conformal prediction under covariate shift for molecules (2310.12033, from Stage 2); QML few-data generalisation theory (10.1038/s41467-022-32550-3); low-data QRC claims (2412.06758) | Stage 2 E6 already rejected the low-data quantum benefit |
| Q Drug-discovery bottlenecks | Resource estimates for cytochrome P450 on classical vs quantum computers (2202.01244); multireference diagnostics learned by ML (2205.02879); quantum pipelines for real drug problems (10.1038/s41598-024-67897-8; 2402.08210; covalent inhibitors 10.1021/acs.jpclett.5c01680) | The defensible quantum role in drug discovery is **strongly correlated electronic structure used as an escalation oracle**, not QML on classical molecular graphs |

---

## 3. Candidate research-question table

**Recorded Stage-1/2 facts used below.** These come from `analysis/STAGE2/STAGE2_RESULTS.md` and `STAGE2_DECISION.md`:
* **Frozen draw:** QGD-Δ 352 / 0 wrong; classical framework 287 / 2.
* **20 draws:** MSE arm 257.5 ± 40.3; PD-CV arm 382.9 ± 25.8.
* **Mean-field contrast P5:** −17.8 [−50.4, 15.0], with paired SD 65–76.
* **Classical controls:** C11⊕MF 418.8; C11⊕U0 457.4; gradient boosting 615.
* **Finite shots:** 19.1 ± 7.8 at 1,000 shots, 39.9 at 10,000 and 131 at 100,000.

| # | Exact research question | Scientific importance | Closest prior work | Exact overlap | Remaining gap | Proposed QML/quantum solution | Why quantum may matter | Strongest classical control | Falsifiable hypothesis | Failure condition | Utility | Feasibility | Compatibility | Prior-art risk |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **C1** | Under a finite measurement budget, can decision-aware per-molecule shot allocation plus shot-matched conformal calibration restore *valid and efficient* certification of QGD-Δ orderings? | Medium. Finite-shot deployment is the practical bottleneck of any QML feature map | AQKA 2605.14672; 2606.28833; 2608.24891; 2304.03398; 2511.18225; 2210.06971 | Allocating shots by downstream-task sensitivity; conformal validity under shot randomness | Per-*input* feature measurement (not kernel entries); graph-level pair certification | Two-stage adaptive shots to molecules in the undecided band; calibration uses the identical policy | Shot noise is intrinsic to reading quantum features | A noise twin: mean-field features plus matched Gaussian noise under the same policy; also free (noiseless) MF/C11 | At equal total shots, adaptive ≥ 2× the uniform-allocation certificates at coverage ≥ 0.95 | Gain < 2×, coverage < 0.95, or gain identical on the noise twin | **Low**: the ceiling is the noiseless pipeline (≤ ~383), below free classical controls | High (exact simulator exists) | High | **High** |
| **C2** | For pairs the certifier refers, how much quantum computation does the *ordering decision* actually need, and can per-pair quantum energy-difference estimation be stopped with an anytime-valid error guarantee? | **High.** It turns "chemical accuracy for every molecule" into "only the resolution the decision needs", which is the original research question | 2007.08697; 2307.09825; 2509.14917; 2103.06876; ranking & selection | Energy-gap estimation on quantum computers; best-arm identification for measurement cost | Coupling to *certified ML triage*; per-molecule allocation with pair-level anytime-valid guarantees; a stated bias bound for the quantum method | Anytime-valid confidence sequences on per-molecule quantum energy estimators; decision-relevance scheduling; stop when every decision-relevant pair is resolved or shown unresolvable at the method's bias tolerance | The resource saved is quantum. Phase estimation has a 1/ε cost law with no classical Monte Carlo analogue (1/ε²) | The same policy on a classical stochastic oracle (e.g. QMC-like 1/√n errors); uniform chemical-accuracy allocation | Decision-aware stopping needs ≤ 50 % of the uniform-precision budget at family-wise error ≤ α, and the saving follows the predicted gap law | Saving < 50 %, error > α, or the bias bound leaves most pairs unresolvable | High (in the fault-tolerant setting) | **Proxy only** (small active spaces, emulated estimators) | **Low**: needs a new reference tier and target | Medium |
| C3 | Can multireference diagnostics route referred pairs to a quantum (or multireference) oracle only when single-reference references are untrustworthy? | Medium in general; low for QM9 | 2205.02879; 2202.01244 | ML multireference diagnostics for screening | Certified routing inside an ordering certifier | Diagnostic-gated escalation | Only via the oracle; the routing is classical | T1/D1/%TAE thresholds | Routing flags reference-level ordering failures | No reference-level failures in QM9 | Low within QM9 (mostly single-reference) | Medium | Medium | Medium |
| C4 | Are the QGD features formally equivalent (within ±15 certificates) to a classical mean-field/cumulant surrogate? | Low as novelty; it completes Stage 2 | 2206.11740; 2307.06937; Stage 2 §9 | Classical surrogates of QML models | Only the Stage-2 equivalence margin | TOST with ≥ 72 draws and calibration re-splits | Tests the beyond-mean-field correlations directly | Mean-field and cumulant expansions | Equivalence within ±15 | Q − MF supported | Evidential only | High | High (but it is Stage 2's pre-specified follow-up, not a new RQ) | Low |
| C5 | Can Δ-corrections be learned from measurements (classical shadows) of a cheaply prepared quantum state (*quantum data*) better than from classical inputs? | High in principle | 2002.12925; 2412.09423; 2002.08953; ML error mitigation 2504.07077 | Learning molecular properties from prepared wavefunctions or shadows | A G4-level Δ target and certification | Shadow-based QML Δ-model | Quantum-data learning separations exist only when the input is a quantum state | Classical Δ-ML on HF/xTB descriptors | Shadow-model beats classical Δ-ML at matched data | No gain | High if true | **Infeasible at QM9 scale** (all-orbital states) | Low (replaces the representation and the inputs) | Medium |
| C6 | Can QML certify S0/S1 ordering or near-conical-intersection geometries? | High | 2410.18910; 2402.12708; 2009.11417; 2412.09423 | QC and QML for conical intersections and excited states | Certified ordering near degeneracies | Quantum excited-state estimators plus conformal certification | Strong correlation near degeneracies | Multireference classical methods; classical ML potentials | — | — | High | Low | **Incompatible** (different task) | Partially done |
| C7 | Can quantum-kernel Δ-learning *certify* barrier-height orderings? | Medium | J. Chem. Phys. 2026 (10.1063/5.0336022); 2208.02289 | Same learning target class | Only certification | QGD-Δ on barrier data | No evidence (the Stage-2 attribution is null) | Classical Δ-ML on barriers | Q > MF on barrier certification | Q ≤ MF | Low | Medium | Low (new data and target) | **High** |
| C8 | Does the quantum representation give a low-data advantage? | Low | 2412.06758; 10.1038/s41467-022-32550-3 | Low-data QML claims | None: Stage 2 E6 tested it | — | — | C11, MF | — | Already rejected (E6) | — | — | Repeats Stage 2 | Partially done |
| C9 | Is certification valid under size/scaffold extrapolation (weighted conformal)? | Medium | 2310.12033; weighted conformal prediction | Conformal prediction under covariate shift for molecules | Pairwise graph-level version | Weighted conformal on QGD-Δ | No quantum mechanism identified | The same shift correction on C11/MF | Coverage restored under shift | — | Medium but not quantum | High | High | Medium |
| C10 | Do quantum features carry information complementary to strong classical representations? | Low now | Stage 2 H1/E2; hybrid kernels | Hybrid concatenation or MKL | None: Stage 2 H1 rejected it | — | — | C11⊕MF, C11⊕U0 | — | Already rejected | — | — | Repeats Stage 2 | Partially done |
| C11 | Does training the quantum model on a certificate-aware objective yield a quantum-specific gain? | Low–medium | ConfTr 2110.09192; 2506.06599; Stage 2 PD-CV | Conformal-objective training/selection | Quantum-specific part | Differentiable certificate surrogate | None identified: it is a loss choice | The same objective on MF/C11 | Q gains more than MF | Equal gains | Low | High | High | Partially done |
| C12 | Do QM9 isomer pairs that 1-WL cannot distinguish get resolved by quantum graph dynamics? | Low–medium | 2608.17750; quantum walks for graph isomorphism | Expressivity of Ising dynamics features | Isomer-ordering relevance | Automorphism-sensitive quantum features | Dynamics can separate some 1-WL-equivalent graphs | 2-FWL/3-WL, subgraph GNNs, cycle counts | Q resolves pairs 1-WL fails on | k-WL does the same | **Low**: success gives nothing that classical higher-order WL lacks. The number of such pairs in the test split is unverified | High | High | Medium |

---

## 4. Novelty test and gate outcomes

Classes follow brief §4. The gates are those of §4–§8 and the final rule. `QGDStage3Selection.lean` records exactly
these outcomes.

| # | Novelty class | New question (not Stage 1/2) | Useful if success | Informative if failure | Credible quantum-specific test | Falsifiable | Feasible without hardware | No replacement | **Admissible** |
|---|---|---|---|---|---|---|---|---|---|
| C1 | PARTIALLY DONE | yes | **no** | yes | yes | yes | yes | yes | **no** |
| C2 | STRONGLY RELATED | yes | yes | yes | yes | yes | **no** | **no** | **no** |
| C3 | STRONGLY RELATED | yes | **no** | yes | **no** | yes | yes | yes | **no** |
| C4 | METHOD-RELATED, DIFFERENT PROBLEM | **no** | **no** | yes | yes | yes | yes | yes | **no** |
| C5 | STRONGLY RELATED | yes | yes | yes | yes | yes | **no** | **no** | **no** |
| C6 | PARTIALLY DONE | yes | yes | yes | yes | yes | **no** | **no** | **no** |
| C7 | PARTIALLY DONE | yes | **no** | yes | **no** | yes | yes | **no** | **no** |
| C8 | PARTIALLY DONE | **no** | **no** | yes | yes | yes | yes | yes | **no** |
| C9 | STRONGLY RELATED | yes | yes | yes | **no** | yes | yes | yes | **no** |
| C10 | PARTIALLY DONE | **no** | **no** | yes | yes | yes | yes | yes | **no** |
| C11 | PARTIALLY DONE | yes | yes | yes | **no** | yes | yes | yes | **no** |
| C12 | STRONGLY RELATED | yes | **no** | yes | yes | yes | yes | yes | **no** |

For no candidate did the search come back as NO CLOSE PRIOR ART IDENTIFIED.

---

## 5. Rejected candidates and reasons (strength test §5 and quantum-specific test §6)

* **C3, multireference routing.**
  * *If successful:* a useful escalation router in general, but QM9 is overwhelmingly single-reference, so within this
    paper it would route almost nothing.
  * *If unsuccessful:* little is learned.
  * The router is classical, and no quantum-specific test of *QML* exists. **Rejected.**
* **C4, formal equivalence.** This is Stage 2's pre-specified next experiment (TOST, ≥ 72 draws), not a new question,
  and the brief forbids repeating Stage 2. Either outcome is evidential only. **Rejected as an extension.** It remains
  the only addition that would sharpen the paper's *existing* attribution answer (§16).
* **C5, quantum-data Δ-learning.**
  * The quantum motivation is the strongest in principle: the input is a quantum state.
  * Preparing all-orbital states of QM9 molecules is far beyond the 9–14-qubit simulations used.
  * It replaces the representation and the inputs.
  * It is close to published excited-state-from-ground-state QML (2002.12925, 2412.09423). **Rejected (feasibility,
    replacement).**
* **C6, excited states / conical intersections.** Important, but it is a different task, it is partly done on hardware,
  and it cannot be attached to ground-state isomer certification without replacing the paper's scope. **Rejected.**
* **C7, certified barriers.** The learning target class is published (J. Chem. Phys. 2026). It carries over a
  representation that has shown no quantum-specific value. **Rejected.**
* **C8 / C10, low data and complementarity.** Both were tested and rejected in Stage 2 (E6, H1). **Rejected (repeat).**
* **C9, distribution shift.**
  * Useful, but the shift correction applies to any learner.
  * No mechanism makes it quantum-specific.
  * The only credible control (the same correction on MF/C11) would be expected to benefit equally. **Rejected
    (quantum-specific test).**
* **C11, certificate-aware training.** Stage 2 PD-CV already showed that decision-aligned selection helps the
  *pipeline* (382.9 vs 257.5) without producing a supported Q − MF gain: Q − MF was centred near zero in both arms
  (−17.8 / +5.0 certificates, `STAGE2_DECISION.md`). A training-loss version is conformal training
  (2110.09192, 2506.06599) applied to a quantum model. **Rejected (not quantum-specific, partially done).**
* **C12, beyond-1-WL isomers.**
  * The hypothesis is falsifiable.
  * Even success gives no capability that classical higher-order WL or subgraph GNNs lack.
  * Whether the test split contains any affected pairs is **unverified**; counting them would be a new computation and
    was not done. **Rejected (utility).**

---

## 6. Top two research questions (best available; neither reaches GO)

### T1 = C2. Decision-certified stopping of quantum energy-difference estimation (working name DCS-Q)

**RQ.** *For isomer pairs that the certification layer refers, how much quantum computation does the ordering decision
actually require? Can each molecule's quantum energy estimation be stopped as soon as all decision-relevant pairs
involving it are resolved, with a family-wise error guarantee that holds under optional stopping?*

### T2 = C1. Decision-aware finite-shot measurement for certified QML (working name DAMA)

**RQ.** *Under a fixed total measurement budget, can allocating shots only to molecules whose pairs lie near the
certification boundary, with conformal calibration performed under the identical shot policy, restore valid and
efficient certification of QGD-Δ orderings? Is any gain specific to quantum measurement statistics?*

---

## 7. Closest prior work

| | Closest prior work (as retrieved; abstract-level) | What it already does |
|---|---|---|
| T1 | 2007.08697 (energy differences by robust phase estimation); 2307.09825 (quantum phase-difference estimation of gaps); 2509.14917 (best-arm identification to reduce measurements in adaptive VQE); 2103.06876 (benzyne isomer splittings on hardware); 2104.14706 / 2605.04915 (sequential quantum hypothesis testing); anytime-valid stopping (2512.13123); classical ranking & selection | Estimates gaps directly; uses bandit elimination for a *different* decision (operator selection); gives optimal sequential tests for *state discrimination* |
| T2 | 2605.14672 (AQKA: shot allocation weighted by downstream task sensitivity); 2606.28833 (the same for GP regression); 2608.24891 (samples-vs-shots budget with guarantees); 2304.03398 / 2511.18225 (quantum conformal prediction with shot and drift randomness); 2210.06971; 2609.02781 (anytime-valid auditing of finite-shot QML claims); classical active feature-value acquisition (e.g. Crossref 10.2139/ssrn.936445) | Decision-sensitive shot allocation over *kernel entries*; conformal validity with shot randomness; finite-shot claim auditing |

## 8. Exact unresolved gap

* **T1.** No retrieved study couples a *certified ML triage layer*, which decides which molecules need quantum
  refinement, with *anytime-valid, per-molecule stopping* of quantum energy estimation. None allocates quantum
  resource by *decision relevance* (pairs whose resolution changes the downstream ordering, with transitivity used to
  skip implied pairs). None separates the two ways a pair can stay unresolved: stochastic (more shots help) versus
  systematic (the method's bias bound exceeds the gap, so more shots cannot help).
* **T2.** The published allocators act on kernel-matrix entries during training or inference for classification or
  regression. The remaining piece is per-input feature measurement, with a validity argument for graph-level pairwise
  conformal certification when the shot policy is itself data-dependent. That gap is narrow.

## 9. Narrowest defensible novelty claims

* **T1.** "Within the searched literature, no study was identified that simultaneously combines (A) conformal
  certification of pairwise molecular energy orderings from a low-cost Δ-model, (B) anytime-valid sequential stopping of
  quantum energy(-difference) estimation, and (C) per-molecule allocation of the quantum budget by decision relevance,
  under (D) an explicit bound on the quantum method's systematic error."
* **T2.** "Within the searched literature, no study was identified that combines (A) test-time, per-molecule adaptive
  shot allocation for quantum-dynamics features with (B) split-conformal, graph-level simultaneous certification of
  pairwise orderings calibrated under the identical shot policy." Decision-sensitive shot allocation *as such* is
  **not** novel (2605.14672, 2606.28833).

## 10. Proposed solutions: mathematical and architectural outline

### T1 (DCS-Q)

**Setting (from the frozen framework, unchanged).** For each formula graph G, the certifier returns certified pairs
C(G) and referred pairs R(G). Let M_R be the molecules that appear in referred pairs. The downstream decision is a
functional 𝒟 of the ordering: the full order (as in the paper), the minimum-energy isomer, or the top-k.

**Quantum estimator.** For molecule i, after budget n (shots for a sampling estimator, or total evolution time for a
phase-estimation estimator), the estimator returns Ê_i(n), with

  Ê_i(n) − E_i = b_i + ξ_i(n),  |b_i| ≤ β_i  (systematic: active space, ansatz, Trotter),

where ξ_i is the stochastic error:
* **(S) sampling:** sub-Gaussian with variance proxy σ_i²/n;
* **(P) phase estimation:** |ξ_i| ≤ c/n except with probability δ per run, boosted by median-of-means.

The bias bound β_i must itself be calibrated, for example by split-conformal calibration of |Ê − E_ref| on a set of
molecules where an exact reference is available. Without that, no guarantee holds.

**Anytime-valid intervals.** Let w_i(n; α_i) be a time-uniform confidence sequence: P(∃n : |ξ_i(n)| > w_i(n; α_i))
≤ α_i. A normal-mixture boundary for (S) scales as σ_i √(log n / n) up to constants. Set
I_i(n) = [Ê_i(n) ± (β_i + w_i(n; α_i))].

**Pair resolution.** Pair (i, j) is *resolved* at budgets (n_i, n_j) when I_i(n_i) ∩ I_j(n_j) = ∅. It is
*unresolvable at tolerance* when the intervals would still overlap with the stochastic widths set to zero, i.e.
|Ê_i − Ê_j| ≤ β_i + β_j. In that case more shots cannot help, and the pair is reported as needing a better method.

**Guarantee.** Choose α_i with Σ_{i∈M_R} α_i ≤ α − α_β, where α_β is the miscoverage of the bias calibration. Then,
under any adaptive, data-dependent schedule and optional stopping, P(some resolved pair has the wrong order) ≤ α. The
argument: on the event that every confidence sequence and every bias bound holds, every interval contains its true
energy, so disjoint intervals imply the correct order. The union bound runs over *molecules*, not pairs, which is why
allocation is per molecule.

**Decision relevance and scheduling.**
* A molecule is *active* while some unresolved pair involving it can still change 𝒟.
* Pairs whose order follows by transitivity from resolved intervals are skipped automatically, because interval
  disjointness is transitive.
* Each round gives a batch to the active molecule with the largest (expected number of decision-relevant pairs
  resolved) / (cost). This is an LUCB-style best-arm rule.
* The process stops when 𝒟 is fully resolved, or every remaining pair is unresolvable at tolerance, or the budget runs
  out.

**Predicted cost (a pre-registrable, falsifiable law).** Let g_i be the smallest decision-relevant gap of molecule i
(from the frozen paper's G4(MP2) gaps of referred pairs). Up to log-log terms:
* (S): E[N_i] ≈ 2σ_i² log(|M_R|/α) / (g_i − β_i − β_j)²₊;
* (P): E[N_i] ∝ log(|M_R|/α) / (g_i − β_i − β_j)₊.

The uniform-precision baseline targets chemical accuracy ε₀ = 1 kcal/mol for everyone, so N₀ ∝ 1/ε₀² (S) or 1/ε₀ (P).
The predicted savings ratio is Σ_i E[N_i] / (|M_R| N₀). Two consequences are predicted *before* any run:
1. Decision-aware stopping saves on large-gap pairs.
2. For pairs with g < ε₀, *uniform chemical accuracy certifies nothing*. The decision-aware rule exposes these pairs,
   and they need finer resolution. So "chemical accuracy for every molecule" is simultaneously wasteful and
   insufficient.

### T2 (DAMA)

* **Features.** φ_k(x) = ⟨O_k(t_k)⟩ from the QGD dynamics; φ̂_k(x; s) from s shots, with Var = v_k(x)/s
  (multinomial).
* **Policy π (fixed on the training split).** Every molecule gets s₀ shots. The Δ-model gives preliminary pair margins
  m_e = |Δ̂_e| − q̃, where q̃ is a *pilot* threshold from training cross-validation, not the calibration quantile. Molecules
  in pairs with |m_e| < τ get s₁ more shots. The expected total is B = s₀|M| + s₁ E|band|.
* **Calibration.** The identical π is applied, with independent shot randomness, to every calibration graph and every
  test graph. Because π is a fixed, graph-wise function of each graph's own data, (features, scores) stay exchangeable
  across calibration and test graphs. The split-conformal graph-level coverage ≥ 1 − α of the frozen certifier
  therefore carries over unchanged. Using the calibration quantile inside π would break this, hence the pilot q̃.
* **Readout robustness.** Standardise by the *shot-noise-inflated* training variance (training features also measured
  under π). This addresses the Stage-2 mechanism, where division by tiny training SDs amplified shot noise.

---

## 11. Classical and quantum controls

| | T1 (DCS-Q) | T2 (DAMA) |
|---|---|---|
| Main comparator | Uniform chemical-accuracy allocation at matched family-wise error | Uniform shot allocation at the same total budget B |
| Quantum-specific control | The same decision-aware rule on a **classical stochastic oracle** with a 1/√n law (QMC-like). The difference in savings between (P) phase estimation and the classical oracle is the quantum-specific quantity | **Noise twin:** mean-field features plus Gaussian noise with the per-feature variance v_k(x)/s under the same policy. A gain equal on the twin means the method is generic, not quantum-specific |
| Capacity-matched controls | Not applicable (no learned quantum model) | Mean-field and C11 (noiseless and free), C11⊕U0, at the same kernel family and hyperparameter search |
| Ablations | Bias bound off (β = 0), which must be shown to break the guarantee; no transitivity skipping; Bonferroni over pairs vs over molecules | No standardisation fix; no pilot threshold (calibration-quantile policy, which must be shown invalid); s₁ = 0 |
| Statistics | Savings ratio with a bootstrap CI over formula graphs; realised error vs α; pre-registered predicted-vs-realised cost law | Paired draw-level contrasts (the Stage-2 protocol: Holm, ±15-certificate margin), coverage-matched |

## 12. Falsification experiments (specified, not run)

**T1**
* **H1.** At family-wise error ≤ α = 0.05, the decision-aware rule resolves 𝒟 using ≤ 50 % of the uniform
  chemical-accuracy budget (S), and the realised per-molecule cost follows the predicted gap law (slope −2 in log–log
  for S, −1 for P).
* **H0.** The saving is < 50 %, or the realised error is > α, or the cost is not explained by the gap law.
* **Falsified if** the upper 95 % CI of the saving ratio is > 0.5, or the realised wrong-order rate is > α with CI
  excluding α.
* **Success criterion:** saving ≤ 0.5 with the error controlled, and the (P) − classical-oracle saving difference in
  the predicted direction.
* **If H1 fails:** either near-degenerate referred pairs dominate the cost (quantified), or the bias bound makes most
  pairs unresolvable. Both are scientifically meaningful statements about *when quantum refinement cannot settle
  screening decisions*.
* **Proxy testbed** (it changes the target, hence it is not an extension): small active-space models of referred
  isomers, with exact diagonalisation emulating ideal (S) and (P) estimators.

**T2**
* **H1.** At equal B = |M| × 1,000 shots, DAMA certifies ≥ 2× the uniform-allocation count at graph coverage ≥ 0.95,
  and the gain over its noise twin is ≥ 15 certificates.
* **H0.** The gain is < 2×, or coverage < 0.95, or twin gain ≈ DAMA gain.
* **Falsified if** any of these holds on the pre-registered draws.
* **If H1 fails:** the measurement cost of certified QML is quantified (the shots needed per certificate), which is
  itself a deployable negative result.

## 13. Expected scientific utility

* **T1.** If it succeeds, quantum computation is budgeted by *decision need* instead of uniform chemical accuracy,
  with a guarantee. If it fails, we learn which screening decisions no amount of quantum sampling can settle at a
  given method bias. **Both outcomes matter.** The utility is realised only when a quantum reference tier exists.
* **T2.** If it succeeds, the certification of *this* QML pipeline becomes valid and cheaper under shots. Its ceiling
  is still below free classical features. If it fails, we get a quantified shot cost per certificate. **The success
  side is weak** (§1), and that is why T2 is not selected.

## 14. Exact changes required to the existing paper

Because the decision is NO EXTENSION: **none.**

* **UNCHANGED:** the QGD-Δ work, all validated results, the certification framework and the submitted abstract.
* **ADDED:** nothing to the paper. Optionally, the manuscript's related-work section (not the abstract) could cite the
  newly retrieved close work on the representation family (2608.17750) and on finite-shot QML uncertainty
  (2304.03398, 2605.14672). This is a citation obligation, not a methodological change.
* **REPLACED:** nothing.

If the author overrides the decision:
* *T2 as an appendix:* add the DAMA policy, shot-matched calibration and noise-twin control, following the preferred
  chain "QGD-Δ → finite-shot limitation (Stage 2 E5) → DAMA → noise-twin validation → unchanged certifier".
* *T1:* write it as a separate paper. Attaching it would require a new reference tier, a new target and hardware- or
  emulation-based estimators, which amounts to replacing the paper's escalation stage.

## 15. Hostile-reviewer objections

**T1 (DCS-Q)**
1. *"This is ranking & selection / best-arm identification with a quantum oracle. The statistics are not new."*
   Correct for the ingredients (2509.14917 already uses best-arm identification for quantum measurement cost). The
   claim is limited to the combination in §9 and to the gap-law predictions.
2. *"Nothing here needs QML; it does not belong in a QML paper."* Agreed. This is why it is not an extension.
3. *"The bias bound β is the whole game. Active-space errors exceed isomer gaps."* A real risk, and it is exactly the
   failure outcome in §12. Without a calibrated β the guarantee is void.
4. *"No hardware; emulated estimators prove little."* The proxy tests the policy and the cost law, not device
   performance. It must be stated as such.
5. *"A classical stochastic oracle gets the same savings."* For sampling estimators, yes, by design. Only the (P) cost
   law is quantum-specific.

**T2 (DAMA)**
1. *"AQKA already allocates shots by downstream sensitivity."* Yes. The novelty is narrowed to per-input feature
   measurement plus pairwise conformal certification.
2. *"Why measure quantum features at all when mean-field features are free and at least as good?"* This objection
   cannot be answered with the Stage-2 evidence. It is the decisive reason T2 fails the utility gate.
3. *"At 9–14 qubits the features are classically simulable, so shot costs are self-inflicted."* True. The method
   matters only where exact simulation is impossible, and there it cannot be validated against a noiseless reference.
4. *"Adaptive policies break exchangeability."* Only if the policy uses calibration information. The pilot-threshold
   design (§10) avoids this, but the design must be proven valid before use.

## 16. Final GO / NO-GO decision

# **NO EXTENSION — KEEP THE EXISTING PAPER UNCHANGED.**

**Reasons**
* Every candidate fails at least one gate (§4; `QGDStage3Selection.lean`, `stage3_decision_observed`).
* The feasible, compatible candidates (C1, C4, C8–C12) are partly done, repeat Stage 2, are not quantum-specific, or
  are weakly useful.
* The quantum-specific, useful candidates (C2, C5, C6) require a quantum object absent from the frozen paper (a quantum
  energy estimator or quantum data), so they would replace rather than extend it.

**Recommendations outside this paper**
1. **C2 (DCS-Q)** is the strongest scientifically defensible problem found, and the closest to the original research
   question. It deserves a separate, pre-registered follow-up study with a calibrated bias bound and a proxy
   active-space testbed.
2. If the author wants the *existing* attribution answer sharpened (status D vs E), the only admissible action is the
   Stage-2 pre-specified equivalence experiment. It is a completion of Stage 2, not a novelty extension.

No new experiments were started in this stage. No result is claimed beyond the recorded Stage-1/2 values and the
literature records in `results/`.
