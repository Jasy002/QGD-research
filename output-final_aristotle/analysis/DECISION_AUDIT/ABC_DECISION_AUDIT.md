# A vs B vs C — Scientific strategic decision audit

**Status: INFORMATION ONLY.**
* No experiment was run, and no implementation was started.
* The existing paper, its submitted abstract, QGD-Δ, Stage 1 and Stage 2 are unchanged, and no result was discarded.
* The only new artefacts are this report, the prior-art record (`ABC_LITERATURE_AUDIT.md`), and the literature-search
  scripts and their raw outputs (`scripts/`, `results/`).

**Evidence labels used throughout**

| Label | Meaning |
|---|---|
| **[REC]** | A recorded, frozen project result, with the file named |
| **[LIT]** | A literature record. Abstract-level unless stated; ids in `ABC_LITERATURE_AUDIT.md` |
| **[HAND]** | An analytical argument made in this report. Not machine-checked, not tested |
| **[JUDG]** | An audit judgement. Another committee could reasonably disagree |

**Where the A facts come from.**
* `analysis/STAGE1_AUDIT/STAGE1_QGD_DELTA_VALIDATION_REPORT.md` (Stage 1)
* `analysis/STAGE2/STAGE2_RESULTS.md` and `STAGE2_DECISION.md` (Stage 2)
* `analysis/STAGE3/STAGE3_RESEARCH_QUESTION_DISCOVERY.md` (Stage 3)
* `analysis/QML/ICSTS2026_QML_ABSTRACT.md` (the submitted abstract)

**Where the B facts come from.** The repository's own earlier DRQR work: `STAGE2.md`, `STAGE3.md`, `STAGE4.md`,
`THEOREM_MAP.md` and `RequestProject/*.lean`. That work studied the same mechanism in abstract form, and it matters a
lot for B (see Parts 2, 3 and 14).

**How to read this report.** It is adversarial by design. Each option is attacked at its weakest point. It does not
produce an overall ranking or a winner score, as you asked.

---

## 0. Six facts that frame everything below

1. **[REC] The headline QGD-Δ number is a favourable draw.** The submitted abstract reports 352 vs 287 (+65). Under
   the paper's own frozen selection rule, 20 pre-specified training draws give **257.5 ± 40.3**. That is *below* the
   classical framework (287) on average, and above it in only 5 of 20 draws. Only the decision-aligned selection rule
   introduced in Stage 2 (PD-CV) gives a robust gain over B0: 382.9 ± 25.8, above B0 in 20 of 20 draws. This gain is
   not attributable to the quantum component.
2. **[REC] No quantum-specific contribution was detected anywhere** (Stage 2 status E). The interaction contrasts are
   negative. The beyond-mean-field contrast is centred near zero (−17.8 [−50.4, 15.0]) but is not formally
   equivalent.
3. **[REC] Classical learners dominate.** Gradient boosting reaches 615, the WL kernel 523 and the fingerprint kernel
   505; the fingerprint kernel under-covers (0.906). Finite-shot deployment collapses to 19.1 ± 7.8 certificates when
   the model is trained on exact features, and to 242.9 ± 26 when it is trained and deployed on shot features.
4. **[REC/LIT] B is not new territory for this project.** The repository already holds an abstract, Lean-verified
   theory of "decision-relevant refinement under biased estimators" (DRQR):
   * a three-state anytime guarantee;
   * an exact bias-floor converse;
   * a per-candidate cost bound;
   * NP-hardness of planning.

   Earlier stages audited it as a *modest* methods contribution, since the mechanism is LUCB-type elimination
   (`STAGE3.md` §C.5). The literature has since added *Decision Kernels for QEM* (2607.02888) and *Quantum Gambling*
   (2509.14917).
5. **[LIT] For molecular electronic structure, quantum necessity is always conditional on the instance being hard
   classically, and that boundary keeps moving.** In 2026, the FeMoco model was solved to chemical accuracy
   classically by treating the ground state as a *ranking of competing states* (2601.04621). A 77-qubit UCJ hardware
   experiment was reproduced on a laptop (2607.21337). A 2023 Nature Communications review found no general evidence
   of exponential advantage for ground-state chemistry. **Any proof of concept run on classically simulable systems
   cannot, by construction, demonstrate quantum necessity.** This applies to B and to C.
6. **[REC] Only an abstract exists for the QGD-Δ paper (Option A); there is no full manuscript.** The repository also
   holds a separate, nearly complete *classical* certification-graph manuscript (`analysis/MANUSCRIPT/`, about 7,300
   words, final status "minor documentation fixes"), on which QGD-Δ's baseline B0 depends. That paper is outside A, B
   and C as you framed them, but it is a decision-relevant asset (see the Decision Information section).

---

# PART 1 — SCIENTIFIC QUESTION

### A — Existing QGD-Δ paper

1. **Question.** In certified isomer energy ordering (GFN2-xTB → Δ-model → graph-level split-conformal certificate
   relative to G4(MP2)), does a representation built from simulated interacting quantum dynamics on the molecular graph:
   * increase the number of certified orderings over a fixed classical certifier (B0); and
   * do so *because of* its quantum component?
2. **Why it matters.** Selective escalation is valuable only if the triage layer is both efficient and valid. QML is
   often proposed for this kind of triage without matched classical controls.
3. **What existing methods solve.**
   * Classical Δ-learning (established) and quantum-kernel Δ-learning (published 2026).
   * Conformal certification (the B0 framework).
   * Matched-control QML benchmarking practice ("Better than classical?", 2403.07059).
4. **What remains unresolved.** Whether a quantum-dynamics feature map gives anything in a *decision-level*
   (certification) task that classical controls do not.
5. **Why that is important.** It guards against attributing to "quantum" gains that come from feature engineering or
   from hyper-parameter selection.
6. **Meaningful answer.** A pre-registered, multi-draw, coverage-matched attribution result. On the evidence that
   answer is now *negative or inconclusive*: no quantum contribution was detected, and formal equivalence was not
   shown.

### B — Adaptive quantum energy certification

1. **Question.** You have a set of molecular energy-ordering decisions (pairs, minimum-energy isomer, or top-k). Each
   decision is evaluated with a quantum energy (or energy-difference) estimator that has stochastic error and bounded
   systematic bias. Three things are asked:
   * How much quantum computation does the *decision* actually require?
   * Can an anytime-valid sequential rule stop each molecule or pair as soon as the ordering is certified, or as soon
     as it is proven unresolvable at the method's bias floor?
   * How does the saving depend on the gap distribution, the estimator class (sampling ~1/ε² vs phase estimation
     ~1/ε) and the structure of the differential bias?
2. **Why it matters.** Quantum chemistry estimators are expensive. Measurement counts were called "a roadblock" (PRR
   2022), and fault-tolerant runs take hours to days per energy. Chemical accuracy for every molecule is the default
   target, even though decisions depend only on gaps.
3. **What existing methods solve.**
   * Accuracy-targeted adaptive measurement (variance-based shot allocation, adaptive Bayesian QPE).
   * Direct gap estimation (QPDE, robust phase estimation).
   * Certifying an energy to a tolerance (2304.09827).
   * Decision-relevance of quantum estimates under *fixed* allocation (2607.02888).
   * Bandit elimination for a different quantum decision (operator selection, 2509.14917).
   * The full abstract statistics: classical best-arm identification and ranking-and-selection with bias, and the
     repository's own DRQR.
4. **What remains unresolved.**
   * Decision-driven *sequential* stopping of *quantum molecular energy* estimators, with a calibrated systematic-bias
     floor.
   * An empirical and pre-registered cost law separating sampling estimators from phase-estimation estimators.
   * A realistic answer to "how much of the quantum budget is decision-irrelevant?"
5. **Why that is important.** If most of the budget is decision-irrelevant, the practical cost of quantum chemistry
   in screening drops. If it is not (because triage leaves only near-degenerate pairs, or because bias floors dominate),
   that is a structural limit on hybrid quantum screening that no hardware improvement fixes.
6. **Meaningful answer.**
   * A measured saving ratio, with error control at the stated α.
   * Agreement or disagreement with the predicted gap law.
   * The fraction of decisions that are *unresolvable at the bias floor* for realistic active-space estimators.

### C — New quantum-native molecular problem (selected representative: C\*)

After the prior-art audit (Part 2 and `ABC_LITERATURE_AUDIT.md` §3), three candidates were rejected:
* inverted singlet–triplet sign (no quantum necessity);
* Berry-phase conical-intersection detection (its quantum-native decision version is already published, 2304.06070);
* analog non-adiabatic simulation (hardware-bound).

