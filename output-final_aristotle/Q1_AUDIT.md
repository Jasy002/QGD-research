# DRQR — Pre-submission Research Audit (Q1 standard)

**Subject:** Decision-Relevant Quantum Refinement (DRQR) for decision-aware allocation of quantum
refinement in hybrid quantum–classical virtual screening.

**Material examined (everything in this repository):**

* ten draft PDFs (`drug (1..9).pdf`, `drug000.pdf`), which contain four distinct earlier manuscripts;
* `REPORT.md` (the earlier review, which introduced DRQR);
* the Lean formalization in `RequestProject/`: `DecisionRelevance.lean`, `FidelityLadder.lean`,
  `Guarantee.lean`, `DraftCorrections.lean`, `Main.lean`, plus a new file written during this audit,
  `AuditFindings.lean`;
* `README.md`, `lakefile.toml`, `lean-toolchain`, `lake-manifest.json`.

**Labels used.** "**[Lean ✓]**" means the statement is machine-checked in this repository: it compiles
with no `sorry`, using only the standard axioms `propext`, `Classical.choice` and `Quot.sound`.
"**[hand]**" means a derivation given in this document that is **not** machine-checked.
"**NOT VERIFIED**" and "**CANNOT BE CLAIMED FROM CURRENT EVIDENCE**" are used literally.

> **Three facts about the evidence base that frame every section below.**
> 1. **No DRQR manuscript exists in the supplied material.** None of the ten PDFs mentions DRQR,
>    decision relevance or ambiguity. DRQR exists only as `REPORT.md` plus the Lean files. There is no
>    DRQR abstract, introduction or results section to audit. The abstract/introduction audits below
>    are therefore about the drafts plus the claims made in `REPORT.md`.
> 2. **No simulation code, data, configuration, output, figure-generation script or environment file
>    exists.** There are no `.py`, `.ipynb`, `.csv` or `requirements` files anywhere. **Simulation work
>    completed: none.**
> 3. The earlier drafts report numbers (e.g. Spearman 0.72 → 0.89, "+23.6%", top-10 recall) with
>    no dataset, protocol, code or output behind them, and the numbers disagree between drafts. They
>    **CANNOT BE CLAIMED FROM CURRENT EVIDENCE** and must not appear in any DRQR paper.

---

## 1. EXECUTIVE DIAGNOSIS

**Where the work actually stands.** DRQR is currently a *formal decision-theoretic model plus
theorems*. It is not yet a validated method. The mathematical core is correct as far as it goes and
is machine-checked. It is also **elementary**: most theorems are one-step consequences of their
definitions (soundness of interval certificates, monotonicity under nesting, a union bound, a
monotone-sum cost inequality). There is **zero experimental evidence**. The key algorithm, the
LUCB-style loop in `REPORT.md` §B.5, has **no termination proof, no correctness proof as an
algorithm, and no cost bound**. The theorems concern (i) static certificates and (ii) an
*oracle* allocation that knows the true gaps. They do not concern the algorithm a user would run.

**Main scientific claim (precise).** *Given calibrated per-candidate confidence intervals on the
target score, (a) the set of candidates whose top-k membership is still logically undetermined by
the evidence can be computed exactly; (b) refining only those candidates, each at the cheapest
fidelity level whose bias floor and shot noise can resolve its own distance to the selection
boundary, and stopping when the set is empty, yields a top-k selection that is wrong with
probability at most δ; (c) in the oracle-gap model, this costs no more than uniform refinement
calibrated to the smallest gap, with savings driven by heterogeneity of the decision gaps.*

**Strongest defensible claim today (theory only):**
*"For top-k selection under box-shaped (per-candidate interval) evidence with an inclusive tie
convention, we give an exact characterization of which candidates can still change the decision,
a sound certified-stopping rule whose false-certification probability is bounded by δ uniformly
over an unbounded, adaptively chosen sequence of interval evaluations (assuming every interval is
valid at its stated level), a bias-floored multi-fidelity shot model with exact minimal shot counts
and a cheapest-sufficient-level optimality result, and an oracle cost comparison with uniform
allocation. All of these statements are machine-checked."*

Nothing empirical can be claimed.

**Single most dangerous weakness.** A reviewer will say, with justification, that DRQR is a
**known fixed-confidence top-k identification / racing scheme (LUCB / successive elimination)
with multi-fidelity arms**, relabelled with quantum terminology, and that the quantum component is
interchangeable with any noisy biased estimator. No experiment has been run, the algorithm has no
sample-complexity guarantee, and the only "quantum-specific" ingredient (a bias floor plus a
Hoeffding shot term) applies equally to classical multi-fidelity chemistry (e.g. DFT vs coupled
cluster) and to Monte Carlo. Unless the paper (i) proves an algorithm-level cost bound that relates
to an instance-dependent lower bound, (ii) positions itself honestly against the bandit
literature, and (iii) shows with rigorous simulation where it saves resources *and where it does
not*, the likely outcome at a Q1 venue is **rejection for insufficient novelty and no evidence**.

**New findings from this audit** (all **[Lean ✓]** in `RequestProject/AuditFindings.lean`):