The strongest surviving representative is:

1. **Question (C\*).** *Decision-level quantum necessity in spin-state energetics.* For chemically important
   spin-state *orderings* of transition-metal complexes, three things are asked:
   * which orderings cannot be certified by the best classical methods (DFT ensembles, CCSD(T), CASPT2/NEVPT2, DMRG,
     AFQMC) at a calibrated tolerance;
   * how many orderings become certifiable as classical effort grows;
   * what quantum resources (phase-estimation cost at the required gap resolution) would certify the remainder.
2. **Why it matters.**
   * Spin-state ordering decides reactivity in heme enzymes such as cytochrome P450 (drug metabolism) and in
     metalloenzyme and metallodrug design.
   * DFT is known to be unreliable here.
   * Debates about "quantum advantage in chemistry" are almost always framed around *energies*, whereas chemists use
     *orderings*.
3. **What existing methods solve.**
   * Benchmarks from experimental reference data (SSE17, Chem. Sci. 2024).
   * High-level classical spin-state energetics (CASPT2/CC).
   * ML detection of multireference character.
   * Small-active-space quantum computations (VQE heme, SQD for Co complexes).
   * Classical-hardness reviews for energies (Nat. Commun. 2023).
   * A classical ranking treatment of FeMoco (2601.04621).
4. **What remains unresolved.** A census of classical hardness defined on *decisions* rather than on energies, across
   a benchmark set, with calibrated bias bounds and with the quantum resources needed for the classically undecidable
   remainder.
5. **Why that is important.** It would turn "where might a quantum computer matter for chemistry decisions?" into a
   measurable quantity, and either outcome would be informative.
6. **Meaningful answer.**
   * The fraction of benchmark orderings that remain classically uncertifiable at a stated tolerance and cost.
   * The gap and multireference features that predict this.
   * Resource estimates for the remainder.

   **A quantum method would not be run beyond classical reach**, so quantum *benefit* is estimated, not demonstrated.

---

# PART 2 — PRIOR-ART AUDIT (B and C)

The full coded table is in `ABC_LITERATURE_AUDIT.md`. Summary:

| | Closest prior work | Exact methodological overlap | Exact scientific overlap | What prior work solved | What remains | Distinct? |
|---|---|---|---|---|---|---|
| **B** | (1) the repository's DRQR; (2) Decision Kernels for QEM 2607.02888; (3) Quantum Gambling 2509.14917; (4) GSEE certification 2304.09827; (5) QPDE / robust phase estimation for gaps; (6) adaptive Bayesian QPE; (7) quantum sequential parameter testing 2608.01248; (8) classical best-arm identification with bias | **High.** Elimination and LUCB on intervals widened by a bias bound; confidence sequences; adaptive QPE; sequential tests | **Medium.** 2607.02888 already argues that ranking and top-k decisions need only gaps, under fixed allocation | Abstract certification theory (DRQR, best-arm identification); decision-relevance under fixed allocation; accuracy-adaptive quantum estimation; direct gap estimation | Sequential, decision-driven stopping of *quantum molecular* estimators with a *calibrated bias floor*; the estimator-class cost law; realistic decision-irrelevant fraction | **Distinct only as a combination.** The narrow claim survives; a broad claim does not |
| **C\*** | 2601.04621 (classical FeMoco as ranking of competing states); Nat. Commun. 2023 (evidence on exponential advantage); SSE17; ML multireference diagnostics; VQE/SQD spin-state computations | **Low to medium.** It uses standard classical methods plus a certification layer | **Medium to high.** "Is chemistry classically hard?" is studied extensively for energies; 2601.04621 already reframes one flagship case as ranking | Hardness of energies; one-system ranking; benchmarks | A decision-level hardness census across many complexes with calibrated tolerances | **Distinct as framing and evaluation, not as method.** High risk that a full-text search finds closer work |
| C-b INVEST | ΔDFT, O2BMP2, PPP screening, ADC/EOM benchmarks | — | High | Classical sign prediction at screening scale | Little | **Rejected** (no quantum necessity) |
| C-c CI/Berry phase | 2304.06070; Nat. Chem. 2023 ×2; 2402.12708; 2410.18910 | High | High | **Binary topological decision with a certified sampling cost: already done** | Scale | **Rejected** (essentially solved) |

**Required downgrade [JUDG].** B's broad form, "can quantum energy calculations be stopped adaptively when the
ordering is settled?", is **not** a new problem. The repository's own DRQR plus the best-arm identification and R&S
literature answer it in principle, with "yes, by LUCB-type elimination". B is defensible only in the narrow form:
* quantum estimator classes;
* a calibrated bias floor;
* a pre-registered cost law;
* a realistic chemistry test.

---

# PART 3 — NOVELTY

Scale: none / low / moderate / substantial [JUDG].

| Dimension | A: QGD-Δ | B: adaptive quantum certification | C\*: decision-level quantum necessity |
|---|---|---|---|
| Problem | Low. QML for triage is a standard question | Low to moderate. The decision-vs-accuracy framing exists (2607.02888, DRQR); sequential stopping for *quantum molecular estimators* is not found | Moderate. Hardness defined on *decisions* across a benchmark set was not found; 2601.04621 is close for one system |
| Method | Low. The feature map is close to 2509.09421 and 2608.17750; Δ-learning and conformal prediction are standard | Low. LUCB, elimination, confidence sequences and union bounds | Low. Standard classical electronic-structure methods plus a certification layer |
| Mechanism | None demonstrated (Stage 2: no quantum contribution) | Low to moderate. The estimator-class-dependent cost law and the bias-floor "unresolvable" region are the only mechanistic content | Moderate *if* the census finds structure, e.g. which multireference or gap features predict classical undecidability |
| Application | Moderate. Graph-level certification of isomer ordering with a QML Δ-model | Moderate. Quantum chemistry decisions in screening | Moderate to substantial. Spin-state decisions relevant to P450 and metalloenzymes |
| Evaluation | **Moderate to substantial, the paper's real asset.** Matched mean-field / U = 0 / ND24 controls, 20-draw robustness, coverage-matched contrasts, finite-shot audit | Moderate. A pre-registered cost law, error control under optional stopping, and a sampling-vs-phase-estimation comparison | Moderate. A decision-level census with calibrated tolerances |
| Scientific insight | Moderate *as a negative or attribution result*: a decision-level gain over a fixed baseline can come entirely from classical pipeline choices (PD-CV) | Potentially moderate [HAND]: (i) chemical accuracy is both wasteful (large gaps) and insufficient (gaps below 1 kcal/mol); (ii) the *relative* benefit of decision-aware stopping *shrinks* for Heisenberg-limited estimators (Part 5) | Potentially substantial *if* it yields a reusable map of where decisions, not energies, are classically hard |

**Warning on architecture novelty.** None of the three options derives novelty from a new architecture, and none
should be presented as doing so.

---

# PART 4 — SCIENTIFIC IMPORTANCE

| Question | A | B | C\* |
|---|---|---|---|
| What important problem does it solve? | Whether a specific QML representation helps a decision-level chemistry task, and how to separate gains over a baseline from quantum attribution | How much quantum chemistry computation a screening decision really needs, and when no amount of sampling can settle it | Where, at the level of chemical decisions, classical electronic structure runs out, which is where quantum computation could matter |
| If it remains unsolved? | Little changes for the field. Other matched-control QML benchmarks exist | Quantum chemistry pipelines keep over-computing large-gap decisions and under-resolving near-degenerate ones. The waste is unquantified | The "quantum advantage in chemistry" debate stays framed around energies, which chemists do not directly use |
| Who benefits? | QML benchmarking community; reviewers of QML-for-chemistry claims | Quantum-algorithm designers for chemistry; hybrid screening workflows; uncertainty-quantification researchers | Quantum-computing strategists; computational chemists choosing methods for TM complexes; drug-metabolism modellers (heme/P450) |
| Fundamental or engineering? | Mainly a benchmark or attribution study | **Mainly engineering optimisation**, with one fundamental component: the bias-floor limit on what quantum refinement can decide | **Closer to a fundamental question** ("which decisions are classically hard?"), carried out with largely engineering tools |
| New knowledge if it works? | QGD features act as a fixed nonlinear descriptor of composition and bonding; no quantum effect is detected (already largely known from Stages 1–2) | A measured decision-irrelevant fraction of quantum cost; a validated cost law; a measured unresolvable fraction for realistic bias floors | A decision-level hardness map and its chemical predictors |

---

# PART 5 — QUANTUM NECESSITY (mandatory)

### A
* **Why quantum?** It is not needed. [REC] The quantum part is an exact classical simulation of at most 9 qubits on
  QM9, about 0.036 CPU-s per molecule.
* The classical controls match or beat it: 11 descriptors (353), U = 0 (418, at sub-target coverage) and mean field
  (358).
* No quantum-specific contribution was detected (Stage 2 E).
* **Genuinely quantum share of the contribution: about none.** The contribution is a *methodological* evaluation of a
  quantum-labelled representation.
* *This is exactly the "classical ML with qubits" pattern you want to reject.* A can survive only as an honest
  negative or attribution study.

### B
* **Quantum mechanism.** The resource being saved is quantum, namely circuit repetitions and evolution time. The
  stochastic error law is estimator-specific:
  * sampling estimators (VQE-type, shadows): ε ∝ n^(−1/2);
  * phase-estimation-type estimators: ε ∝ T^(−1), Heisenberg scaling.

  The systematic bias (active space, ansatz, Trotter, device noise or mitigation) has quantum-specific sources.
* **Classical analogue.** The *same decision rule* applies to any stochastic biased estimator: QMC/AFQMC (also 1/√n),
  stochastic CI, or an ML surrogate with an error model. Applied to classical Monte Carlo, it would be an ordinary R&S
  problem.
* **Strongest classical alternative.** AFQMC with correlated sampling for energy *differences* (1703.01545), which
  already cancels much of the noise in differences, plus DLPNO-CCSD(T) for single-reference cases. For the decision
  layer, classical best-arm identification and R&S with bias bounds.
* **Quantum-specific control.** Run the identical decision rule on:
  * (S) a sampling-type quantum estimator;
  * (P) an emulated phase-estimation estimator;
  * (C) a classical stochastic oracle with a 1/√n law and matched bias.

  The quantum-specific quantity is the *difference* in decision-aware savings between (P) and (S/C).
* **Analytical expectation [HAND].** For a pair with decision gap g, uniform target ε₀ and g > ε₀, the
  decision-aware/uniform cost ratio is about:
  * (ε₀/g)² for (S) and (C);
  * ε₀/g for (P).

  Because (ε₀/g)² < ε₀/g whenever g > ε₀, **decision-aware stopping saves *relatively more* for classical-like 1/√n
  estimators than for Heisenberg-limited ones.** In absolute terms (P) remains cheaper. So the decision layer's
  benefit is largest in the sampling (NISQ-like) regime, where bias floors are also largest.
* **What this means.** The quantum-specific part of B is a *quantified interaction* between estimator class and
  decision structure. It is not a quantum advantage of the decision rule.
* **Decisive experiment.** On a fixed set of decisions, with identical α, identical bias bounds and identical
  scheduling, measure the saving ratio for (S), (P) and (C), and test the predicted slopes of −2, −1 and −2 in
  log(cost) vs log(gap).
  * If (P) and (C) behave identically after normalising by their single-estimate cost laws, B has no quantum-specific
    content beyond "the oracle is expensive".
* **Verdict [JUDG].** B is *not* "classical ML with qubits". It is "classical statistics wrapped around a quantum
  oracle". The quantum part is real (the oracle, the cost law, the bias sources), but the *contribution* is not
  quantum-mechanical.

### C\*
* **Quantum mechanism.** Strong static correlation in near-degenerate d-manifolds. For the hardest instances, classical
  wavefunction methods need resources that grow quickly with active-space size (DMRG bond dimension, CI space). Phase
  estimation can in principle reach a gap resolution ε at cost ∝ 1/ε per run, given a state with adequate overlap.
* **Classical analogue / strongest alternative.**
  * DMRG/SHCI with extrapolation;
  * AFQMC;
  * CASPT2/NEVPT2;
  * the "ranking of competing simple states" strategy that solved FeMoco classically (2601.04621).
* **Quantum-specific control.** None can be run beyond classical reach without fault-tolerant hardware. Inside
  classical reach, by definition, a classical method exists.
* **Decisive experiment.** This is the core weakness: **no experiment available to this project can demonstrate
  quantum benefit in C\***.
  * The census can establish where classical methods *fail to certify* at stated cost.
  * Quantum benefit can then only be *estimated* (resource estimates with overlap assumptions).
  * The honest framing makes quantum necessity the *object of measurement*, not an assumed property.
* **Verdict [JUDG].** C\* is quantum-motivated by the nature of the problem (strong correlation). Its quantum
  necessity is *testable as a classical-failure claim* and *not testable as a quantum-success claim* within reach.

---
# PART 6 — FALSIFIABILITY

### A
* **H1.** In a pre-registered, multi-draw, coverage-matched evaluation, QGD-Δ makes a defensible decision-level
  contribution. Concretely:
  * (a) it certifies more orderings than B0 across draws at graph coverage ≥ 0.95; and
  * (b) its quantum component contributes beyond the matched mean-field control.
* **H0.** (a) fails across draws, or (b) Q − MF ≤ 0 or is equivalent to 0 within ±15 certificates.
* **Success criterion.** (a) above B0 in ≥ 90 % of draws, *and* (b) Q − MF supported, with the CI excluding 0.
* **Failure criterion.** (a) fails, or (b) is negative or equivalent.
* **Falsification experiment.** Already run (Stage 2).
  * Part (b) **failed or was inconclusive**: −17.8 [−50.4, 15.0] in the MSE arm and +5 [−23, 33] in the PD arm.
  * Part (a) **failed under the frozen MSE rule** (5 of 20 draws) and **passed under PD-CV** (20 of 20).
  * The only remaining A-relevant falsification test is the pre-specified TOST equivalence experiment for Q − MF
    (≥ 72 draws plus calibration re-splits). It would sharpen status E into D, meaning "no quantum contribution". That
    is a new experiment, and it is not part of "finish unchanged".
* **What A's hypothesis has become.** A is no longer a test of a QML hypothesis. It is a *report of a falsified one*.
  The remaining defensible hypothesis is evaluative: *"a decision-level gain over a fixed baseline can be fully
  explained by classical pipeline choices."* The recorded evidence already supports it.

### B
* **H1.**
  * At family-wise wrong-order probability ≤ α = 0.05 (realised error verified),
  * decision-aware anytime stopping resolves the target decision set using ≤ 50 % of the budget of uniform
    chemical-accuracy allocation,
  * and the per-molecule realised cost follows the predicted gap law (log–log slope −2 for sampling, −1 for phase
    estimation).
* **H0.** The saving is ≥ 50 %, *or* the realised error exceeds α, *or* the gap law does not explain the cost.
* **Success criterion.**
  * Upper 95 % CI of the saving ratio ≤ 0.5.
  * Realised error ≤ α (Clopper–Pearson upper bound).
  * Predicted vs realised slope within a pre-registered tolerance.
* **Failure criterion.** Any of the above fails. **Separately recorded outcome:** the *unresolvable fraction* (pairs
  with gap ≤ bias floor) exceeds a pre-registered level, for example 30 %.
* **Falsification experiment.** Small active-space Hamiltonians for decision sets with known exact (FCI) orderings.
  * Emulated (S) and (P) estimators with injected, calibrated bias.
  * Uniform vs decision-aware allocation, with 100+ independent replications to verify α.
  * A pre-registered gap distribution drawn from a real triage output.
* **Objectivity.** High. The ground truth (FCI ordering) is exact inside the testbed.

### C\*
* **H1.** On a pre-registered benchmark of N transition-metal complexes with reference spin-state data, a
  non-trivial fraction (≥ f₀, for example ≥ 15 %) of spin-state *orderings* cannot be certified by the best
  affordable classical hierarchy at a calibrated tolerance and stated cost. That fraction is predicted by
  pre-registered gap and multireference features (AUC ≥ 0.75).
* **H0.** Classical methods certify ≥ (1 − f₀) of orderings at stated cost, *or* the uncertifiable set is not
  predictable from pre-registered features.
* **Success criterion.** f ≥ f₀ with a CI excluding f₀/2, and predictor AUC ≥ 0.75 on held-out complexes.
* **Failure criterion.** f < f₀, or AUC < 0.6.
* **Falsification experiment.** A classical hierarchy (DFT ensemble → CCSD(T)/DLPNO → CASPT2/NEVPT2 → DMRG-extrapolated)
  on the benchmark.
  * Bias bounds are calibrated against the experimental-derived references (SSE17-type) or the top classical level.
  * The certification layer runs on top.
* **Caveat.** The "quantum" part of H1 is not falsifiable within reach. Only the classical-failure part is.

---

# PART 7 — PRACTICAL UTILITY