| # | Finding | Lean name | Consequence |
|---|---|---|---|
| F1 | Exact ties at the selection boundary are **never certified** when every interval has positive width | `boundary_tie_always_ambiguous` | Exact DRQR does **not terminate** on boundary ties. An ε-tolerant rule or a budget cap is mandatory, not optional. |
| F2 | `canFlip_iff_ambiguous` depends on **box (product) evidence**. With joint evidence (e.g. paired differences with shared bias), a candidate can be ambiguous yet unable to flip the decision | `ambiguous_not_canFlip_joint` | The claim "Ambiguous = exactly the decision-relevant set" is only true for independent per-candidate intervals. With correlated evidence it holds in one direction only (ambiguity is necessary), so the method over-refines. |
| F3 | Empty interval intersections (miscalibration) produce **contradictory certificates** (a candidate certified both in and out) | `illformed_box_contradictory_certificates` | An empty intersection must raise an alarm. It is a detectable assumption violation that the current algorithm ignores. |
| F4 | **Narrower is not the same as refined.** Non-nested narrower intervals can re-open a settled candidate | `width_shrink_not_refinement` | "Settled stays settled" holds only if new intervals are **intersected** with old ones and all are valid. |
| F5 | A lower-bias level can give a **wider** interval at equal shots | `higher_fidelity_not_narrower` | "Higher fidelity ⇒ less uncertainty" is false. Monotonicity holds only in shots at a fixed level (`halfWidth_antitone_shots`). |
| F6 | The required shot count is **unbounded** as the gap approaches the bias floor | `minShots_unbounded_near_floor` | Near-ties dominate cost. Worst-case cost is unbounded without ε > 0. |
| F7 | With equal gaps, gap-matched allocation **saves nothing** | `adaptive_eq_uniform_of_equal_gaps` | DRQR's benefit depends entirely on gap heterogeneity. This must be stated and tested. |
| F8 | The earlier "anytime" guarantee was formally proved only for a **finite** set of evaluations. It is now proved for a countably infinite sequence | `false_certification_le_tsum`, `false_certification_anytime` | The anytime claim is now supported under stated assumptions (each round's interval valid given the past). |
| F9 | ε-stopping outputs a set **sandwiched** between the exact top-k and the ε-top-k, but its **size is not controlled** (it can contain all n candidates) | `eps_stop_sandwich`, `eps_stop_can_select_all` | Any claim that ε-DRQR "selects k candidates" is false. The output specification must change. |
| F10 | QUBO→Ising coefficients re-derived for the upper-triangular convention | `qubo_to_ising_upper` (and the earlier `qubo_to_ising`) | Coefficients are now verified for both conventions. QAOA is nonetheless unnecessary (§4.9). |

---

## 2. CURRENT RESEARCH STATE

### 2.1 Reconstruction table (Part 1)

| Component | Current status | Evidence | Validity | Missing work |
|---|---|---|---|---|
| 1. Research question | COMPLETE | Original prompt; `REPORT.md` header | Well posed: allocate quantum refinement only where it can change a screening decision; stop when the decision is resolved | State it as a formal problem: fixed-confidence top-k identification with multi-fidelity biased oracles |
| 2. Hypothesis | INCOMPLETE | Implicit in `REPORT.md` §B.3 ("savings when gaps are heterogeneous") | Not stated as a falsifiable hypothesis | Write H1–H3 (§6.2) with measurable endpoints |
| 3. Mathematical model | PARTIALLY COMPLETE | `DecisionRelevance.lean`, `FidelityLadder.lean` [Lean ✓] | Valid for box evidence, inclusive ties, deterministic bias bounds | Joint/correlated evidence (F2); strict-k tie-breaking; ε-output size (F9); setup costs |
| 4. Optimization/decision problem | PARTIALLY COMPLETE | `InTopK`, `InTopKTol` definitions | Top-k membership with inclusive ties; the output set can exceed k | Specify the exact output contract (size, tie rule) |
| 5. Quantum subroutine | NOT STARTED (as implemented artefact) | Only abstract `Level(b, s, c)` | Abstract model only; no circuit, Hamiltonian, ansatz, estimator or mitigation specified | Concrete estimator per level; derivation of `s_ℓ` (Λ = Σ\|c_k\|) and calibration of `b_ℓ` |
| 6. Classical subroutine | NOT STARTED | `REPORT.md` mentions "calibrated classical interval (e.g. conformal)" | Split-conformal gives *marginal* coverage, which does not supply the per-candidate events the theorem needs | Specify the predictor, the calibration, and simultaneous coverage (Bonferroni or equivalent) |
| 7. Adaptive policy | PARTIALLY COMPLETE (pseudocode) | `REPORT.md` §B.5 | Heuristic (critical pair + doubling); **no correctness, termination or cost theorem for the loop** | Termination under no-tie with ε ≥ 0; cost bound; an implementation |
| 8. Stopping rule | PARTIALLY COMPLETE | `decision_certified` [Lean ✓], `eps_stop_sandwich` [Lean ✓] | Sound; exact rule may never fire (F1); ε-rule output size uncontrolled (F9) | Budget-stop semantics; ε-output contract |
| 9. Resource model | PARTIALLY COMPLETE | `levelCost = c_ℓ · minShots` | Per-shot linear cost only; ignores VQE optimisation cost, circuit compilation, per-level setup, classical cost and overhead | Full cost model (§4.7) |
| 10. Theoretical guarantees | PARTIALLY COMPLETE | 28 earlier results (19 on DRQR, 9 draft corrections) + 13 audit results [Lean ✓] | Correct under the stated hypotheses, but mostly elementary. The interval-validity assumption itself (concentration, bias calibration) is **not** proved | Algorithm-level cost upper bound; lower bound; validity of conditional (adaptive) intervals |
| 11. Simulation environment | NOT STARTED | None | — | Everything (§6) |
| 12. Datasets/problem generators | NOT STARTED | None | The drafts' "datasets available on request" is not evidence | Synthetic generator + small-molecule circuit tier (§6) |
| 13. Baselines | NOT STARTED | `REPORT.md` §B.8 lists four in prose | — | §7 |
| 14. Metrics | NOT STARTED (listed only) | `REPORT.md` §B.8 | — | §6.6 |
| 15. Statistical methodology | NOT STARTED | None | — | §9 |
| 16. Reproducibility components | PARTIALLY COMPLETE (theory only) | Lean project builds; toolchain pinned (`lean-toolchain`, `lake-manifest.json`) | Formal part is reproducible; nothing else exists | §15 |

### 2.2 What each draft claim became

| Draft claim | Status after audit |
|---|---|
| σ(x) > τ escalation is decision-aware | INVALID/NEEDS CORRECTION: no τ works [Lean ✓ `uncertainty_threshold_not_decision_relevant`] |
| "Optimal threshold" proposition | INVALID: restates a definition (prose, `REPORT.md` A.2.2) |
| Bayesian updating reduces σ monotonically | INVALID: counterexample [Lean ✓ `posterior_variance_can_increase`]; only the expectation is monotone [Lean ✓ `expected_posterior_variance_le`] |
| Rank-inversion bound exp(−Δ²/4σ²) under variance-only assumptions | INVALID: counterexample [Lean ✓ `variance_only_tail_bound_fails`]; needs sub-Gaussianity |
| Margin theorem \|Eᵢ−Eⱼ\| > 2ε ⇒ order kept | COMPLETE and tight [Lean ✓ `ranking_stability`, `ranking_stability_tight`]; Figure 4 violates it [Lean ✓ `figure4_gap_not_sufficient`] |
| QUBO→Ising with unchanged coefficients | INVALID [Lean ✓ `qubo_spin_map_sign_flip`]; corrected [Lean ✓ `qubo_to_ising`, `qubo_to_ising_upper`] |
| Benchmark numbers (Spearman etc.) | CANNOT BE CLAIMED FROM CURRENT EVIDENCE |
| QMA-hardness supports quantum advantage | INVALID (argument reversed; prose) |
| CVaR-QAOA detects tail risk | INVALID (misreading; prose) |

### 2.3 Claims in `REPORT.md` about DRQR that are too strong (Part 2)

| Current statement (REPORT.md) | Problem | Defensible replacement |
|---|---|---|
| "`A` is **exactly** the set of molecules whose status is still open" | True only for box evidence, inclusive ties and valid intervals (F2) | "Under independent per-candidate interval evidence, `A` is exactly the set of candidates whose top-k membership is not determined by the evidence." |
| "a molecule removed from the quantum queue never has to be revisited" | Needs nested (intersected), valid intervals (F3, F4) | "If intervals are intersected and all confidence events hold, a certified candidate stays certified." |
| "Quantum computation can stop … further refinement cannot change the decision" | "Cannot change" is relative to evidence being valid. It is a probability-δ statement, not a certainty | "On the event that all intervals are valid (probability ≥ 1−δ), the stopped decision equals the true top-k." |
| "overall error ≤ δ uniformly over the random stopping time" | Previously formalised only for finitely many rounds; also assumes each round's interval is **conditionally** valid given the past | Now [Lean ✓ `false_certification_anytime`] with the conditional-validity assumption stated explicitly |
| "adaptive allocation never costs more than uniform allocation" | Proven only for an **oracle** that knows every gap, with a single fixed κ, and against a uniform baseline that is also an oracle (knows Δ_min) | "An oracle gap-matched allocation costs no more than an oracle uniform allocation calibrated to the smallest gap. The realised algorithm's cost is not bounded by this result." |
| "The ratio C\*/C_uniform is the predicted saving, reportable before any quantum run" | C\* uses **true** gaps; plug-in gaps from classical intervals are not the true gaps | "C\*(μ) is an oracle benchmark. Plug-in predictions are heuristics whose accuracy must be measured." |
| "The explicit resolvability frontier Δ ≤ 2b_m is specific to quantum hardware" | Bias floors exist in any multi-fidelity approximation (functional error, basis-set error, force-field error) | "The bias floor is generic to approximate estimators. Quantum-specific are its sources (active space, ansatz, mitigation residuals) and the shot-noise constant." |
| "computing `A` costs O(n log n)" | Correct algorithmically (sort the lower and upper bounds, then binary-search), but **NOT VERIFIED** formally or empirically | Keep, with the algorithm given explicitly; measure it |
| "cheapest sufficient level is optimal" | Optimal only among **single-level, single-batch** plans; excludes combining levels by intersection and excludes setup costs | "Among single-level evaluations of one candidate with per-shot linear cost, …" |
| Novelty items 1–4 "not standard" | Novelty relative to best-arm/top-k identification and multi-fidelity bandits is **NOT VERIFIED** | See §12 |

Items that must **never** appear: quantum advantage, speedup, superiority, scalability, hardware
readiness, practical usefulness for drug discovery, generality across decision types, robustness
to noise, or statistical significance. None of these is demonstrated by anything in the repository.

---

## 3. THEORETICAL WORK — COMPLETE

### 3.1 Audit table: every formal result (Part 3)

Notation: `B = (lo, hi)` is a box of per-candidate intervals; `Consistent B μ` means
`lo i ≤ μ i ≤ hi i` for all i; `InTopK k μ i` means `#{j : μ j > μ i} < k` (ties inclusive).

| Result | Statement | Assumptions | Proof valid? | Missing assumptions (for the *paper* claim) | Consequence |
|---|---|---|---|---|---|
| `certainIn_sound` / `certainOut_sound` / `certainInTol_sound` | Certificates imply the true membership | μ consistent with B; ε ≥ 0 | Yes [Lean ✓] | Interval validity is probabilistic in practice | Foundation; elementary |
| `canFlip_iff_ambiguous` | ∃ consistent μ, μ′ selecting and rejecting i ⇔ Ambiguous i | `lo ≤ hi` for all candidates (WellFormed) | Yes [Lean ✓] | Box evidence (F2); inclusive ties (strict-k NOT VERIFIED); "can flip" = logically possible within the confidence box, **not** "has positive flip probability" | Correct and exact in its model; elementary (witness: push i up and everyone else down, or the reverse) |
| `decision_certified` | No ambiguous candidate ⇒ membership = CertainIn for every consistent μ | none beyond consistency | Yes [Lean ✓] | Output set may have > k elements under ties | Correct; one-line |
| `certainIn_mono`, `certainOut_mono`, `ambiguous_mono` | Refinement preserves certificates | `B′` nested in `B` | Yes [Lean ✓] | Nesting requires intersection plus non-empty intersections (F3, F4) | Correct |
| `no_ambiguous_of_gap` | If a threshold t has exactly k scores above it and width_i < \|μ_i − t\| for all i, nothing is ambiguous | consistency; such t exists | Yes [Lean ✓] | Such t exists **iff** μ_(k) > μ_(k+1) (no boundary tie) | Per-candidate precision requirement; sufficient, not necessary |
| `bias_floor`, `level_cannot_resolve` | halfWidth ≥ b; Δ ≤ 2b ⇒ unresolvable | s ≥ 0 | Yes [Lean ✓] | b must be a *valid deterministic* bound (in practice estimated, hence itself uncertain) | Correct |
| `resolves_iff`, `resolves_iff_minShots` | 2(b + s√(κ/N)) < Δ ⇔ 2b < Δ ∧ N > κs²/(Δ/2−b)²; minShots is exactly minimal | s, κ, N > 0 | Yes [Lean ✓] | κ = 2 log(2/δ) requires single-shot outcomes bounded in [−s, s] (Hoeffding). The halfWidth *formula* is modelled, not derived | Correct algebra |
| `minShots_antitone` | Larger gap ⇒ fewer shots | admissible, κ ≥ 0 | Yes [Lean ✓] | — | Correct |
| `cheapest_level_optimal` | Cheapest admissible level at minShots is optimal among (level, N) pairs | s > 0, c ≥ 0, κ > 0 | Yes [Lean ✓] | Excludes multi-level intersection, setup/optimisation cost, sunk cost of earlier levels | Correct but narrow |
| `adaptive_le_uniform` | Σ_i cost(Δ_i) ≤ n·cost(Δ_min) | one level, same κ, Δ_min ≤ Δ_i | Yes [Lean ✓] | **Oracle gaps**; ignores adaptation overhead, κ growth with rounds, the classical stage, and doubling | Correct; trivial (sum of monotone terms) |
| `false_certification_le` | P(stop certified ∧ wrong) ≤ Σ_{r∈R} δ_r | finite R; covering hypothesis | Yes [Lean ✓] | Finite horizon only | Superseded by F8 |
| `anytime_budget_sum`, `anytime_budget_le` | Σ_{t<T} δ/((t+1)(t+2)) = δ(1 − 1/(T+1)) ≤ δ | δ ≥ 0 | Yes [Lean ✓] | — | Arithmetic |
| `false_certification_le_tsum` (new) | Countable version: ≤ Σ' δ_r | `P(Good r)ᶜ ≤ δ_r` for **every** r ∈ ℕ; covering | Yes [Lean ✓] | Good r must be defined for all r (the "stack of samples" model); conditional validity | Fixes the finite-horizon gap |
| `false_certification_anytime` (new) | With δ_r = d/((r+1)(r+2)): ≤ d | as above, d ≥ 0 | Yes [Lean ✓] | as above | The anytime claim is now formally supported under its assumptions |
| `boundary_tie_always_ambiguous` (new) | Boundary tie + interior intervals ⇒ ambiguous | stated | Yes [Lean ✓] | — | Non-termination of exact DRQR on ties |
| `ambiguous_not_canFlip_joint` (new) | Box-ambiguous but not flippable under joint evidence | concrete instance | Yes [Lean ✓] | — | Scope limit of Theorem 1 |
| `illformed_box_contradictory_certificates` (new) | Empty intervals ⇒ certified in and out | concrete instance | Yes [Lean ✓] | — | Need a miscalibration alarm |
| `width_shrink_not_refinement` (new) | Narrower but not nested ⇒ ambiguity can reappear | concrete instance | Yes [Lean ✓] | — | Intersection is required |
| `halfWidth_antitone_shots` (new) | Half-width non-increasing in N at a fixed level | s, κ ≥ 0, N > 0 | Yes [Lean ✓] | — | The *only* monotonicity in the resource |
| `higher_fidelity_not_narrower` (new) | Lower b but larger s ⇒ wider interval at equal N | concrete instance | Yes [Lean ✓] | — | "More fidelity ⇒ less uncertainty" is false |
| `minShots_unbounded_near_floor` (new) | ∀M ∃ admissible Δ with minShots > M | s, κ > 0 | Yes [Lean ✓] | — | Unbounded worst-case cost |
| `adaptive_eq_uniform_of_equal_gaps` (new) | Equal gaps ⇒ equal cost | — | Yes [Lean ✓] | — | No-benefit regime |
| `eps_stop_sandwich` (new) | ε-stop ⇒ TopK ⊆ Selected ⊆ TopK_ε | consistency, ε ≥ 0 | Yes [Lean ✓] | — | Correct ε-output semantics |
| `eps_stop_can_select_all` (new) | ε-certified set can be all n candidates | concrete family | Yes [Lean ✓] | — | Output size uncontrolled |
| `qubo_to_ising`, `qubo_to_ising_upper` | Correct Ising coefficients (both conventions) | symmetric W (first form) | Yes [Lean ✓] | — | Only relevant if QAOA is kept (it should not be) |
| Draft corrections (5 items) | see §2.2 | — | Yes [Lean ✓] | — | Support the critique of the drafts |

### 3.2 Decision-relevance theory (Part 4): is `canFlip_iff_ambiguous` really an equivalence?

**Yes, in its model.** Both directions are machine-checked. Necessity (flip ⇒ ambiguous) follows
from soundness of the certificates. Sufficiency uses explicit witnesses: μ puts i at its upper
bound and everyone else at their lower bounds; μ′ does the reverse. Case by case:

| Case | Verdict |
|---|---|
| 1. Necessity | Holds (soundness) [Lean ✓]. |
| 2. Sufficiency | Holds for **box** evidence [Lean ✓]; **fails** for joint evidence (F2) [Lean ✓]. |
| 3. Ties (general) | Handled by the inclusive convention: tied candidates are all "in", so the selected set can exceed k. Equivalence for a strict "exactly k with tie-breaking" rule is **NOT VERIFIED**. With index tie-breaking, the witness construction must change (closed-interval boundary equalities matter). |
| 4. Near ties | Equivalence holds, but resolution cost is unbounded as the gap → 2b (F6). |
| 5. Equal true scores at the boundary | Never certifiable with positive-width intervals (F1). |
| 6. Uncertainty intervals | The theorem is **deterministic** about the evidence set. Its probabilistic meaning comes only through `false_certification_*`. |
| 7. Asymmetric uncertainty | Supported: lo/hi are arbitrary per candidate. |
| 8. Multiple candidates | Supported (arbitrary n). |
| 9. Top-k | Supported for a single cutoff k. Tiered cutoffs require running the rule per cutoff (not formalised; straightforward). |
| 10. Non-unique optima | See 3 and 5. |
| 11. Noisy estimates | Only via intervals. A candidate with a tiny overlap is "ambiguous" exactly like one with a large overlap. The definition is **binary** and does not rank ambiguous candidates by flip probability or value of information. |
| 12. Bounded errors | This is the natural setting: \|error\| ≤ b + shot term. |
| 13. Confidence intervals | Valid if each interval is a valid CI *conditionally on the history* (§3.3). |

**Is the definition of ambiguity complete?** It is complete for the stated model. It is **not**
complete for: joint or correlated evidence (it over-refines), exact-cardinality decisions with
tie-breaking, decisions whose loss depends on more than membership (e.g. rank within the top-k),
and prioritising *among* ambiguous candidates (the algorithm uses a separate heuristic for that).

### 3.3 Certification theory (Part 5)

1. **What certification means.** At the stopping time τ, with evidence B_τ, no candidate is
   ambiguous. The output is S = {i : CertainIn(B_τ, i)}.
2. **Probability statement.** P( stop with A = ∅ **and** ∃ i with InTopK(μ, i) ≠ [i ∈ S] ) ≤ δ.
3. **Event controlled.** The union over *all* rounds r ∈ ℕ of "interval r does not contain the true
   score of the candidate evaluated at round r". On its complement, the output is correct whatever
   the stopping rule.
4. **Pointwise or uniform.** It is pointwise in the (fixed, unknown) score vector μ (frequentist),
   uniform over candidates and over time.
5. **Arbitrary stopping times.** Yes. The controlled event does not depend on the stopping rule,
   so any stopping time, including data-dependent ones, is covered [Lean ✓
   `false_certification_anytime`].
6. **Anytime.** Yes, under the assumptions below. The earlier formal version covered only a finite
   index set. This gap is now closed.
7. **Does repeated checking invalidate the confidence level?** No, *provided* the per-round risks are
   summable (δ_r = δ/((r+1)(r+2))) and each interval uses **fresh samples**. Pooling shots across
   visits to the same candidate and recomputing a fixed-N Hoeffding interval on the pooled data
   **is** invalid under optional stopping. Pooling requires time-uniform confidence sequences.
8. **Required assumptions.**
   (A1) For every r: P(interval_r ∌ μ_{i_r} | history before r) ≤ δ_r. This holds for Hoeffding
   intervals on fresh, conditionally independent, bounded single-shot outcomes (conditional
   Hoeffding).
   (A2) Bias bounds b_ℓ are **deterministic and valid for every candidate**. If they are estimated
   from calibration data, their failure probability must be added to the budget. The current theory
   does not do this.
   (A3) The classical-stage intervals have per-candidate (not merely marginal) validity, e.g.
   Bonferroni over n.
   (A4) The target μ is the reference-level score. Agreement with experiment is not covered.
   (A5) All evaluation events are defined on one probability space for all r, including rounds
   that never happen.
9. **CIs under adaptive sampling.** Fixed-N intervals from fresh blocks are valid conditionally
   (A1) even when N, the candidate and the level are chosen adaptively, because the choice is
   measurable with respect to the past. This is standard, but it is **not** formalised here: A1 is
   an assumption of the Lean theorem, not a consequence.
10. **Is the stopping rule statistically safe?** Yes for the exact rule and for the ε-rule (whose
    guarantee is the sandwich F9), on the good event. A **budget stop** carries no correctness
    guarantee. It must output the unresolved set A explicitly.

**Minimum further theory needed:** (i) a formal or cited proof of conditional Hoeffding under
adaptive selection (A1); (ii) calibration-risk accounting for b_ℓ (A2). Optionally: (iii) replace
union-bound intervals with time-uniform confidence sequences, allowing sample reuse and tighter
stopping.

### 3.4 Monotonicity and refinement (Part 6)

| Quantity | Monotone in what? | Under which assumptions | Status |
|---|---|---|---|
| Hoeffding half-width at a fixed level | Non-increasing in shots N | s, κ ≥ 0 | [Lean ✓ `halfWidth_antitone_shots`] |
| Half-width across levels | **Not** monotone in fidelity (bias) | — | Counterexample [Lean ✓ `higher_fidelity_not_narrower`] |
| Bias floor b_ℓ | Assumed non-increasing along the ladder | modelling assumption; must be calibrated | Assumption |
| Realised interval (data-dependent, e.g. empirical Bernstein) | **Not** monotone in N pathwise | — | [hand]; avoid or intersect |
| Posterior variance (Bayesian) | **Not** monotone pathwise; monotone in expectation | binary example | [Lean ✓ draft corrections] |
| Ambiguous set A | Non-increasing under **intersection** of valid intervals | nesting; non-empty intersections | [Lean ✓ `ambiguous_mono`]; fails without nesting [Lean ✓ `width_shrink_not_refinement`] |
| Estimator accuracy (true error) | Not monotone pathwise in N | — | [hand] |
| Physical fidelity (e.g. circuit depth) | More depth can **increase** error under gate noise | — | [hand]; the ladder must be ordered by *calibrated* b_ℓ, not by nominal depth |

### 3.5 Resource model (Part 7): what the current theory measures

Currently measured: **abstract cost = c_ℓ × shots**, one level at a time. This is neither
wall-clock time nor simulation time. The paper must define

C_total = C_cl + C_q + C_ovh, where

* C_q = Σ_{evaluations r} ( c_{ℓ_r} · N_r ) + Σ_{(i,ℓ) first used} C^{setup}_{i,ℓ}.
  C^{setup} covers Hamiltonian construction, circuit compilation and **variational parameter
  optimisation** (VQE). The optimisation can dominate and is currently **absent**.
* C_cl = classical predictor training, inference and calibration.
* C_ovh = Σ_rounds (certificate recomputation, O(n log n) per round) + bookkeeping.

**Report separately:** total shots; circuit executions; per-level evaluation counts; qubits and
depth per level; simulator wall-clock (hardware-dependent, report the machine); classical
wall-clock; overhead wall-clock. Never add shots and seconds. Pre-register one **primary cost
unit** (recommendation: Σ c_ℓ N with c_ℓ fixed in advance, e.g. proportional to two-qubit gate
count × shots) and report the rest as secondary.

### 3.6 Adaptive vs uniform (Part 8)

**Uniform strategy (U).** Every candidate is refined at a fixed level ℓ with the same N. For a
δ-correct decision, N must resolve Δ_min. Δ_min is unknown in practice, so the realisable uniform
strategy is either (U-oracle) N = N\*_ℓ(Δ_min), a theory-only benchmark, or (U-RR) round-robin with
the same certificate-based stopping rule.

**Adaptive DRQR (A).**

* Oracle version: C_A\* = Σ_{i : w_i⁰ ≥ Δ_i} min_{ℓ : 2b_ℓ < Δ_i} c_ℓ N\*_ℓ(Δ_i).
* Realisable version: unknown gaps, halving targets.

**Proven [Lean ✓]:** C_A\*(single level) ≤ C_U-oracle (`adaptive_le_uniform`), with equality when
all gaps are equal (`adaptive_eq_uniform_of_equal_gaps`).

**Condition for benefit ([hand], unbiased level, continuous N, fixed κ, fresh samples, halving
targets).** A candidate with gap Δ_i costs N\*(Δ_i) ∝ 1/Δ_i². Halving the target half-width
w₀, w₀/2, …, w_J and stopping at the first w_J ≤ w\* = Δ_i/2 (so that w_J > w\*/2) costs

Σ_{j≤J} κs²/w_j² ≤ (4/3)·κs²/w_J² < (16/3)·κs²/w\*² = (16/3)·N\*(Δ_i).

So a sufficient condition for realisable DRQR to beat the *oracle* uniform strategy is

(16/3)·Σ_{i ∈ A₀} Δ_min²/Δ_i² + C_ovh/(c·N\*(Δ_min)) < n,

where A₀ is the set of candidates not already resolved classically.

**When DRQR gives no benefit or loses:**

1. All gaps are comparable (Σ Δ_min²/Δ_i² ≈ n). Then realisable DRQR can cost up to ~16/3 times the
   oracle uniform (it is unfair to compare with an oracle, but this must be stated).
2. Every candidate is near the boundary (k ≈ n/2 with a dense score distribution).
3. The classical intervals already resolve almost everything (both strategies cheap, so the absolute
   saving is negligible).
4. Tiny candidate sets (n ≤ a few): adaptation overhead and κ inflation dominate.
5. Near-ties below or close to the best bias floor: cost unbounded (F6) or never certifiable (F1).
6. The round-indexed risk split δ_r = δ/((r+1)(r+2)) inflates κ_r = 2 log(2(r+1)(r+2)/δ) with
   the **global** round count, so late evaluations cost more. **Mitigation:** index risk per
   (candidate, visit), e.g. δ_{i,v} = δ/(n(v+1)(v+2)), which is also covered by the countable
   theorem after re-indexing.
7. Large per-level setup costs (VQE optimisation) paid repeatedly under escalation.

**Remaining theorem (P1):** a bound C_DRQR ≤ c₁·Σ_i min_ℓ c_ℓ N\*_ℓ(max(Δ_i, ε)) · log(·) + C_ovh
with probability ≥ 1−δ, together with the matching instance-dependent lower bound for any δ-correct
policy (up to constants and logs). Without it, "adaptive saves resources" rests only on the
oracle inequality.

### 3.7 Complexity (Part 9)

* **Oracle-query/sampling complexity.** The relevant quantity is the number of shots. In the
  fixed-confidence setting with sub-Gaussian noise, the classical bandit literature gives upper
  bounds of order H·log(H/δ) with H = Σ_i 1/Δ_i², and lower bounds of order H·log(1/δ), for top-k
  identification (LUCB / action elimination; exact constants and conditions: **NOT VERIFIED —
  check the cited papers**). DRQR's multi-fidelity, bias-floored version has **no proven
  complexity**.
* **Gate/circuit complexity.** Not analysed. It depends on the chemistry protocol per level.
* **Classical overhead.** O(n log n) per round for certificates ([hand]; standard).
* **Simulation complexity.** Statevector simulation costs memory exponential in qubits. This bounds
  the circuit-level tier (§6), and those feasibility limits must be **measured**, not asserted.
* **Wall-clock.** Not analysed. Do not infer it from shot counts.
* **No √N / Grover / amplitude-amplification claim is valid.** DRQR uses sampling estimators
  (1/ε² shots). Amplitude estimation could achieve 1/ε scaling but needs coherent deep circuits
  that are not in the model. Any such claim is **CANNOT BE CLAIMED FROM CURRENT EVIDENCE**.

### 3.8 QUBO → Ising re-derivation from first principles (Parts 9, 11)

Spin convention: z_i ∈ {0,1}, s_i ∈ {−1,+1}, z_i = (1 − s_i)/2 (so s = +1 ↔ z = 0 ↔ qubit |0⟩,
Z-eigenvalue +1).

*Upper-triangular form* f(z) = Σ_i a_i z_i + Σ_{i<j} b_ij z_i z_j.

* Linear term: a_i z_i = a_i/2 − (a_i/2)s_i.
* Quadratic term: z_i z_j = (1 − s_i − s_j + s_i s_j)/4, so b_ij z_i z_j = b_ij/4 − (b_ij/4)s_i −
  (b_ij/4)s_j + (b_ij/4)s_i s_j.
* Collecting terms:
  * J_ij = b_ij/4 (i < j);
  * h_i = −a_i/2 − ¼ Σ_{j≠i} b_{min(i,j) max(i,j)};
  * c₀ = ½ Σ a_i + ¼ Σ_{i<j} b_ij.

[Lean ✓ `qubo_to_ising_upper`, as a polynomial identity for all real s.]

*Symmetric form* f = Σ w_i z_i + ½ Σ_{i,j} W_ij z_i z_j with W symmetric gives J_ij = W_ij/4,
h_i = −w_i/2 − ¼ Σ_j W_ij, c₀ = ½ Σ w_i + ⅛ Σ_{i,j} W_ij [Lean ✓ `qubo_to_ising`]. Diagonal
terms W_ii contribute s_i² = 1, which is a constant. An implementation must move W_ii/8 into the
offset rather than emit Z_i Z_i terms.

*Cardinality-constrained top-k* [hand, not machine-checked]: minimise −Σ μ_i z_i + A(Σ z_i − k)².
Using z_i² = z_i: a_i = −μ_i + A(1 − 2k), b_ij = 2A, constant Ak². Hence J_ij = A/2,
h_i = (μ_i + A(2k − n))/2. Any A > max_i |μ_i| makes the minimiser have exactly k ones: changing
cardinality by m ≠ 0 costs A·m² ≥ A·|m| in penalty and gains at most |m|·max|μ|. **But** the
minimiser of this problem is simply the k largest μ_i, i.e. a sort. **QAOA is scientifically
unnecessary for top-k selection and must be removed from DRQR.**

### 3.9 Quantum necessity (Part 10)

1. *Could the adaptive mechanism be classical?* **Yes, entirely.** The decision layer, certificates,
   stopping rule and allocation are classical algorithms acting on intervals.
2. *What is quantum?* Only the estimator at each ladder level (energy expectation values from
   circuits), and therefore the error structure: Hoeffding scale s = Λ = Σ\|c_k\| for sampled Pauli
   terms, and bias sources (active-space truncation, ansatz expressivity, optimisation
   non-convergence, mitigation residuals).
3. *Where is the novelty?* Not in the quantum estimator. At best it lies in the **interaction**:
   bias-floored multi-fidelity allocation with a certified decision layer, instantiated with the
   specific cost and error structure of quantum estimators.
4. *Does it depend on quantum-specific uncertainty?* Only quantitatively (constants), not
   structurally.
5. *Meaningful with a classical estimator?* **Yes.** This must be stated openly. It is a strength
   (generality) and a weakness (the quantum framing is incidental).
6. *Precise quantum-specific contribution that could be made (not yet made):* (a) derive b_ℓ and
   s_ℓ from explicit quantum protocols and calibrate them in simulation; (b) include measurement
   grouping and covariance (the draft's variance formula ignores covariances); (c) optionally a
   ladder level based on amplitude estimation, whose 1/ε cost changes which level is cheapest. Each
   of these is **NOT STARTED**.

**Recommended framing:** "decision-aware allocation of expensive, biased, noisy estimators, with
quantum-chemistry estimators as the motivating and evaluated instance". Not "a quantum algorithm".

### 3.10 QAOA / QUBO / CVaR / QMA / Grover (Part 11)

| Term | Needed in DRQR? | Verdict |
|---|---|---|
| QAOA | No | Remove. Top-k is a sort (§3.8). |
| QUBO/Ising | No | Remove from the method. Keep the corrected coefficients only if a critique of prior drafts is included. |
| CVaR | No | Remove. The drafts misread CVaR-QAOA as tail-risk detection. |
| QMA | No | Remove. The drafts' argument is reversed. Hardness of electronic structure applies to quantum computers too. |
| Grover / amplitude amplification | No | Remove. No coherent-access model is present. At most a quadratic reduction, never exponential. |
| Variational algorithms (VQE) | Only as a concrete ladder level | Keep, with optimisation cost and non-convergence bias modelled. |

---

## 4. THEORETICAL WORK — REMAINING

| ID | Missing theory | Why | Difficulty |
|---|---|---|---|
| T1 | **Algorithm-level correctness and termination** of the DRQR loop: with ε > 0 and a nonempty admissible ladder, the loop halts almost surely (on the good event, deterministically after finitely many rounds) | Currently only static certificates are proved; F1 shows ε = 0 can loop forever | Medium |
| T2 | **Instance-dependent cost upper bound** for realisable DRQR (with halving, κ growth and setup costs), holding with probability ≥ 1−δ | Without it, "adaptive saves resources" has no guarantee | High |
| T3 | **Lower bound**: any δ-correct policy on this multi-fidelity model needs Ω(Σ_i min_ℓ c_ℓ N\*_ℓ(Δ_i)·log(1/δ)/log-factors) | Establishes near-optimality, which is the main route to a non-incremental theory contribution | High |
| T4 | Conditional validity of adaptively chosen fresh-sample Hoeffding intervals (A1), stated as a lemma (formal or with a standard reference) | The guarantee assumes it | Low–Medium |
| T5 | Bias-calibration risk: the probability that estimated b_ℓ are violated, included in the δ budget | The guarantee currently assumes known b_ℓ | Medium |
| T6 | ε-output contract: specify selection rules with controlled size (e.g. output exactly k by ranking ε-certified candidates by lower bound), plus a guarantee | F9 | Low–Medium |
| T7 | Joint-evidence extension: certificates on pairwise differences (shared-bias cancellation) | F2; potentially large savings and genuinely quantum-chemistry-relevant | Medium–High |
| T8 | Strict-k with tie-breaking: re-prove the equivalence or give a counterexample | Real screening advances exactly k | Low |
| T9 | Setup-cost generalisation of `cheapest_level_optimal`, and multi-level (intersection) plans | VQE optimisation cost dominates in practice | Low (setup) / Medium (multi-level) |
| T10 | Error propagation for binding energy (difference of three energies ⇒ bias 3b, variance sum) inside the ladder model | The target is a difference, not a single energy | Low |

**Most important missing theorem:** T2 together with T3, i.e. an instance-dependent cost bound
for the actual algorithm and a matching lower bound. That is the difference between "we wrote down
LUCB with fidelities" and "we characterise the cost of certified decision-aware quantum refinement".

---

## 5. SIMULATION WORK — COMPLETE

**None.** No code, generator, simulator configuration, run, output, figure or table exists in the
supplied material. Every numerical result in the drafts is **CANNOT BE CLAIMED FROM CURRENT
EVIDENCE**. The drafts' Data Availability statement names Qiskit and Cirq, but no artefact
supports that statement: **NOT VERIFIED**.

---

## 6. SIMULATION WORK — REMAINING

All experiments are **simulation-only**. No hardware claim is permitted.

### 6.1 Simulation environment (Part 12). Everything is TBD until fixed and recorded

| Item | Value |
|---|---|
| Python version | TBD (pin exactly) |
| Qiskit (or other SDK) version | TBD (pin exactly; record the simulator package version separately) |
| Chemistry package (Hamiltonian generation) | TBD |
| Simulator | TBD (statevector for exact expectations; shot-based sampler; density-matrix or noise-model simulator for the noise tier) |
| CPU / RAM / OS | TBD (record from the actual machine) |
| Floating-point precision | TBD (double recommended; record it) |
| Random seeds | Master seed per experiment, derived per (instance, repetition, strategy) by a documented rule (e.g. hashing), stored in configs |
| Shot configuration | Determined by the algorithm (minShots) plus per-level caps; record every batch |
| Circuit configuration | Per ladder level: ansatz, depth, qubits, active space, mitigation. TBD |

### 6.2 Hypotheses and experimental research questions (Part 13)

* **H1 (correctness):** the empirical false-certification rate is ≤ δ within binomial uncertainty
  whenever assumptions A1–A3 hold. When they are deliberately violated, the rate can exceed δ (and the stress design must be able to detect this).
* **H2 (efficiency):** at matched correctness, DRQR's primary cost is lower than uniform refinement,
  and the reduction increases with gap heterogeneity.
* **H3 (no free lunch):** in the equal-gap, near-tie and tiny-n regimes, DRQR shows no reduction
  (or a loss) relative to round-robin uniform.

| RQ | Question | Regimes | Primary metric |
|---|---|---|---|
| RQ1 | Does the ambiguity detector identify exactly the flippable candidates? | all; synthetic truth | agreement of A with brute-force flippability (box evidence); over-refinement rate under joint evidence |
| RQ2 | Does adaptive refinement preserve decision correctness? | A–H | exact-set correctness vs ground truth; false-certification rate |
| RQ3 | Does DRQR reduce quantum resources vs uniform? | A–G | paired cost ratio |
| RQ4 | Near-tie behaviour | C, D | cost vs gap; termination rate; ε-ties reported |
| RQ5 | Well-separated behaviour | A | cost; fraction resolved classically |
| RQ6 | Scaling with n (and k) | G | cost/n, rounds, overhead share, memory |
| RQ7 | Noise/error | E, F, noise tier | correctness and cost vs noise strength |
| RQ8 | Initial (classical) resource level | sweep of classical interval width | cost ratio |
| RQ9 | Ladder sensitivity | ladder variants | cost ratio; level-usage histogram |
| RQ10 | Worst-case cost | D, H | max and upper quantiles of the cost ratio |
| RQ11 | Does the certification guarantee hold empirically? | A–H, plus assumption-violation controls | false-certification rate with Clopper–Pearson CI |
| RQ12 | Robustness across instance families | multiple generators | per-family effect sizes |
| RQ13 | Accuracy of the predicted saving C\*(μ) (plug-in) vs realised cost | all | calibration of predicted vs realised |
| RQ14 | Fixed-budget performance: at equal budget, which strategy has higher decision correctness? | A–G | correctness at budget |

### 6.3 Two simulation tiers

* **Tier S (score-level, exact ground truth).** A generator draws true scores μ. Each level ℓ
  returns μ_i + β_{iℓ} + (shot noise), where β_{iℓ} is a fixed bias with \|β\| ≤ b_ℓ and the shot
  noise has bounded single-shot outcomes of scale s_ℓ. Ground truth is exact by construction, and
  n can go to large values cheaply. This tier tests the *decision method* and the *theory*.
  Stress variants: Gaussian (sub-Gaussian but unbounded) noise; heavy-tailed noise (violates A1);
  bias exceeding b_ℓ for a fraction of candidates (violates A2).
* **Tier Q (circuit-level, small molecules).** Candidates are small-molecule energy-difference
  ranking tasks whose Hamiltonians fit in statevector simulation. Levels are (active space, ansatz
  depth, noise model, mitigation). The reference is exact diagonalisation at the largest active
  space; the shot-noise oracle is the statevector expectation. **This tier is a proxy. It does not
  demonstrate drug-discovery usefulness**, and the paper must say so. Specific molecules and sizes:
  TBD after a feasibility pilot (EXP-02).

### 6.4 Required regimes (Part 14)

| Regime | Construction (Tier S) | Expected behaviour | Must report even if unfavourable |
|---|---|---|---|
| A — large gap | boundary gap ≫ classical width | early certification, most candidates never refined | yes |
| B — moderate gap | boundary gap ≈ a few × top-level width | some refinement | yes |
| C — near tie | boundary gap just above 2b_m | heavy refinement near the boundary | yes |
| D — exact tie | μ_(k) = μ_(k+1) | exact rule never stops (F1); ε-rule stops and reports ε-ties | yes (negative result) |
| E — high noise | large s_ℓ | cost ↑; correctness preserved if assumptions hold | yes |
| F — low noise | small s_ℓ | small absolute saving | yes |
| G — size scaling | increasing n at fixed score distribution, and at fixed k/n | overhead share, cost/n | yes |
| H — adversarial | all candidates equidistant from the boundary; k ≈ n/2 dense scores; misordered ladder (a cheap level with deceptively low b but high s); bias violations; empty-intersection triggers | DRQR ≈ or worse than uniform; alarms fire | yes (negative result) |

### 6.5 Oracle / ground truth (Part 21)

| Quantity | Definition |
|---|---|
| True underlying score μ_i | Tier S: generator value. Tier Q: exact-diagonalisation reference at the chosen reference level of theory (not experiment) |
| Estimated score | mean of one evaluation's shots at level ℓ |
| Oracle score | Tier Q: noiseless statevector expectation at level ℓ (separates shot noise from bias) |
| Noisy score | a shot-based and/or noise-model estimate |
| Certified score | the final interval [L_i, U_i] (not a point) |

The oracle must itself be checked: the statevector expectation vs exact diagonalisation difference
**is** the level bias, and it must be measured and reported. Never call a finite-shot or noisy
output "ground truth".

### 6.6 Metrics (Part 17)

* **Decision:** exact top-k set correctness (binary per run); membership error count; top-1
  correctness; false-certification indicator (stopped certified ∧ wrong); missed-refinement rate
  (candidates certified wrongly); ε-sandwich satisfaction (TopK ⊆ S ⊆ TopK_ε); output size \|S\|.
* **Resource:** total shots; primary cost Σ c_ℓ N; evaluations per level; rounds; circuit
  executions; qubits and depth per level; simulator wall-clock; classical wall-clock; overhead
  wall-clock; peak memory.
* **Efficiency:** cost ratio ρ = C_DRQR / C_baseline (paired); percentage reduction 1 − ρ; cost per
  correctly certified decision; average refinement depth (levels used per candidate); fraction of
  candidates never quantum-refined.
* **Reliability:** empirical coverage of every interval (Tier S, Tier Q); false-certification rate;
  empirical violation rate of the theorem's bound; alarm rate (empty intersections).

Never use the word "accuracy" without naming one of the metrics above.

### 6.7 Scalability (Part 19)

Tier S: n over a geometric grid, from small up to the largest size where every strategy finishes
within a pre-declared compute cap. Values: TBD after timing a pilot. Report cost/n, rounds,
overhead share, memory and wall-clock. Fit a scaling curve only if a model is pre-specified (e.g.
cost ∝ H·log terms), and only within the tested range. **No extrapolation.** Tier Q: scaling in
qubits is bounded by statevector memory; report the measured limit.

### 6.8 Noise/error model (Part 20)

Keep three kinds of error separate and name them correctly:

1. **Statistical sampling (shot) noise.** Always present; controlled by N.
2. **Hardware-type noise, simulated.** Depolarising, readout and gate noise via a noise model. This is
   *simulated* hardware noise, not hardware.
3. **Approximation error.** Active space, ansatz, optimisation non-convergence and mitigation
   residuals. This is the bias β.

Sweep (2) over several strengths. For each strength, estimate b_ℓ on a calibration split and
evaluate on held-out candidates. Never call (1) "hardware noise".

### 6.9 Failure modes (Part 30)

| Failure mode | Cause | Detection | Consequence | Mitigation |
|---|---|---|---|---|
| Incorrect certification | an interval misses μ (A1/A2 violated) | Tier S truth; Tier Q reference; empty-intersection alarms | wrong advanced set | conservative b_ℓ; calibration-risk budget; alarms |
| Insufficient shots | minShots computed with wrong s_ℓ | coverage monitoring | undercoverage | derive s from Λ or bound it empirically with margin |
| Misleading uncertainty | marginal (conformal) coverage used as per-candidate coverage | coverage by subgroup | false certification | Bonferroni or simultaneous calibration |
| Pathological ties | exact or near boundary ties | F1: ambiguity persists; cost → ∞ (F6) | non-termination | ε > 0; budget stop outputs A |
| Adaptive overhead | tiny n; many rounds | overhead share metric | loss vs uniform | batch rounds; per-candidate risk indexing |
| Poor initial fidelity | classical intervals too wide or miscalibrated | RQ8 sweep | little saving | better classical model; report dependence |
| Bad refinement schedule | ladder misordered or non-monotone b | level-usage histogram; RQ9 | wasted cost | order by calibrated b_ℓ and c_ℓ; allow skipping levels |
| Estimator bias | active-space or ansatz error underestimated | calibration vs reference | false certification | held-out calibration; inflate b |
| Model mismatch | μ at the reference level ≠ experimental affinity | out of scope | practical irrelevance | state as a limitation |
| Numerical instability | tiny gaps; floating-point comparison of bounds | tie-aware comparisons; unit tests | spurious certificates | exact or rational comparisons in tests; tolerance handling |
| Contradictory certificates | empty intersection (F3) | lo > hi check | invalid output | halt and flag; recalibrate |
| Uncontrolled output size | ε-stop (F9) | \|S\| metric | more than k advanced | explicit tie-report or top-k-by-lower-bound rule (T6) |

### 6.10 Where DRQR is expected NOT to help (Part 29): these must be run and reported

1. All candidates equally ambiguous (equal gaps) — F7: no saving; the realisable version pays the
   halving overhead.
2. Exact ties — F1: never certified exactly.
3. Very high noise relative to gaps: everything is ambiguous for a long time, and uniform ≈
   adaptive.
4. Very small n: overhead dominates.
5. Large adaptation overhead or per-level setup costs.
6. A poorly chosen ladder (F5: a "higher-fidelity" level that is wider).
7. Classical intervals already decisive: tiny absolute savings.

---

## 7. REQUIRED BASELINES (Part 15)

| Baseline | Why it exists | Setting |
|---|---|---|
| U-RR: round-robin uniform refinement at the top level, with the same certificate stopping | Isolates the value of *allocation*, holding the stopping rule fixed | fixed confidence |
| U-FB: uniform at a fixed budget equal to DRQR's realised budget | Tests whether DRQR's accuracy gain at equal cost is real | fixed budget |
| U-oracle: N\*(Δ_min) for everyone | Theory benchmark from `adaptive_le_uniform` (unrealisable) | reference only |
| Single-fidelity DRQR (top level only) | Isolates the value of the *fidelity ladder* | fixed confidence |
| σ > τ escalation (the drafts' rule), over a τ grid | The method the drafts proposed | fixed budget and fixed confidence |
| LUCB / successive elimination (standard top-k identification) at a single fidelity | **Mandatory.** Answers "this is just a bandit" | fixed confidence |
| Classical-only decision (cheapest level or classical model only) | Is quantum refinement needed at all for this decision? | both |
| Random allocation at equal budget | Sanity floor | fixed budget |
| Oracle-adaptive C\*(μ) | Lower reference for the cost | reference only |

Do not add unrelated quantum algorithms (e.g. QAOA variants) as baselines.

---

## 8. REQUIRED ABLATIONS (Part 16)

"Observed effect" and "interpretation" stay **NOT VERIFIED** until the runs exist. Do not fill them
in advance.

| # | Component removed/changed | Hypothesis tested | Expected effect (a prediction, not a result) |
|---|---|---|---|
| 1 | Decision-relevance criterion → refine by width (σ-rule) | Relevance is what drives savings | higher cost at equal correctness |
| 2 | Ambiguity criterion → refine all non-certified candidates equally (no critical pair) | Critical-pair selection matters | higher cost |
| 3 | Adaptive refinement → uniform (U-RR) | Allocation matters | higher cost when gaps are heterogeneous; none when equal |
| 4 | Stopping rule → fixed budget | Certified stopping saves cost or improves correctness | either wasted budget or uncertified errors |
| 5 | Certification → point-estimate ranking (no intervals) | Certification controls errors | error rate uncontrolled |
| 6 | Confidence level δ sweep | cost ∝ log(1/δ) | logarithmic growth |
| 7 | Ladder: single level; two levels; full ladder; misordered ladder | Value of multi-fidelity | depends on the b/c structure |
| 8 | Initial classical budget (interval width) sweep | Dependence on the classical stage | saving shrinks as the classical stage improves |
| 9 | Shot-batch granularity / halving factor | Overhead of adaptivity | trade-off between rounds and over-spend |
| 10 | Noise model on/off and strength | Robustness | cost ↑; correctness preserved only if b_ℓ is recalibrated |
| 11 | Candidate-set size n | Scaling | overhead share ↓ with n |
| 12 | Risk indexing: global round vs per-candidate visit | κ inflation | per-candidate indexing is cheaper |
| 13 | Sample reuse: fresh blocks vs confidence sequences | Tighter stopping | confidence sequences are cheaper (if implemented) |

---

## 9. REQUIRED STATISTICAL ANALYSIS (Part 18)

* **Units.** Instance = one generated candidate set with fixed μ, biases and ladder. Repetition = an
  independent shot-noise realisation. Nest repetitions within instances.
* **Numbers of instances/seeds/repetitions:** TBD by a **pilot-based power analysis**. Do not choose
  numbers post hoc. For the paired cost comparison, pick the number of instances I so that the
  95% CI half-width of the median log cost ratio is below a pre-declared practically relevant
  value. For the false-certification test, see below.
* **False-certification (RQ11).** Per configuration: M runs, F failures. Report F/M with an exact
  Clopper–Pearson 95% CI, and a one-sided exact binomial test of H0: p ≤ δ. With F = 0, the 95% upper
  bound is 1 − 0.05^{1/M} (≈ 3/M). Required M to detect p₁ > δ with power 1−β: use the exact
  binomial power calculation (normal approximation
  M ≈ [(z_{1−α}√(δ(1−δ)) + z_{1−β}√(p₁(1−p₁)))/(p₁ − δ)]²). The union bound is conservative, so
  observed rates will likely be far below δ. Also run **stress configurations** (large nominal δ;
  deliberate assumption violations) where failures are observable, to show that the test has
  power.
* **Paired cost comparison (RQ3).** Same instance and common random numbers across strategies.
  Per instance, the log cost ratio. Report the median + IQR and the geometric mean ratio with a 95%
  cluster-bootstrap CI (resampling instances). Test with the Wilcoxon signed-rank test on log ratios.
  Effect size: Hodges–Lehmann estimate and matched-pairs rank-biserial correlation.
* **Fixed-budget correctness (RQ14).** Paired binary outcomes: McNemar's exact test, with the
  difference in proportions and a paired-bootstrap CI.
* **Multiple comparisons.** Holm–Bonferroni across regimes × baselines for the confirmatory tests.
  Label everything else exploratory.
* **Descriptives.** mean ± SD for near-Gaussian quantities; median + IQR for costs (expected to be
  heavy-tailed near ties). Always report the 95% CI of the estimator separately from the SD.
* **Hierarchy.** Optionally a mixed-effects model on log cost (strategy fixed effect, instance random
  effect). The bootstrap is the primary analysis.
* **Pre-registration.** Fix k, ε, δ, ladders, primary metric, primary tests and stopping caps before
  running the confirmatory experiments.

---

## 10. REQUIRED FIGURES (Part 24). Include only figures backed by runs

| Figure | Content | Backed by |
|---|---|---|
| 1 | DRQR architecture: classical stage → certificates → critical pair → level choice → refinement → stop | method (no data) |
| 2 | Decision-relevance illustration (box, certificates; the 3-molecule σ-rule counterexample) | theory [Lean ✓] |
| 3 | Uniform vs adaptive allocation: per-candidate shots vs distance to the boundary | EXP-06 |
| 4 | Refinement trace: A(t) size and intervals over rounds for one instance | EXP-06 |
| 5 | Boundary gap vs cost (log–log), all strategies | EXP-07 |
| 6 | n vs cost/n and overhead share | EXP-08 |
| 7 | Noise strength vs correctness and cost | EXP-09 |
| 8 | False-certification rate vs δ with CP intervals, including stress controls | EXP-04 |
| 9 | Ablation forest plot (log cost ratio, 95% CI) | EXP-10 |
| 10 | Worst case: equal-gap and tie regimes (negative results) | EXP-07/H |

---

## 11. REQUIRED TABLES (Part 25). No numbers until runs exist

1. Notation. 2. Theoretical guarantees with assumptions and Lean names (§3.1). 3. Simulation
configuration (§6.1). 4. Instance families and characteristics (n, k, gap distribution, ladder).
5. Baselines and their settings (§7). 6. Main results (paired cost ratios, correctness, CIs).
7. Ablations. 8. Tests, effect sizes, corrected p-values. 9. Resource requirements (qubits, depth,
shots, wall-clock, memory per level). 10. Limitations (§13.4).

---

## 12. NOVELTY AUDIT (Parts 26–27)

The references below are well-known works. Bibliographic details and the **exact overlap with DRQR
are NOT VERIFIED here**: the authors must read them and perform a systematic search before claiming
novelty.

| Prior work (area) | What it does | What DRQR does | Genuine difference | Evidence |
|---|---|---|---|---|
| Bechhofer (1954), indifference-zone ranking & selection | Sample sizes to select the best population within an indifference zone | ε-tolerant top-k certification | Largely **none** conceptually; DRQR adds multi-fidelity with bias floors | NOT VERIFIED |
| Even-Dar, Mannor, Mansour (2006), action elimination | Fixed-confidence best-arm identification by eliminating arms whose CIs separate | Certificates = elimination of candidates whose CIs separate from the boundary | Core mechanism is the **same idea** | NOT VERIFIED |
| Kalyanakrishnan et al. (2012), LUCB | Top-k identification sampling the critical pair (weakest insider, strongest outsider) | DRQR's step 3 is exactly an LUCB-type critical pair | **None** in the sampling rule | NOT VERIFIED |
| Kaufmann, Cappé, Garivier (2016), complexity of best-arm identification | Instance-dependent lower bounds for fixed-confidence identification | DRQR has no lower bound yet | DRQR is **behind** on theory | NOT VERIFIED |
| Kandasamy et al. (2016), multi-fidelity bandits | Cheaper low-fidelity arms with bounded bias relative to the top fidelity | Fidelity ladder with bias floors and costs | Need to check whether bias floors *at the top level* plus certified top-k are covered. Possibly small difference | NOT VERIFIED |
| Darling & Robbins (1967); Howard et al. (2021), confidence sequences | Time-uniform confidence sequences valid under optional stopping | Union-bound risk splitting for anytime validity | DRQR uses a **weaker** tool | NOT VERIFIED |
| Frazier, Powell, Dayanik (2008), knowledge gradient / value of information | Myopic VoI allocation for ranking & selection | DRQR uses logical flippability, not VoI | Different criterion (binary vs expected value); not obviously better | NOT VERIFIED |
| Kübler et al. (2020), iCANS; Arrasmith et al. (2020), Rosalin | Adaptive shot allocation for variational optimisation | Adaptive shots for a *downstream decision* | Different objective (decision vs gradient), same principle | NOT VERIFIED |
| Wecker, Hastings, Troyer (2015) and others on measurement cost | Shot allocation across Hamiltonian terms | DRQR takes s_ℓ as given | Orthogonal; could be combined | NOT VERIFIED |
| Huang, Kueng, Preskill (2020), classical shadows | Sample-efficient estimation of many observables | Not used | Orthogonal | NOT VERIFIED |
| Brassard et al. (2002), amplitude estimation | 1/ε estimation with coherent access | Not used | Possible quantum-specific extension | NOT VERIFIED |
| Multi-fidelity active learning / BO in drug discovery | Cheap vs expensive oracles for property optimisation | Certified top-k with explicit bias floors | Unknown: **systematic search required** | NOT VERIFIED |

**Nature of the novelty (honest):** *methodological/theoretical synthesis*. It combines
fixed-confidence top-k identification with bias-floored multi-fidelity quantum estimators and an
exact flippability characterisation, instantiated for quantum-chemistry screening. It is **not**
algorithmic novelty in the sampling rule (that rule is LUCB). It is **not** empirical (no data). It
is **not** a quantum advantage.

**Stress test.**

| Criticism | Valid? | Evidence that would answer it | What to add |
|---|---|---|---|
| "This is just adaptive sampling." | **Largely valid.** | The bias-floored multi-fidelity cost theory (T2/T3), the resolvability frontier, and the level choice as a first-class decision; an empirical gain over single-fidelity LUCB | Theorems T2/T3; LUCB baseline; ladder ablation |
| "It can be implemented entirely classically." | **Valid.** | None refutes it; embrace it | State estimator-agnosticism; make the quantum instantiation (derivation of b_ℓ, s_ℓ, costs) the domain contribution |
| "The quantum component provides no advantage." | **Valid**, and no advantage is claimed | — | Remove every advantage-type wording |
| "Experiments only show simulation efficiency." | Will be valid | Tier Q with realistic ladders; honest limitations | Limitations; no hardware claims |
| "Guarantees rest on unrealistic assumptions." | **Partly valid** (known bias bounds; per-candidate classical coverage) | Calibration-risk theory (T5); assumption-violation experiments showing when guarantees break | T5; H-regime stress tests |
| "The adaptive policy is obvious." | Partly valid | Show that obvious policies (σ-rule) provably fail [Lean ✓] and empirically lose; lower bound T3 | Figure 2 + ablation 1 + T3 |
| "The contribution is incremental." | Valid **today** | T2 + T3 + a rigorous empirical study with negative results | P0/P1 plan |

---

## 13. CLAIM-EVIDENCE MATRIX (Part 31)

| Paper claim | Required evidence | Current evidence | Gap | Action |
|---|---|---|---|---|
| The decision-relevant set is computable exactly | Theorem + algorithm | `canFlip_iff_ambiguous` [Lean ✓] (box evidence) | scope (F2); algorithm not implemented | keep, with scope; implement; unit tests |
| Stopping yields correct top-k w.p. ≥ 1−δ | Theorem + assumptions + empirical check | `false_certification_anytime` [Lean ✓] under A1, A2 | A1 not proven; A2 unrealistic; no runs | T4, T5; EXP-04 |
| DRQR terminates | Theorem | none; F1 shows it may not (ε = 0) | T1 | prove for ε > 0; budget stop |
| Adaptive uses fewer resources than uniform | algorithm-level bound + paired experiments | oracle inequality only [Lean ✓] | T2; EXP-06 | weaken to "oracle" until then |
| Savings grow with gap heterogeneity | experiment over controlled heterogeneity | F7 [Lean ✓] (equal gaps ⇒ no saving) | EXP-07 | test |
| Cheapest sufficient level is optimal | theorem with realistic costs | single-level, per-shot cost [Lean ✓] | setup costs; multi-level | T9 |
| Robust to noise | noise sweeps | none | EXP-09 | delete until shown |
| Scales to large libraries | scaling study | none | EXP-08 | delete; report the tested range only |
| Relevant to drug discovery | end-to-end realistic evaluation | none; Tier Q is a proxy | fundamental | frame as methodology; list as a limitation |
| Quantum advantage / speedup | — | none | — | **delete** |
| Prior drafts' benchmark numbers | runs | none | — | **delete** |

### 13.1 Abstract audit (Part 35)

There is **no DRQR abstract**. The drafts' abstracts claim: benchmarking improvements (**no
evidence**), a proof of QMA-hardness of electronic structure (a known result, misused), NISQ
compatibility/robustness (**no evidence**), and NV-centre experimental validation (**no
evidence**). All of these must go.

A defensible abstract *after* the P0/P1 work could read as follows. Bracketed items must be filled
from actual runs or deleted.

> *Quantum refinement of candidate scores in virtual screening is expensive, yet most candidates'
> screening decisions do not depend on it. We formalise decision-aware refinement for top-k
> selection: given per-candidate confidence intervals, we characterise exactly which candidates
> can still change the selection, give a stopping rule whose probability of certifying a wrong
> selection is at most δ at any data-dependent stopping time, and model quantum refinement levels by
> an irreducible bias and a shot-noise term, which yields exact minimal shot counts, a
> resolvability frontier and the cheapest sufficient level per candidate. [We bound the cost of the
> resulting algorithm by an instance-dependent quantity and show a matching lower bound up to
> ⟨factors⟩.] The definitions and theorems are machine-checked in Lean 4. In simulation [Tier S:
> synthetic instances; Tier Q: small-molecule Hamiltonians with statevector reference], DRQR
> [reduces/does not reduce] the primary cost relative to uniform refinement by [median, 95% CI] when
> decision gaps are heterogeneous. It gives no benefit when gaps are homogeneous or tied, and the
> empirical false-certification rate was [F/M, CP CI]. All results are simulation-only; no quantum
> advantage is claimed.*

### 13.2 Introduction audit (Part 36)

The drafts' introductions answer "what problem" and "why important" generically ("quantum
computing will transform…"). They do **not** state a precise gap or what is and is not demonstrated.
The DRQR introduction must answer, in order: (1) uniform quantum refinement wastes budget on
decisions that are already determined; (2) quantum evaluations are expensive, biased and noisy;
(3) uncertainty thresholds provably cannot identify decision relevance [Lean ✓], and bandit
methods ignore bias floors and level choice; (4) gap: certified, bias-aware, multi-fidelity
decision refinement; (5) DRQR; (6) exactly which theorems are proved (§3.1); (7) exactly which
simulations were run; (8) explicitly, no hardware, no advantage, a proxy chemistry tier.

### 13.3 Contribution list (Part 37). Only what will actually be delivered

* **Theoretical:** exact flippability characterisation (box evidence) and its limits (ties, joint
  evidence); anytime false-certification bound; bias-floored ladder theory (impossibility, exact
  shots, cheapest level); [T2/T3 cost bounds, once proved]; machine-checked proofs.
* **Algorithmic:** DRQR loop with per-candidate risk indexing, ε-contract (T6) and alarms.
* **Experimental:** [once done] paired, pre-registered simulation study including negative regimes.
* **Reproducibility:** open code, configs, raw outputs, Lean project. (This is not a scientific
  contribution and must not be listed as one.)

### 13.4 Limitations section (Part 38). Draft text

Simulation only; no hardware execution. Statevector limits restrict Tier Q to small molecules, so
no drug-scale system is evaluated. Guarantees assume valid per-candidate intervals: known bias
bounds, bounded or sub-Gaussian shot noise and fresh samples. Estimated bias bounds carry
uncalibrated risk unless T5 is done. The noise models are simplified. Ground truth is a
reference level of theory, not experimental affinity. Results depend on the classical candidate
generator and its calibration. Adaptation overhead can erase savings for small n or homogeneous
gaps, and exact ties are never certified. The decision layer is estimator-agnostic and would apply
unchanged to classical multi-fidelity estimators. Findings hold only within the tested range of
n, noise and ladders.

### 13.5 Recommended manuscript structure (Part 34)

1 Introduction · 2 Related work (ranking & selection, best-arm identification, multi-fidelity
bandits, confidence sequences, quantum measurement allocation) · 3 Problem formulation
(fixed-confidence top-k with a biased multi-fidelity oracle) · 4 Decision-relevance theory ·
5 Fidelity-ladder theory · 6 DRQR algorithm · 7 Guarantees (correctness, anytime, termination, cost
bounds) · 8 Resource model · 9 Experimental methodology (pre-registration) · 10 Results ·
11 Ablations, robustness and **negative results** · 12 Discussion (including classical equivalence)
· 13 Limitations · 14 Reproducibility and formal verification · 15 Conclusion. The corrections to
the earlier drafts belong in an appendix, or should be dropped.

---

## 14. FORMAL VERIFICATION AUDIT (Part 23)

Build status: `lake build` succeeds for all modules. `rg sorry` finds nothing. `#print axioms` for
the main theorems reports only `propext`, `Classical.choice` and `Quot.sound`.

| Theorem | Formalized? | Compiles? | Assumptions explicit? | Corresponds to paper theorem? |
|---|---|---|---|---|
| `canFlip_iff_ambiguous` | Yes | Yes | Yes (WellFormed) | Yes, **only** for box evidence and inclusive ties; the paper must say so |
| `decision_certified` | Yes | Yes | Yes | Yes |
| `ambiguous_mono` (+ `certainIn_mono`, `certainOut_mono`) | Yes | Yes | Yes (Refines = nesting) | Yes, if the paper says "intersected intervals" |
| `no_ambiguous_of_gap` | Yes | Yes | Yes | Yes (sufficient condition) |
| `certainIn_sound`, `certainOut_sound`, `certainInTol_sound` | Yes | Yes | Yes | Yes |
| `level_cannot_resolve`, `bias_floor` | Yes | Yes | Yes | Yes, given the half-width **model** (the concentration inequality is not formalised) |
| `resolves_iff`, `resolves_iff_minShots`, `minShots_antitone` | Yes | Yes | Yes | Yes (model) |
| `cheapest_level_optimal` | Yes | Yes | Yes | Only single-level plans with per-shot cost |
| `adaptive_le_uniform` | Yes | Yes | Yes | Oracle allocation only, **not** the algorithm |
| `false_certification_le` | Yes | Yes | Yes | Finite horizon |
| `anytime_budget_sum`, `anytime_budget_le` | Yes | Yes | Yes | Arithmetic lemma |
| `false_certification_le_tsum`, `false_certification_anytime` (new) | Yes | Yes | Yes (A1 encoded as `P (Good r)ᶜ ≤ δ_r`) | Yes, the anytime claim; A1 itself is not proved |
| `boundary_tie_always_ambiguous` (new) | Yes | Yes | Yes | Limitation theorem |
| `ambiguous_not_canFlip_joint` (new) | Yes | Yes | Yes | Scope counterexample |
| `illformed_box_contradictory_certificates` (new) | Yes | Yes | Yes | Alarm justification |
| `width_shrink_not_refinement` (new) | Yes | Yes | Yes | Scope counterexample |
| `halfWidth_antitone_shots`, `higher_fidelity_not_narrower` (new) | Yes | Yes | Yes | Monotonicity section |
| `minShots_unbounded_near_floor`, `adaptive_eq_uniform_of_equal_gaps` (new) | Yes | Yes | Yes | Worst case / no-benefit |
| `eps_stop_sandwich`, `eps_stop_can_select_all` (new) | Yes | Yes | Yes | ε-output semantics |
| `qubo_to_ising`, `qubo_to_ising_upper` | Yes | Yes | Yes | Draft correction only |
| Draft counterexamples (`posterior_variance_can_increase`, `variance_only_tail_bound_fails`, `uncertainty_threshold_not_decision_relevant`, `figure4_gap_not_sufficient`, `qubo_spin_map_sign_flip`, `ranking_stability(_tight)`, `expected_posterior_variance_le`) | Yes | Yes | Yes | Draft critique |
| Hoeffding / conditional validity (A1) | **No** | — | — | Assumption |
| Bias-bound validity (A2) | **No** | — | — | Assumption (physics) |
| O(n log n) certificate computation | **No** | — | — | Algorithmic claim; NOT VERIFIED |
| Doubling overhead (16/3) (§3.6) | **No** | — | — | [hand] |
| Top-k QUBO penalty coefficients (§3.8) | **No** | — | — | [hand] |
| DRQR loop termination / cost (T1–T3) | **No** | — | — | Missing |

"Formalization exists" means the *stated* Lean proposition is proved. Whether it matches the
paper's sentence is judged in the last column. The mismatches there must be fixed in the prose.

---

## 15. REPRODUCIBILITY AUDIT (Part 22)

| Item | Present? |
|---|---|
| Source code (DRQR, baselines, generators) | **No** |
| Environment file / requirements (pinned) | **No** (Lean toolchain only) |
| README with exact commands | Partial (Lean only) |
| Configuration files (per experiment) | **No** |
| Random seeds | **No** |
| Experiment scripts | **No** |
| Data-generation scripts | **No** |
| Raw outputs | **No** |
| Processed results | **No** |
| Plotting / figure-generation scripts | **No** |
| Tables generated from data | **No** |
| Theorem/formalization files | **Yes** (`RequestProject/*.lean`, builds) |
| Exact experiment commands | **No** |

Target layout: `drqr/` (library), `baselines/`, `generators/`, `configs/*.yaml` (one per
experiment, including seeds), `scripts/run_EXP-XX.*`, `results/raw/` (append-only, one file per
run with config hash), `results/processed/`, `figures/` and `tables/` (generated only by
`scripts/make_figures.*`), `formal/` (the Lean project), `environment` lock file, and `REPRODUCE.md`
with one command per figure/table. Every number in the paper must be traceable to a config hash
and a raw file.

---

## 16. Q1 REVIEWER ATTACK (Part 28)

**Reviewer A (quantum computing/theory).**
*Major:* the quantum part is an abstract (b, s, c) triple with no protocol; VQE optimisation cost
and non-convergence bias are ignored; b_ℓ is assumed known; the binding-energy target combines
three energies (3b, not b); no amplitude-estimation or measurement-grouping analysis; hence no
quantum-specific result. *Minor:* Hoeffding scale s = Λ holds only for importance-sampled Pauli
terms; covariances are missing in the variance formula; "fidelity" is used ambiguously.
*Missing theory:* T2, T3, T5, T10. *Likely rejection reason:* "quantum terminology on a classical
bandit."

**Reviewer B (ML/experimental methodology).**
*Major:* no experiments; there must be no single-run results; a paired design with CIs is needed;
the fairness of the uniform baseline (oracle vs round-robin); the fixed-confidence vs fixed-budget
confusion; the union-bound guarantee makes the empirical false-certification test uninformative
without stress controls; LUCB and multi-fidelity-bandit baselines are missing; no negative regimes.
*Reproducibility:* nothing exists. *Likely rejection reason:* "no empirical evidence; the drafts'
numbers are unsupported."

**Reviewer C (novelty/significance).**
*Major:* novelty vs ranking & selection, LUCB and multi-fidelity bandits is unclear; the theorems
are elementary; Lean verification of simple statements is not by itself a contribution; the
drug-discovery relevance is undemonstrated (Tier Q is a toy). *Likely rejection reason:*
"incremental."

**Editor consolidation.** Required for reconsideration: (1) an algorithm-level cost bound, ideally
with a lower bound; (2) explicit positioning as multi-fidelity fixed-confidence top-k
identification with a quantum instantiation; (3) a pre-registered simulation study with LUCB,
uniform and σ-rule baselines, paired statistics and negative regimes; (4) removal of all
unsupported and advantage claims and of QAOA/CVaR/QMA; (5) a full reproducibility package.

---

## 17. P0/P1/P2/P3 ACTION PLAN (Parts 39–40)

### 17.1 Readiness scorecard

| Dimension | Evidence | Status | Required action |
|---|---|---|---|
| Novelty | Synthesis over LUCB/multi-fidelity; not verified by literature search | CRITICAL GAP | Systematic search; T2/T3; honest positioning |
| Theory | 41 machine-checked, mostly elementary results; no algorithm-level theorem | NEEDS SUBSTANTIAL WORK | T1–T6 |
| Algorithm | Pseudocode only; ε-output and alarms missing | NEEDS SUBSTANTIAL WORK | Implement; T6; alarms |
| Experiments | none | CRITICAL GAP | EXP-01…EXP-13 |
| Statistics | none | CRITICAL GAP | §9 plan, pre-registration |
| Baselines | listed only | CRITICAL GAP | §7 |
| Ablations | none | CRITICAL GAP | §8 |
| Scalability | none | CRITICAL GAP | EXP-08 |
| Reproducibility | Lean only | NEEDS SUBSTANTIAL WORK | §15 layout |
| Writing | No DRQR manuscript; drafts contain invalid claims | CRITICAL GAP | Write only after P0/P1 |
| Limitations | Drafted here (§13.4) | NEARLY READY | Update with real results |

### P0 — MUST FIX BEFORE ANY FURTHER WRITING

| Task | Why | Input | Output | Acceptance criterion | Difficulty | Depends on |
|---|---|---|---|---|---|---|
| P0.1 Delete all unsupported numbers and claims (benchmarks, advantage, QMA, CVaR, NV, QAOA) | Integrity | drafts | clean claim list | Every remaining claim appears in the §13 matrix with evidence | Low | — |
| P0.2 Fix the problem statement: fixed-confidence top-k identification with a biased multi-fidelity oracle; inclusive-tie semantics; ε-output contract (T6) | F1, F9 | §3 | formal problem section | Output size and tie rule defined; ε > 0 or a budget stop mandatory | Low–Medium | — |
| P0.3 Scope `canFlip_iff_ambiguous` to box evidence; add intersection and an empty-intersection alarm to the algorithm | F2–F4 | Lean results | revised algorithm | Algorithm text matches the Lean hypotheses | Low | P0.2 |
| P0.4 Replace global-round risk indexing with per-candidate indexing | κ inflation | §3.6 | revised algorithm | Covered by the countable theorem after re-indexing | Low | P0.2 |
| P0.5 Systematic literature search (bandits, R&S, multi-fidelity, quantum shot allocation) | Novelty may collapse | databases | related-work matrix | Each §12 row VERIFIED or removed | Medium | — |

### P1 — MUST COMPLETE FOR A DEFENSIBLE Q1 SUBMISSION

| Task | Why | Input | Output | Acceptance criterion | Difficulty | Depends on |
|---|---|---|---|---|---|---|
| P1.1 T1 termination (ε > 0) | Algorithm correctness | revised algorithm | theorem (Lean preferred) | proof compiles or is fully written | Medium | P0.2–P0.4 |
| P1.2 T2 cost upper bound | Core efficiency claim | same | theorem | explicit constants, stated assumptions | High | P1.1 |
| P1.3 T3 lower bound | Novelty and significance | model | theorem | matches T2 up to stated factors | High | P0.2 |
| P1.4 T4 conditional validity; T5 calibration risk | Guarantee realism | — | lemmas | assumptions A1–A2 discharged or budgeted | Medium | — |
| P1.5 Implement DRQR plus all §7 baselines, with unit tests against the Lean definitions (e.g. brute-force flippability on small n) | Evidence | P0 | code | tests pass; flippability agreement on all small cases | Medium | P0 |
| P1.6 EXP-01…EXP-11 (§18) | Evidence | code | raw results | each experiment's acceptance criterion | High | P1.5 |
| P1.7 Statistical analysis (§9) | Validity | results | tables and figures | pre-registered tests executed | Medium | P1.6 |
| P1.8 Reproducibility package (§15) | Q1 requirement | all | repository | fresh-clone rerun reproduces every figure and table | Medium | P1.6 |

### P2 — STRONGLY RECOMMENDED

T7 (joint/pairwise-difference evidence; potentially the most chemistry-relevant extension); T9
(setup costs, multi-level plans); T10 (binding-energy propagation); confidence sequences with
sample reuse (ablation 13); a VoI/knowledge-gradient baseline; Tier Q with a simulated noise model
and mitigation; strict-k tie-breaking (T8).

### P3 — OPTIONAL POLISH

Amplitude-estimation level (as discussion or extension); tiered cutoffs; an interactive trace
figure; formalising the O(n log n) certificate algorithm and the 16/3 halving bound in Lean.

### 17.2 Final research gap (Part 41)

1. **Theory complete:** the static decision layer, the ladder model and the anytime union-bound
   guarantee, plus limitation theorems (§3.1).
2. **Theory remaining:** T1–T6 mandatory; T7–T10 recommended.
3. **Simulation complete:** none.
4. **Simulation remaining:** all of §6.
5. **Mandatory experiments:** EXP-02 (oracle validation), EXP-03 (detector), EXP-04 (guarantee incl.
   stress), EXP-06 (main paired comparison), EXP-07 (gap/tie/negative), EXP-08 (scaling),
   EXP-10 (ablations 1, 3, 4, 7, 12).
6. **Optional experiments:** Tier Q noise-model sweep beyond the minimum, confidence sequences,
   VoI baseline, amplitude-estimation discussion.
7. **Most important missing theorem:** the instance-dependent cost bound for the realisable
   algorithm (T2), with the lower bound (T3).
8. **Most important missing experiment:** the paired DRQR vs round-robin-uniform vs single-fidelity
   LUCB comparison across controlled gap heterogeneity, including equal-gap and tie regimes.
9. **Missing baseline:** single-fidelity LUCB / successive elimination.
10. **Missing ablation:** removing the fidelity ladder (single-level DRQR). It tests the only
    ingredient beyond standard top-k identification.
11. **Missing statistical analysis:** paired cluster-bootstrap cost ratios with Holm correction,
    and Clopper–Pearson false-certification tests with stress controls.
12. **Claim that must be removed:** every benchmark number from the drafts and every
    quantum-advantage or speedup wording. Also "adaptive never costs more than uniform" as a claim
    about the algorithm.
13. **Claim that can be strengthened after new evidence:** "DRQR reduces the primary cost relative
    to uniform refinement in heterogeneous-gap regimes", with a CI; and "near-optimal", if T2/T3
    are proved.
14. **Strongest defensible novelty claim:** a certified, bias-aware, multi-fidelity decision layer
    for quantum-refined top-k screening, with an exact characterisation of decision relevance and
    machine-checked guarantees, plus (after T2/T3) instance-optimal cost.
15. **What a skeptical reviewer attacks first:** "This is LUCB with fidelities; the quantum part is
    irrelevant."
16. **Single weakness that could cause rejection:** no empirical evidence combined with elementary
    theory. Either alone is survivable; both together are not.
17. **Sequence from today:** see §18 and §19.

---

## 18. EXACT EXPERIMENT EXECUTION ORDER (Parts 32–33)

Numbers of instances and repetitions are fixed by the EXP-01 pilot power analysis. They are **not**
chosen here.

| ID | Task | Inputs | Outputs (stored) | Repetitions | Metrics | Acceptance criterion |
|---|---|---|---|---|---|---|
| EXP-00 | Pre-register k, ε, δ, ladders, primary metric and tests | this audit | `prereg.md` (hash-stamped) | — | — | committed before EXP-05 |
| EXP-01 | Implement DRQR, baselines and generators; unit tests vs Lean definitions; pilot for power analysis | P0 decisions | code; `tests/`; `pilot/` | pilot only | runtime, variance | all tests pass; brute-force flippability = ambiguity on all enumerated small box instances; sample sizes computed |
| EXP-02 | Validate the oracle and the ladder: Tier S coverage; Tier Q statevector vs exact diagonalisation, calibration of b_ℓ and s_ℓ on a calibration split | generators; molecules (TBD) | `results/raw/exp02/` | per pilot | coverage; measured bias | empirical interval coverage ≥ nominal within CP uncertainty on held-out data; feasibility limits recorded |
| EXP-03 | Validate the ambiguity detector (RQ1), including joint-evidence over-refinement | Tier S | `exp03/` | from EXP-01 | agreement; over-refinement | 100% agreement under box evidence (a deterministic property; any mismatch is a bug) |
| EXP-04 | Validate certification (RQ11), nominal and stress | Tier S (+Q) | `exp04/` | M from power analysis | F/M, CP CI | nominal: rate consistent with ≤ δ (one-sided exact test not rejected after Holm); stress: violations detected when A1/A2 are broken |
| EXP-05 | Run the uniform baselines (U-RR, U-FB, U-oracle) | instances | `exp05/` | as planned | cost; correctness | complete logs for all instances |
| EXP-06 | Run DRQR, single-fidelity DRQR, LUCB, σ-rule, random, classical-only (paired, common random numbers) | same instances | `exp06/` | as planned | cost ratio; correctness | primary test executed as pre-registered, whatever the outcome |
| EXP-07 | Gap regimes A–D and H (near ties, exact ties, equal gaps) | controlled generators | `exp07/` | as planned | cost vs gap; termination; \|S\| | negative regimes reported; exact-tie non-termination confirmed (F1) |
| EXP-08 | Scaling in n (Tier S) and qubits (Tier Q, feasible range) | grid (TBD by pilot timing) | `exp08/` | as planned | cost/n; overhead; memory; wall-clock | no extrapolation; the range is stated |
| EXP-09 | Noise sweeps (shot noise, simulated gate/readout noise, bias strength) | Tier Q noise models; Tier S | `exp09/` | as planned | correctness; cost; coverage | b_ℓ recalibrated per noise level; coverage reported |
| EXP-10 | Ablations 1–13 (§8) | code flags | `exp10/` | as planned | paired log cost ratio | each ablation reported with CI |
| EXP-11 | Statistical analysis (§9) | raw results | `results/processed/`, `tables/` | — | CIs, tests, effect sizes | script-generated; Holm applied |
| EXP-12 | Generate figures and tables | processed results | `figures/`, `tables/` | — | — | a fresh-clone regeneration matches byte-for-byte or within a documented tolerance |
| EXP-13 | Predicted saving C\*(μ) vs realised (RQ13) | EXP-06 logs | `exp13/` | — | calibration plot | reported, whatever the agreement |

---

## 19. FINAL SUBMISSION CHECKLIST

* [ ] All draft numbers and advantage/speedup/QMA/CVaR/QAOA/NV claims removed (P0.1).
* [ ] Problem statement with tie semantics, ε-output contract and budget-stop semantics (P0.2, T6).
* [ ] Algorithm with intersection, alarms and per-candidate risk indexing (P0.3, P0.4).
* [ ] Literature search completed; §12 rows verified (P0.5).
* [ ] T1 termination, T2 cost bound, T3 lower bound, T4/T5 assumptions discharged (P1.1–P1.4).
* [ ] Lean project builds; the theorem table maps each paper theorem to a Lean name and states
      the mismatches.
* [ ] Code, baselines and unit tests against the Lean definitions (P1.5).
* [ ] EXP-00…EXP-13 executed with pre-registration; negative regimes included.
* [ ] Paired statistics with CIs, effect sizes and Holm correction; no single-run results.
* [ ] Every figure/table regenerated from raw data by script; config hashes logged.
* [ ] Limitations section updated with actual ranges and failures.
* [ ] Abstract and conclusion: every sentence maps to a row of the claim-evidence matrix.
* [ ] Explicit statements: simulation-only; no hardware; no quantum advantage; the decision layer
      is estimator-agnostic.

### Shortest path from the current state to a defensible submission

1. **Now:** P0.1–P0.4 (one pass over the method definition; no new experiments needed).
2. **In parallel:** P0.5 literature search. If LUCB/multi-fidelity work already covers bias floors
   with certified top-k, pivot the contribution to T7 (pairwise-difference evidence with shared
   quantum bias), which is likely more domain-specific.
3. Implement and unit-test (EXP-01), then validate the oracle and ladder (EXP-02).
4. Pre-register (EXP-00), then run EXP-03 → EXP-10.
5. **In parallel with step 4:** prove T1, then T2. Attempt T3.
6. EXP-11 → EXP-13, then assemble the reproducibility package.
7. Only then write the manuscript in the §13.5 structure, filling the §13.1 abstract template with
   real numbers or deleting the corresponding clauses.