| | A | B | C\* |
|---|---|---|---|
| Cost reduced | None beyond what classical controls give at zero quantum cost | Quantum circuit repetitions and evolution time on decision-irrelevant precision. Size unknown: it depends on the gap distribution of referred decisions (see gate G-B1) | Indirect: avoids applying expensive methods, classical or quantum, to decisions that cheaper methods already settle |
| Reliability improved | None over B0's guarantee, which is learner-independent | Anytime-valid error control on *decisions*; explicit "unresolvable at this bias" flags instead of silently wrong orderings | Calibrated statements about which spin-state assignments can be trusted |
| New capability | None | Budgeting quantum chemistry by decision need; a report of which decisions *no* amount of sampling can settle | A decision-level map of classical hardness; a target list for quantum computation |
| Generalises beyond one dataset? | Not shown (QM9 only; B3LYP/TZP reversal; X1 underpowered) | Plausibly, because the decision layer is estimator-agnostic. Needs ≥ 2 decision families and ≥ 2 estimator classes | Plausibly within TM chemistry. Needs ≥ 2 metal or ligand families |
| Would a researcher use it? | Unlikely, since classical baselines are better and cheaper | Yes, *if* quantum chemistry is used in screening and *if* bias bounds can be calibrated. Today that user base is small and mostly simulator-based | Quantum strategists and method developers would use the map. Bench chemists would use the trust labels |
| Scientific utility vs benchmark gain | Benchmark/attribution utility only | Scientific utility if the cost law and the unresolvable fraction are measured. Benchmark-only if it reports "x % fewer shots" on toy systems | Scientific utility (new knowledge about where classical methods fail on decisions) |

---

# PART 8 — GENERALISABILITY

* **A.**
  * The evidence is confined to QM9 (≤ 9 heavy atoms), a G4(MP2) reference and GFN2-xTB, under one random formula split.
  * There is a level-specific reversal at B3LYP/TZP (806 vs 830).
  * External X1 is underpowered (3 vs 4 certificates).
  * **Minimum evidence for generalisation:** a second chemistry domain with ≥ 100 formula graphs, plus a second
    approximate level, under the same matched controls. Both are new experiments outside "finish unchanged".
  * [JUDG] Without them, A's claims are QM9-specific.
* **B.**
  * The decision layer is estimator-agnostic by construction, so it generalises formally.
  * *Empirical* generality must be shown across:
    * (i) decision families (pairwise ordering, minimum-energy isomer, top-k);
    * (ii) estimator classes (sampling vs phase estimation);
    * (iii) bias regimes (small active space vs larger);
    * (iv) simulator vs noisy-device noise (the noise model at least).
  * **Minimum:** 2 decision families × 2 estimator classes × 2 bias regimes on ≥ 2 chemical sets, for example
    isomers and spin states or conformers. Hardware is *not* required for the core claim. Without hardware,
    statements are about idealised estimators.
* **C\*.**
  * Generalisation is risky because TM spin-state chemistry is heterogeneous: metals, oxidation states, ligand field.
  * **Minimum:** a benchmark spanning ≥ 3 metals and ≥ 2 ligand classes, a held-out family for the predictor, and a
    sensitivity analysis on the tolerance.
  * Generalisation to other decision types (redox, protonation, reaction barriers) would be a follow-up, not part of
    this paper.

---

# PART 9 — COMPUTATIONAL FEASIBILITY

No runtime estimates are given without evidence. Categories only.

| | A | B | C\* |
|---|---|---|---|
| Qubits | ≤ 9 (QM9), ≤ 14 (X1). Exact simulation | Proof of concept: small active spaces, about 8–20 qubits (exact or state-vector emulation of (S)/(P) estimators). Realistic: fault-tolerant scale, not runnable | Proof of concept: none. Quantum resources are *estimated* only (logical qubits, T-count by standard resource-estimation tools) |
| Simulation difficulty | Trivial | Low to medium: exact diagonalisation for ground truth; emulating estimator statistics is cheap | **High.** Classical multireference calculations on TM complexes (DMRG/CASPT2/NEVPT2, AFQMC) are expensive and expertise-heavy |
| Hardware requirement | None | None for the core claim. Optional small-device demonstration | None for the census. Fault-tolerant hardware for any demonstration of quantum benefit (not available) |
| Number of experiments | None remaining for "unchanged". 1 large one (TOST, ≥ 72 draws) if attribution is sharpened | 1 core factorial (decision family × estimator × bias regime × allocation policy) with ≥ 100 replications per cell for α verification | 1 census (N complexes × hierarchy levels) plus predictor validation |
| Dataset requirements | Existing frozen QM9 splits | A set of decisions with exact ground truth (small active spaces) and a realistic gap distribution (from the existing triage output or a public set) | Reference spin-state data (SSE17-type, 17 complexes; larger sets would need assembling) |
| Computational cost | Negligible | Low to medium | High to very high |
| Implementation complexity | Low (writing) | Medium. The decision layer theory already exists in Lean (DRQR); needed are the estimator emulators, bias calibration and the scheduler | High. A multireference workflow plus active-space selection, plus the certification layer |
| Reproducibility difficulty | Low (deterministic pipeline; seeds fixed in Stage 2) | Low to medium (stochastic, but seedable and exact ground truth) | High (active-space choices, convergence, method settings) |
| **Development time category** | **LOW** (unchanged) / MEDIUM (if TOST added) | **MEDIUM** (proof of concept) / **HIGH** (full paper) | **HIGH** (proof of concept) / **VERY HIGH** (full paper) |

---

# PART 10 — PUBLICATION STRENGTH

No publication outcome is promised. What each option *could reasonably support if successful* [JUDG]:

| Ingredient for high impact | A | B | C\* |
|---|---|---|---|
| Important problem | Weak to moderate | Moderate | Moderate to strong |
| New scientific insight | Weak (attribution negative) | Moderate *if* cost law and unresolvable fraction are measured | Moderate to strong *if* the census shows structure |
| Generalisable method | No | Yes (estimator-agnostic layer) | Partly (the census protocol) |
| Strong evidence | Moderate for the negative; weak for positive claims | Achievable in an emulated testbed; weaker for realism | Hard: classical references themselves are uncertain |
| Mechanistic understanding | Partial (the PD-CV gain is classical; shot-noise amplification by standardisation) | Yes, analytic cost laws | Possible (multireference/gap predictors) |
| Robust controls | **Yes, its strongest asset** | Achievable ((S)/(P)/(C) oracles, uniform baseline, bias-off ablation) | Partial (no quantum control possible) |
| Practical consequence | Small | Moderate (in the future) | Moderate (method choice; quantum targeting) |

* **A.** Conference-level, or a solid specialist journal as an *honest matched-control negative or attribution
  study*. A full paper must report the 20-draw distribution (257.5 ± 40.3 under the frozen rule) alongside the
  abstract's 352. A paper that leads with +65 without this would not survive informed review.
* **B.** If successful in the narrow form, a solid to strong specialist-journal contribution: quantum-chemistry
  methods, quantum-algorithms/applications, or uncertainty-quantification venues. Broad high impact is unlikely,
  because the mechanism is standard and the setting is emulated.
* **C\*.** If the census is done well and shows structure, a strong specialist-journal contribution (computational
  chemistry or theory). It carries the only plausible path to broad interest, because it speaks to the quantum-advantage
  debate. That path depends on a convincing classical-hardness result on decisions, which is the riskiest element.

---

# PART 11 — CITATION / IMPACT POTENTIAL (qualitative)

| Community | A | B | C\* |
|---|---|---|---|
| Quantum computing | Low | Medium (resource/cost framing) | Medium to high (where advantage might lie) |
| QML | Low to medium (cautionary benchmark) | Low | Low |
| Computational chemistry | Low | Medium | High |
| Molecular ML | Low to medium | Low | Low to medium (predicting classical undecidability) |
| Quantum chemistry | Low | Medium | High |
| Drug discovery | Low | Low to medium | Medium (P450/heme decisions) |
| Uncertainty quantification | Medium (attribution design) | Medium to high (anytime-valid decisions under bias) | Medium |
| Scientific computing | Low | Medium (adaptive stopping) | Medium |

**What would make each reusable.**
* **A.** Release the matched-control protocol as a template: MF, U = 0 and ND24 controls, multi-draw, coverage-matched.
* **B.** A small, estimator-agnostic library plus the cost-law formulas, plus the Lean-checked guarantees (already
  partly present as DRQR).
* **C\*.** The census dataset (orderings × methods × certified/uncertified × cost) as a public benchmark.

---

# PART 12 — RISK

| Risk | A | B | C\* |
|---|---|---|---|
| Scientific | **HIGH.** The central hypothesis is already falsified or inconclusive; the paper must be framed as a negative study | **MEDIUM.** The decision layer will "work" in the emulated testbed; the risk is that savings are small on realistic referred pairs (triage leaves small gaps) or that bias floors leave most pairs unresolvable | **HIGH.** The census may show classical methods certify almost everything (f < f₀), or that references are too uncertain to certify anything |
| Technical | **LOW** | **MEDIUM.** Bias-bound calibration for active-space estimators is the hard part | **HIGH.** Multireference TM workflows are fragile and need expertise |
| Novelty | **HIGH.** Representation and Δ-learning are published; only the evaluation design is distinct | **HIGH.** The mechanism is standard; the repository's own DRQR and 2607.02888 cover much of the framing | **MEDIUM-HIGH.** 2601.04621 and the 2023 evidence review are close in spirit |
| Prior-art | **HIGH** (2509.09421, 2608.17750, J. Chem. Phys. 2026) | **MEDIUM-HIGH.** Not solved as a combination, but each ingredient exists; a full-text search could find closer work | **MEDIUM-HIGH.** Only abstract-level search; computational chemistry has large journal-only literature not covered |
| Validation | **MEDIUM.** Abstract–paper consistency: the abstract's +65 is a favourable draw; QM9-only | **MEDIUM.** Exact ground truth in the testbed, but external validity to real estimators and hardware is not shown | **VERY HIGH.** No exact ground truth for TM spin states; experimental-derived references carry their own uncertainty; quantum benefit not demonstrable |
| Computational | **LOW** | **LOW-MEDIUM** | **HIGH-VERY HIGH** |
| Publication | **MEDIUM-HIGH** for a positive framing; **MEDIUM** for an honest negative framing | **MEDIUM.** "Engineering optimisation" and "this is just R&S" objections are likely | **HIGH.** Needs domain credibility in TM multireference chemistry; reviewers from that community will be demanding |

---

# PART 13 — WORKLOAD

* **A — what remains: LOW (unchanged), MEDIUM (with the attribution experiment).**
  * Write the full manuscript; none exists for QGD-Δ.
  * Integrate the Stage 1/2 disclosures: 20-draw distribution, PD-CV, finite-shot collapse, B3LYP/TZP reversal, B4
    under-coverage, B3's larger training set, corrected method descriptions.
  * Related-work update (2608.17750, 2509.09421, J. Chem. Phys. 2026).
  * Reproducibility package (seeds fixed in Stage 2).
  * No new experiment is needed for an honest negative paper.
* **B — what must be built: MEDIUM (proof of concept), HIGH (full paper).**
  * A testbed of decisions with exact ground truth.
  * Emulators for (S) and (P) estimators with seedable statistics.
  * A bias-bound calibration procedure, including partially shared or differential bias (`STAGE4.md`).
  * A scheduler; the anytime-valid stopping layer can reuse the DRQR specification.
  * Cost-law predictions and the experiment harness.
  * Optional: a small device run.
* **C\* — what must be built: HIGH (proof of concept), VERY HIGH (full paper).**
  * A benchmark set and reference curation.
  * A classical method hierarchy with active-space protocols.
  * Calibrated bias bounds per level.
  * A certification layer for spin-state orderings.
  * A predictor of classical undecidability.
  * Resource estimates for the remainder.
  * Likely collaboration with a multireference TM specialist.

---

# PART 14 — REUSE OF EXISTING WORK

| Asset | A | B | C\* |
|---|---|---|---|
| Frozen QM9 data, splits, G4(MP2)/xTB energies | **Reusable (100 %)** | Partly: gap distribution of referred pairs as a *realistic decision set* (gate G-B1); not as quantum ground truth | Must be rebuilt (TM complexes not in QM9) |
| Certification framework (graph-max split conformal, B0) | Reusable | **Reusable as the triage stage**; the stopping layer is new | Conceptually reusable (certified ordering); must be re-specified for spin-state data |
| Molecular preprocessing (RDKit graphs) | Reusable | Partly (isomer sets) | Must be rebuilt (TM geometries, spin/charge states) |
| Code (QGD simulator, KRR, conformal scripts, Stage 2 harness) | Reusable | Partly: the conformal and statistics code. QGD simulator not needed | Little |
| Statistical framework (pre-registration, Holm, TOST, multi-draw design) | Reusable | **Reusable** | Reusable |
| Formal results (Lean): graph-max coverage, selection safety, DRQR anytime/bias-floor/cost, Stage 4 shortest-path certificates | Partly (coverage theorems) | **Highly reusable.** The three-state anytime guarantee, bias-floor converse, cost bound and differential-bias certificates map directly onto B | Partly (certificate soundness, bias-floor converse) |
| Conceptual framework (decision-relevance, unresolved vs certified) | — | **Directly reusable**; B is its quantum instantiation | Reusable |
| **Summary** | **REUSABLE: almost everything. MUST BE BUILT: the manuscript text** | **REUSABLE: statistics, theory, certification, concepts, decision sets. MUST BE BUILT: quantum estimator emulation, bias calibration, testbed, scheduler** | **REUSABLE: statistics, certification concept, parts of the theory. MUST BE BUILT: data, chemistry workflow, references, predictor, resource estimates** |

---
# PART 15 — HOSTILE REVIEWER TEST

Severity scale: **F** = fatal if unanswered, **M** = major, **m** = minor. "Answerable?" says whether the objection can
be answered with experiments or analysis, and with what evidence.

### A — Existing QGD-Δ paper

| # | Objection | Severity | Answerable? | Required evidence |
|---|---|---|---|---|
| A1 | "Where is the quantum advantage?" | M | No. There is none, and the paper must say so | It is already stated. Frame the paper as an attribution study |
| A2 | "Why is this not just classical ML?" | M | Yes, by conceding: it *is* classical ML on a simulated quantum feature map | Stage 1 §17: exact simulation, ≤ 9 qubits, ≈ 0.036 CPU-s per molecule |
| A3 | "Is the QGD representation necessary?" | **F** for any positive claim | Already answered negatively | MF 358, 11-descriptor model 353, U = 0 418 (sub-target coverage), C11⊕U0 457 > C11⊕Q |
| A4 | "Training variability undermines the +65" | **F** if the body repeats the abstract's framing | Yes, by reporting it | 7-draw 262 ± 71; 20-draw 257.5 ± 40.3 (MSE); 382.9 ± 25.8 (PD-CV) |
| A5 | "Is it novel?" | M | Partly | Evaluation design only. Related work: 2509.09421, 2608.17750, J. Chem. Phys. 2026 |
| A6 | "The abstract's 352/0 and +65 [39, 92], p = 0.0005 are single-draw and conditional" | M | Yes, through body disclosure (the abstract is frozen) | Draw distribution; p at the permutation floor reported as p < 0.001 |
| A7 | "Why does gradient boosting (615) beat you, and why compare against B0 at all?" | M | Yes | Note B3's 34,610-molecule training set; B0 is the fixed pipeline baseline by design |
| A8 | "The finite-shot regime destroys the method" | M | Yes, by reporting it | 19.1 ± 7.8 (exact-trained, 1,000 shots, 15.2 % wrong); 242.9 ± 26 (shot-trained) |
| A9 | "QM9-only; the result reverses at B3LYP/TZP" | M | Only by new experiments | Second domain and level; otherwise state as a limitation |
| A10 | "The PD-CV gain is post hoc tuning" | M | Partly | Pre-registered in the Stage 2 protocol, TRAIN-only; applied to all models; it is not quantum |
| A11 | "Pre-registration is unverifiable (single squashed commit; test split reused)" | M | No, retrospectively | Disclose. Stage 2 protocol commit timing is the only verifiable pre-registration |
| A12 | "Mean-field control is not equivalent ('same dynamics')" | m | Yes | Describe it as a mean-field *approximation* of the same Hamiltonian |

### B — Adaptive quantum energy certification

| # | Objection | Severity | Answerable? | Required evidence |
|---|---|---|---|---|
| B1 | "This is merely engineering optimisation" | M | Partly | The bias-floor result (what *no* amount of quantum sampling can decide) and the estimator-class cost law are scientific statements. Measure them |
| B2 | "Adaptive quantum measurement is already studied" | M | Yes, through a narrow claim | Distinguish accuracy-adaptive (adaptive QPE, variance-based shots) from decision-adaptive; cite 2607.02888, 2509.14917, 2304.09827 |
| B3 | "This is LUCB / R&S with a quantum label" | **F** for a methods-novelty claim; M otherwise | Yes, by conceding the mechanism | Present LUCB openly; claim only the combination, the cost law and the measured fractions |
| B4 | "Does early stopping matter for realistic quantum chemistry?" | **F** | Yes | Gate G-B1: the realistic gap distribution of referred decisions, and the predicted saving under it. If referred pairs are mostly < 1 kcal/mol, the saving is small |
| B5 | "Can classical computation achieve the same stopping rule?" | M | Yes. It can, by design | The (C) classical-oracle control; report the quantum-specific *difference* only |
| B6 | "Where is the general scientific insight?" | M | Partly | Cost-law slopes; "chemical accuracy is both wasteful and insufficient"; the measured unresolvable fraction |
| B7 | "The bias bound is the whole game; active-space errors exceed isomer gaps" | **F** | Yes, but possibly negatively | A calibrated differential-bias bound on a set with exact references; report the unresolvable fraction |
| B8 | "Emulated estimators prove nothing about devices" | M | Partly | State the claims as idealised; optionally run one small device demonstration of the same policy |
| B9 | "Heisenberg-limited estimators make adaptive stopping nearly free anyway: iterative QPE stops bit by bit" | M | Yes | [HAND] Part 5: the relative saving shrinks under (P). Measure it. This could become the paper's main insight or its main weakness |
| B10 | "The guarantee is a union bound and too conservative" | m | Yes | Compare union bound vs confidence sequences (Howard et al.) in the testbed |
| B11 | "Why not Bayesian decision-theoretic stopping (value of information)?" | m | Yes | Include a Bayesian VOI baseline; contrast frequentist anytime-validity |
| B12 | "Your own earlier DRQR already proved all this" | M | Yes | Cite it as prior/companion work; B's new content is empirical and quantum-specific |

### C\* — Decision-level quantum necessity in spin-state energetics

| # | Objection | Severity | Answerable? | Required evidence |
|---|---|---|---|---|
| C1 | "Is this already solved?" | M | Partly | Full-text search beyond 2601.04621 and the 2023 review; show nobody has run a decision-level census |
| C2 | "Why quantum?" | **F** if quantum *benefit* is claimed | Only as estimated necessity | Frame quantum necessity as the measured object; give resource estimates with stated overlap assumptions |
| C3 | "Too small, too toy?" | M | Yes | ≥ 3 metals, ≥ 2 ligand classes, realistic complexes (SSE17-type and P450-relevant models) |
| C4 | "Does it scale?" | M | Partly | Report cost vs active-space size for each classical level; extrapolate honestly |
| C5 | "Is it chemically meaningful?" | M | Yes | Choose orderings that decide reactivity or experiment (spin crossover, P450 states) |
| C6 | "Classical methods can do the same thing" | **F** for a positive quantum claim; it **is** the hypothesis test | Yes, by design | If classical methods certify everything, that is the result (Part 16) |
| C7 | "Reference data are too uncertain to certify anything" | **F** | Partly | Propagate reference uncertainty (experimental-derived corrections); use top classical level as an internal reference with stated caveat |
| C8 | "Active-space selection drives the result" | M | Yes | Pre-registered automated active-space protocol; sensitivity analysis |
| C9 | "This is a benchmark paper, not new science" | M | Partly | The decision-vs-energy contrast and the undecidability predictor are the science |
| C10 | "Authors lack multireference TM credibility" | M | Only through collaboration | Co-author with domain expertise |
| C11 | "Tolerance choice is arbitrary" | m | Yes | Report curves over tolerance |
| C12 | "Where is the drug-discovery link?" | m | Yes | P450/heme spin-state decisions; metallodrug examples |

---

# PART 16 — FAILURE SCENARIOS

* **A — the main hypothesis has already failed.**
  * **Can it still be published?** Yes, as an honest negative or attribution study:
    * "a quantum-labelled representation's decision-level gain over a fixed baseline is explained by classical
      pipeline choices";
    * matched-control design;
    * finite-shot collapse documented.
  * **The condition:** the body must contextualise the frozen abstract's single-draw headline.
  * **What happens if the TOST equivalence experiment is later run and still fails to show equivalence?** The paper
    remains status E: inconclusive attribution, which is weaker but still reportable.
* **B — can a negative result still produce knowledge?** Yes, and this is B's strongest property. Each failure mode
  is itself a scientific statement:
  * "Savings < 50 % because referred decisions are near-degenerate". This quantifies a structural limit of triage →
    quantum refinement pipelines.
  * "Most decisions are unresolvable at realistic bias floors". This says no amount of quantum sampling settles them
    at that method level.
  * "(P) and (C) behave identically after normalisation". This shows the decision layer has no quantum-specific
    content.
* **C\* — can a negative result still produce a useful paper?** Yes:
  * If classical methods certify nearly all orderings, that is a useful *negative* result for quantum-advantage
    claims in TM spin-state chemistry, in the spirit of the 2023 evidence review and 2601.04621.
  * If references are too uncertain, that is a useful statement about benchmark adequacy.
  * The risk is that a negative result here needs the *same* expensive census as a positive one. Failure is
    informative, but not cheap.

---

# PART 17 — MINIMUM VIABLE PAPER

* **A — minimum remaining.** No new experiment, only writing:
  * a full manuscript built from recorded results;
  * mandatory disclosures (Part 13);
  * a 20-draw figure (MSE and PD-CV arms);
  * the matched-control table with coverage;
  * the finite-shot table;
  * related work.

  The attribution-sharpening TOST is *optional* and changes the status claim only (E → D, if it succeeds).
* **B — minimum experiment.**
  * One factorial in an emulated testbed: decision family {pairwise, minimum isomer} × estimator {(S), (P), classical
    oracle (C)} × allocation {uniform chemical accuracy, decision-aware anytime} × bias {0 (ablation), calibrated}.
  * Small active spaces with exact ground truth; ≥ 100 replications per cell for α verification.
  * A gap distribution taken from a realistic triage output.
  * Plus one bias-calibration study.

  Nothing more is needed for a credible narrow paper.
* **C\* — minimum proof of concept before scaling.**
  * About 6–10 complexes from one well-characterised family with experimental-derived references.
  * A 3-level classical hierarchy and the certification layer.
  * A demonstration that at least one ordering is uncertifiable at stated cost while others are certified.
  * A resource estimate for that one.

  If *every* ordering is certified at the second level, stop (gate G-C2).

---

# PART 18 — SCIENTIFIC CEILING

**A.**
* *If everything worked:* this is already known not to be the case. The best defensible paper is: "a pre-registered,
  multi-draw matched-control evaluation showing that QGD-Δ's decision-level gain over a fixed certifier is explained
  by classical pipeline choices, with no detectable quantum contribution, and a documented finite-shot collapse."
* *If partially successful* (for example, TOST shows equivalence): the same, upgraded to "no quantum contribution
  within ±15 certificates" (status D).
* *Weakest publishable outcome:* a conference paper or short note reporting the matched-control negative with the
  20-draw distribution.

**B.**
* *If everything works:* "decision-aware anytime stopping certifies molecular energy orderings with ≤ α error using a
  stated fraction of uniform chemical-accuracy quantum cost. The saving follows a predicted gap law whose exponent
  depends on the estimator class. A measured fraction of decisions is provably unresolvable at realistic bias floors."
* *If partially successful* (savings modest, or the unresolvable fraction large): "triage plus quantum refinement
  pipelines are bounded by the gap distribution of referred decisions and by method bias floors. Here are the
  measured bounds."
* *Weakest publishable outcome:* a validated cost-law and error-control study in an emulated testbed showing that the
  decision layer is correct but saves little. A methods note.

**C\*.**
* *If everything works:* "a decision-level census shows that a measured fraction of chemically important spin-state
  orderings cannot be certified by the best affordable classical methods, predicted by identifiable electronic-structure
  features, with quantum resource estimates for certifying them."
* *If partially successful* (a small uncertifiable fraction, or a weak predictor): "classical methods certify most
  spin-state orderings at stated cost. The exceptions are listed, with resource estimates."
* *Weakest publishable outcome:* a benchmark study of decision certifiability across classical methods for one TM
  family.

---

# PART 19 — DECISION TABLE (trade-offs; no overall ranking)

| Dimension | A: Existing QGD-Δ | B: Adaptive Quantum Certification | C: New Quantum-Native Problem (C\*) |
|---|---|---|---|
| Scientific question | Does a quantum-dynamics representation improve certified isomer ordering, and because of the quantum part? | How much quantum computation does an ordering decision need, and can it stop anytime-validly at a bias floor? | Which spin-state orderings are classically uncertifiable at calibrated tolerance, and what would quantum certification cost? |
| Problem importance | Low to moderate | Moderate | Moderate to high |
| Novelty | Low (method); moderate (evaluation) | Low (method); low to moderate (combination, cost law) | Moderate (decision-level framing); low (method) |
| Quantum necessity | None demonstrated | Real in the oracle and cost law; the decision layer is classical | Problem-intrinsic (strong correlation); benefit only estimable |
| Practical utility | Low | Moderate, conditional on the realistic gap distribution | Moderate (method choice; quantum targeting) |
| Generalisability | QM9-only; level reversal | Formally high; empirically needs ≥ 2 decision and estimator families | Within TM chemistry; heterogeneous |
| Prior-art risk | High | Medium-high (incl. own DRQR) | Medium-high (abstract-level search only) |
| Scientific risk | High (hypothesis already failed) | Medium | High |
| Technical risk | Low | Medium (bias calibration) | High |
| Computational cost | Negligible | Low to medium | High to very high |
| Development workload | LOW (MEDIUM with TOST) | MEDIUM (PoC) / HIGH (full) | HIGH (PoC) / VERY HIGH (full) |
| Reuse of existing work | Almost complete | High (statistics, Lean theory, certification, concepts) | Low to moderate (concepts, statistics) |
| Falsifiability | Already falsified (quantum part) | High (exact ground truth in testbed) | High for the classical-failure part; none for quantum benefit |
| Validation difficulty | Low | Medium | Very high |
| Reviewer vulnerability | High on novelty and quantum relevance | Medium-high on "engineering" and "just R&S" | High on "why quantum" and reference uncertainty |
| Potential breadth of impact | Narrow (QML benchmarking) | Moderate (QC, UQ, quantum chemistry) | Moderate to broad (quantum chemistry, QC strategy, computational chemistry) |
| Minimum evidence | Writing only | 1 factorial emulated study + bias calibration | 6–10-complex census PoC, then full census |
| Scientific ceiling | Solid specialist / conference negative study | Solid to strong specialist journal | Strong specialist; only path to broad interest |

---

# PART 20 — WHAT THE FINAL PAPER WOULD LOOK LIKE

### A
* **Title concept:** "Does the quantum part matter? A matched-control evaluation of quantum graph-dynamics Δ-learning
  for certified isomer energy ordering."
* **Research question:** whether QGD-Δ improves certified orderings over a fixed certifier, and whether any gain is
  attributable to its quantum component.
* **Core methodology:**
  * frozen pipeline (GFN2-xTB → Δ-model → graph-max split conformal relative to G4(MP2));
  * matched controls (MF, U = 0, ND24, C11);
  * 20 pre-specified training draws;
  * two selection criteria (MSE, PD-CV);
  * finite-shot audit.
* **Main experiments:** already recorded (Stages 1–2).
* **Main figures:**
  1. pipeline schematic;
  2. certificates per draw (MSE vs PD-CV) with the B0 line and the frozen-draw marker;
  3. matched-control contrasts with CIs;
  4. finite-shot collapse;
  5. coverage per model.
* **Main tables:** model × certificates × wrong × coverage; quantum-specific contrasts P1–P8; resources.
* **Main claim:** the decision-level gain over B0 is robust only under decision-aligned selection and is not
  attributable to the quantum component. Strong classical learners dominate.
* **Main limitation:** QM9-only; attribution inconclusive (not equivalent); no hardware; the abstract's headline is a
  favourable draw.

### B
* **Title concept:** "Stop when the order is settled: anytime-valid, decision-driven allocation of quantum
  energy-estimation cost under systematic bias."
* **Research question:** as in Part 1-B.
* **Core methodology:**
  * a decision layer (anytime-valid three-state certification, reusing the DRQR theory);
  * estimator classes (S), (P) and classical oracle (C);
  * calibrated absolute and differential bias bounds;
  * a decision-relevance scheduler;
  * a pre-registered gap law.
* **Main experiments:** the factorial testbed (Part 17); the bias-calibration study; the realistic gap-distribution
  scenario.
* **Main figures:**
  1. cost vs gap (log–log) with predicted slopes for (S), (P) and (C);
  2. saving ratio vs gap distribution;
  3. realised error vs α under optional stopping;
  4. unresolvable fraction vs bias floor;
  5. a "chemical accuracy is wasteful and insufficient" panel.
* **Main tables:** saving ratios per cell; error control; ablations (bias off, no transitivity, pairs vs molecules
  union).
* **Main claim (narrow):** decision-driven stopping saves X % of quantum estimation cost at controlled error. The
  saving's dependence on estimator class follows the predicted law, and a measured fraction of decisions is
  unresolvable at realistic bias.
* **Main limitation:** emulated estimators; small active spaces; no fault-tolerant hardware; the mechanism is standard.

### C\*
* **Title concept:** "Which chemical decisions are classically hard? A decision-level census of spin-state ordering
  certifiability in transition-metal complexes."
* **Research question:** as in Part 1-C\*.
* **Core methodology:**
  * a curated benchmark;
  * a classical hierarchy with automated active spaces;
  * calibrated bias bounds per level;
  * certification of each ordering;
  * a predictor of undecidability;
  * quantum resource estimates for the uncertified remainder.
* **Main experiments:** the census; held-out-family predictor validation; tolerance sensitivity.
* **Main figures:**
  1. certifiability vs classical cost (per ordering);
  2. decision-level vs energy-level hardness contrast;
  3. predictor ROC;
  4. quantum resource estimates for the remainder.
* **Main tables:** benchmark composition; per-level bias bounds; certified/uncertified counts; resource estimates.
* **Main claim:** a measured fraction f of spin-state orderings is classically uncertifiable at stated tolerance and
  cost, predicted by identifiable features (or f ≈ 0, which is a negative result for quantum necessity here).
* **Main limitation:** reference uncertainty; quantum benefit estimated, not demonstrated; domain-specific.

---

# PART 21 — DECISION GATES

### A — what must be true before spending significant time
* **G-A1.** You accept writing it as a *negative or attribution* paper. A positive QML framing is not supported.
* **G-A2.** The body can report the 20-draw distribution without contradicting the frozen abstract. The abstract
  already says "relative to B0 only" and "no quantum-specific advantage". The question is whether the venue accepts
  that a single-draw headline is contextualised in the body.
* **G-A3.** A target venue values negative or attribution QML studies.
* **G-A4 (optional).** You are willing to fund the TOST equivalence experiment if a stronger "no quantum contribution"
  claim is wanted.

### B — what a small proof of concept must show first
* **G-B1 (zero-cost desk check; analysis of existing frozen data, *not run in this audit*).** Take the G4(MP2) gap
  distribution of the pairs the frozen certifier *refers*. Compute the predicted saving ratio under the gap law for
  ε₀ = 1 kcal/mol.
  * If most referred pairs have g < ε₀, or the predicted saving is > 0.7, B's practical motivation collapses for this
    triage setting.
* **G-B2.** In a small active-space testbed (4–10 decisions, exact ground truth), show three things:
  * the decision-aware rule meets α under optional stopping;
  * it saves ≥ 50 % vs uniform for (S);
  * the (P) vs (S/C) difference is measurable.
* **G-B3.** Show that a *calibrated* differential-bias bound exists for at least one realistic active-space estimator
  family that leaves the majority of referred decisions resolvable. If the bias floor exceeds most gaps, B becomes a
  negative-result paper (still publishable, Part 16).
* **G-B4.** A full-text check of 2607.02888, 2304.09827, 2608.01248 and 2509.14917 confirms none of them already does
  decision-driven sequential stopping of molecular energy estimators.

### C\* — what the literature and a minimal proof of concept must establish first
* **G-C1 (literature).** A full-text and Scholar/Web of Science search confirms that no decision-level classical
  hardness census for TM spin-state ordering exists, beyond the abstract-level evidence here (2601.04621; the 2023
  review).
* **G-C2 (PoC).** On 6–10 complexes of one family, at least one ordering is uncertifiable at the second or third
  classical level while others are certified. If all are certified cheaply, C\* has no object.
* **G-C3 (references).** Reference uncertainty (experimental-derived) is small enough relative to the gaps that
  certification is possible at all.
* **G-C4 (capability).** Access to multireference TM expertise and the classical compute, through a collaborator or
  facility.

---
# PART 22 — FINAL OUTPUT

## A. EXISTING PAPER PATH

* **What you gain.**
  * A finished paper at LOW workload from recorded, reproduced evidence.
  * A rigorous matched-control design: MF, U = 0, ND24, C11, 20 draws, coverage-matched contrasts, finite-shot audit.
  * Full reuse of the existing work.
* **What you sacrifice.**
  * Any claim that quantum computation contributes.
  * Novelty beyond the evaluation design.
  * Reach beyond QM9.
  * Time, which is modest.
* **What evidence remains.** Nothing is needed for an honest negative paper. Optionally, the pre-specified TOST
  equivalence experiment (≥ 72 draws plus calibration re-splits) to move from "inconclusive" to "no quantum
  contribution".
* **Realistic contribution.** A conference or solid specialist-journal *negative/attribution study*. This holds only if
  the body reports that the abstract's +65 is a favourable draw (257.5 ± 40.3 under the frozen rule; 382.9 ± 25.8 only
  under the Stage-2 decision-aligned rule) and that strong classical learners dominate.

## B. ADAPTIVE QUANTUM CERTIFICATION PATH

* **What you gain.**
  * The direction closest to your original research question ("stop the quantum computation once the relevant ranking
    is sufficiently resolved").
  * High falsifiability, with exact ground truth in small testbeds.
  * Negative outcomes that are themselves knowledge: the bias floor, the gap-distribution limit, and estimator-class
    effects.
  * MEDIUM proof-of-concept workload.
  * High reuse of your statistics, certification framework and Lean-verified DRQR theory.
* **What you sacrifice.**
  * Methodological novelty: the mechanism is LUCB/elimination and must be presented as such.
  * Demonstrated device relevance: the estimators are emulated.
  * Some distinctness from your own unpublished DRQR line and from 2607.02888.
* **What must be proven first.**
  * G-B1: a realistic gap distribution that leaves room for savings.
  * G-B2: α control plus a ≥ 50 % saving plus a measurable (P) vs (S/C) difference in a small testbed.
  * G-B3: a calibrated bias floor below most decision gaps.
  * G-B4: a full-text prior-art check.
* **What would make it strong.**
  * A *pre-registered, confirmed cost law* whose exponent depends on the estimator class.
  * A measured *unresolvable fraction* at realistic bias floors.
  * A clean demonstration that "chemical accuracy for everyone" is both wasteful and insufficient.
  * Results over ≥ 2 decision families and ≥ 2 estimator classes.
  * Optionally, one small device run of the same policy.

## C. NEW QUANTUM-NATIVE PROBLEM PATH (C\*: decision-level quantum necessity in spin-state energetics)

* **What you gain.**
  * The only option whose problem is quantum-motivated by its physics (strong correlation).
  * The highest ceiling and breadth: it speaks to the quantum-advantage-in-chemistry debate at the level chemists use,
    namely decisions.
  * A drug-discovery link (P450/heme spin states).
  * Informative negatives.
* **What you sacrifice.**
  * Most of the existing infrastructure: new data, a new chemistry workflow, new references.
  * Feasibility and time (HIGH / VERY HIGH).
  * The ability to *demonstrate* quantum benefit: it is estimable only.
  * Independence from domain collaborators.
* **What must be proven first.**
  * G-C1: a full-text and database search confirming no decision-level hardness census exists.
  * G-C2: a 6–10-complex PoC in which at least one ordering is classically uncertifiable at stated cost.
  * G-C3: reference uncertainty small enough to certify anything.
  * G-C4: access to expertise and compute.
* **What would make it strong.**
  * A well-curated multi-metal benchmark.
  * A robust, held-out-validated predictor of classical undecidability.
  * A clear decision-vs-energy hardness contrast.
  * Credible resource estimates for the remainder.
  * Co-authorship with multireference TM specialists.

**Rejected C candidates and why (for completeness).**
* Inverted singlet–triplet sign: classical methods already resolve it, so there is no quantum necessity.
* Conical-intersection detection through the Berry phase: the binary, error-tolerant, certified-cost quantum version
  is already published (2304.06070), along with hardware and trapped-ion studies.
* Analog non-adiabatic simulation: hardware-bound.
* Learning from quantum data: infeasible at a relevant scale.

---

# DECISION INFORMATION I NOW HAVE

These are concrete facts for choosing. They are not a choice.

1. **No option is strong on every criterion at once.** Each is strong on a different subset:

   | Option | Strong on | Weak on |
   |---|---|---|
   | A | feasibility and reuse | novelty and quantum necessity |
   | B | falsifiability, failure-tolerance, reuse and closeness to your original question | methodological novelty and quantum-specific content |
   | C\* | problem importance, quantum motivation and ceiling | feasibility, validation and demonstrable quantum benefit |

   On the evidence gathered, **none reaches a strong combination of novelty, importance, quantum necessity,
   falsifiability and feasibility simultaneously.**
2. **A's quantum hypothesis has already failed.**
   * No quantum-specific contribution was detected (Stage 2 status E).
   * The abstract's +65 is a favourable single draw: 257.5 ± 40.3 over 20 draws under the frozen rule.
   * A robust gain over B0 appears only with the Stage-2 decision-aligned selection (382.9 ± 25.8), and it is classical.
   * Classical learners reach 505–615.
   * A is therefore publishable only as an honest negative or attribution study. Its body must contextualise the
     frozen abstract.
3. **A full QGD-Δ manuscript does not exist yet.** A's remaining work is writing, at LOW workload, with no new
   experiments.
4. **B substantially re-enters your own DRQR line.** The abstract theory is already Lean-verified (anytime three-state
   guarantee, bias-floor converse, cost bound, NP-hard planning), and it was earlier rated a *modest* methods
   contribution.
   * New literature: *Decision Kernels for QEM* (2607.02888) covers decision-relevance under fixed allocation;
     *Quantum Gambling* (2509.14917) covers bandit savings for a different quantum decision.
   * What remains distinct for B is the *combination* (sequential, decision-driven, quantum molecular estimators,
     calibrated bias floor) and a *testable estimator-class cost law*.
5. **An analytic expectation for B [HAND, untested].** Decision-aware stopping saves *relatively more* for 1/√n
   (sampling or classical Monte Carlo) estimators than for Heisenberg-limited phase estimation: about (ε₀/g)² vs
   ε₀/g. B's benefit is therefore largest exactly where bias floors are largest. This is either B's main insight or its
   main weakness, and it can be tested.
6. **B has a zero-cost first gate (G-B1).** The gap distribution of the pairs your frozen certifier *refers* decides
   whether realistic savings are possible. It uses existing data and was not run here, because of the freeze.
7. **C's representative (C\*) is the only option where quantum is motivated by the physics.** But:
   * no experiment available to you can *demonstrate* quantum benefit; it can only be resource-estimated;
   * the closest prior work (2601.04621, classical FeMoco as "ranking competing states"; the 2023 evidence review)
     is close in spirit;
   * it needs new data, a new workflow and multireference expertise (HIGH/VERY HIGH).
8. **Quantum necessity is conditional on classical hardness for every molecular option, and that boundary moved in
   2026.** FeMoco was solved classically to chemical accuracy, and a 77-qubit UCJ experiment was reproduced on a
   laptop. Proofs of concept on classically simulable systems (all of A, the B proof of concept, the C\* proof of
   concept) cannot establish quantum necessity.
9. **Failure value differs.**
   * A: the failure has already happened and is reportable.
   * B: failures are cheap and informative.
   * C\*: failures are informative but as expensive as success.
10. **Workload and reuse.**

    | Option | Workload | Reuse |
    |---|---|---|
    | A | LOW | ~all |
    | B | MEDIUM PoC / HIGH full | statistics, certification, Lean theory, concepts |
    | C\* | HIGH PoC / VERY HIGH full | concepts and statistics only |

    A is not exclusive with B or C\*: at LOW workload it can be finished alongside either. This is a scheduling fact,
    not a recommendation.
11. **The literature evidence is abstract-level.**
    * 72 new queries; 1,074 records; about 35 abstracts read; 371 forward citations screened; no full text.
    * No Scholar, Scopus, Web of Science or patent search.
    * All "not found" statements are weak evidence. The full-text checks in G-B4 and G-C1 are prerequisites before
      any novelty claim.
12. **An asset outside A, B and C.** The repository contains a nearly complete *classical* certification-graph
    manuscript (`analysis/MANUSCRIPT/`, final status "minor documentation fixes"). It is the baseline (B0) on which A
    depends, and it shares A's QM9 and G4(MP2) limits. Its state may affect your timing for any option.

---

## Freeze compliance

* **Unchanged:** the existing paper, the submitted abstract, QGD-Δ, Stage 1, Stage 2 and every recorded result.
* **No experiment was run and no implementation was started.**
* **New files only:**
  * `analysis/DECISION_AUDIT/ABC_DECISION_AUDIT.md` (this report);
  * `ABC_LITERATURE_AUDIT.md`;
  * `README.md`;
  * literature-search scripts in `scripts/` and their raw outputs in `results/`.
