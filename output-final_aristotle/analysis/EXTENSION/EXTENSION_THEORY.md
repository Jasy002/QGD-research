# EXTENSION_THEORY

All statements here are either (i) proved in Lean in `RequestProject/ExtensionTheory.lean` (namespace `DRQR.Ext`,
no `sorry`, standard axioms only — `EXTENSION_LEAN_AUDIT.md`), (ii) frozen earlier theorems that are cited, or
(iii) propositions proved here in prose and **labelled as such**. Nothing is a conjecture presented as a result.
**None of these results is a new conformal-prediction theorem.** Each is elementary. Its role is to fix exactly what
an extension can and cannot guarantee.

Notation. A formula graph `G` has edges `e = (i, k)`. The approximate gap is `δ̂_e`, the reference gap is `δ_e`
(G4(MP2) unless stated), and the differential error is `s_e = |δ̂_e − δ_e|`. The frozen scale is `σ̂_e`, the
normalised score is `r_e = s_e/σ̂_e`, and the graph score is `R_G = max_{e∈G} r_e`. The frozen threshold `q_GM` is
the rank-`⌈(n+1)(1−α)⌉` value among the `n = 143` calibration graph scores. The edge bound is `d_e = σ̂_e q_GM`, and
the edge is certified iff `|δ̂_e| > d_e`. `P` is the calibration law of formula graphs and `Q` the deployment law.

---

## T1. Shift-aware certification

**Definitions.** `P` and `Q` are laws of the graph data. The *coverage event* is `C = {R_G ≤ q}`.

**T1a (impossibility; Lean `arbitrary_shift_impossible`).**
*Assumptions:* any certification rule `cert(x)` that certifies the sign of `g(x)` for at least one `x₀` with
`g(x₀) ≠ 0`. *Statement:* there is a probability law `Q` (a Dirac mass at `(x₀, −g(x₀))`) under which the rule
certifies wrongly with probability 1. *Proof:* the rule's output depends only on `x`, and `Q` puts all its mass on
a reference gap of the opposite sign (Lean: `Measure.dirac_apply_of_mem`). *Tightness:* the result is attained
exactly (probability 1). *Relationship:* this is the standard observation behind every "beyond exchangeability"
result (e.g. Barber et al. 2023; Tibshirani et al. 2019 need a known likelihood ratio). *Interpretation:* no
certificate is safe under an unrestricted change of chemistry. The PAF64 coverage of 0.875 cannot be "fixed"
without an assumption that links `Q` to `P`.

**T1b (the additive form, derived; Lean `shift_coupling_bound`, `shift_coupling_coverage`).**
*Assumptions:* on one probability space there is a calibration-law score `R^P` and the deployment score `R^Q`
(a coupling), with `μ(R^P > q) ≤ α` and `μ(|R^Q − R^P| > ε) ≤ ρ`. This is a Lévy–Prokhorov-type ball of radius
`(ε, ρ)`. *Statement:* `μ(R^Q > q + ε) ≤ α + ρ`. Equivalently, the widened edge bound
`|b_i − b_k| ≤ σ̂_e (q + ε) = d_cal(e) + σ̂_e ε` holds simultaneously on the deployed graph with probability
`≥ 1 − α − ρ`. *Proof:* `{R^Q > q+ε} ⊆ {R^P > q} ∪ {|R^Q − R^P| > ε}` and a union bound. *Tightness:* the union
bound is attained when the two events are disjoint (the same construction as T3b). *Counterexample without the
assumption:* T1a. *Relationship:* this is the elementary core of the Lévy–Prokhorov robust conformal analysis of
Aolaritei et al. (2025); the `(ε, ρ)` parametrisation and the `q_{1−α+ρ} + ε` form are theirs. Nothing new is
claimed. *Interpretation:* the candidate `d_cal(e) + Δ_shift(e)` is valid only with `Δ_shift(e) = σ̂_e ε`, and then
only at the reduced level `1 − α − ρ`. **Neither `ε` nor `ρ` is identifiable from the calibration data.** It can be
estimated only from labelled deployment data, and with such data one could simply recalibrate.

**T1c (bounded density ratio; Lean `density_ratio_transfer`; TV version frozen as `DRQR.S2.coverage_transfer`).**
If `Q(A) ≤ w P(A)` for all events, then `Q(miss) ≤ w α`. For total variation `ρ`, `Q(miss) ≤ α + ρ`. This is tight
(restrict `P` to the miss event). *Interpretation:* bounded ratios need **support overlap**. For X1 and X3 every
graph has more heavy atoms (10–35) than any calibration graph (≤ 9), so no finite `w` exists. The empirical
counterpart is the separability of the density-ratio classifier: training accuracy 1.000 on X1A and X3A
(`results/ext_results.json → info.B_w`).

---

## T2. Conditional chemical coverage

**Definitions.** Take a partition of graphs into pre-specified groups `g`. *Marginal coverage* is
`P(C) ≥ 1−α`. *Group-conditional coverage* is `P(C | g) ≥ 1−α` for every `g`. *Pointwise conditional coverage* is
`P(C | X = x) ≥ 1−α` for almost every covariate value `x`.

**T2a (Mondrian ⇒ marginal; Lean `mondrian_marginal`).** If every group satisfies
`P(miss ∩ g) ≤ α P(g)` and the groups are disjoint, then `P(miss) ≤ α`. *Proof:* countable additivity over the
finite partition (`measure_biUnion_finset`).

**T2b (marginal ⇏ group; Lean `marginal_not_groupwise`).** Take 40 graphs, of which 4 (10 %) form a rare family,
and put the 2 misses in the family: marginal coverage is 0.95 while the family's coverage is 0.5.

**T2c (group-wise validity of the Mondrian max-score threshold; frozen theorem, re-used).** Assume the formula
graphs are exchangeable *within* group `g` (for example i.i.d. graphs, conditioning on a covariate-defined group).
Then the frozen `DRQR.S1.graph_max_simultaneous_coverage`, applied to the calibration graphs of `g`, gives
`P(all edges of a new group-`g` graph covered | g) ≥ 1 − α`. No new proof is needed.

**T2d (small-group impossibility; Lean `conformal_rank_exceeds`).** If `(n_g + 1) α < 1` the conformal rank exceeds
`n_g`, so the threshold is `+∞`. At `α = 0.05` a group needs `n_g ≥ 19` calibration graphs; with the edge-group
split at `α/2` it needs `n_g ≥ 39`.

**Pointwise conditional coverage is impossible** in finite samples for non-atomic covariates unless the intervals
are infinite on a set of positive probability (Vovk 2012; Lei & Wasserman 2014; Foygel Barber et al. 2021). This is
cited, not re-proved.

**Strongest feasible relaxation:** Mondrian (pre-specified, disjoint groups) or the finite-dimensional class
coverage of Gibbs, Cherian & Candès (2023/2025). **Trade-off:** each group is calibrated on `n_g` rather than `n`
graphs, so (i) small groups give `+∞` (T2d), and (ii) the calibration-conditional coverage of a group threshold is
Beta(`k_g`, `n_g+1−k_g`)-distributed. It is much more variable for `n_g ≈ 20–40` than for `n = 143`. For example,
the probability that a threshold with `n_g = 24` has true coverage below 0.85 is `0.85^24 = 0.020`.

---

## T3. Reference-uncertainty composition

**Definitions.** Take the approximate gap `δ̂`, the G4(MP2) gap `δ_ref` and a target gap `δ*`. The target is
either B (a higher-level reference such as W1-F12) or C (the unknown exact value). The model error is
`|δ̂ − δ_ref|`, the reference error is `|δ_ref − δ*|` and the total ordering error is `|δ̂ − δ*|`.

**T3a (Lean `reference_composition`).** For any joint law, and with **no independence assumption**,
`μ(|δ̂ − δ*| > a + b) ≤ μ(|δ̂ − δ_ref| > a) + μ(|δ_ref − δ*| > b)`. Deterministically,
`|δ̂−δ*| ≤ |δ̂−δ_ref| + |δ_ref−δ*|` (triangle inequality).

**T3b (tightness; Lean `composition_tight`).** Take 20 equally likely cases, with the model failure in case 0 and
the reference failure in case 1. Each part fails with probability 1/20 and the sum fails with probability 2/20.
Calibrating both parts at `α` therefore yields `2α`. The split `α_model + α_ref = α` is necessary in the worst case.
Under independence or comonotonicity a smaller composite quantile can hold. It is not guaranteed without a joint
model, and joint calibration requires triples `(δ̂, δ_ref, δ*)` on exchangeable graphs.

**T3c (certification against the target; Lean `certified_sign_vs_target`; frozen deterministic analogue
`DRQR.S1.certify_sound_with_reference_margin`).** If `|δ̂−δ_ref| ≤ a`, `|δ_ref−δ*| ≤ b` and `|δ̂| > a+b`, then
`δ*` has the certified sign.

**T3d (data impossibility; Lean `fifteen_pairs_insufficient`).** A calibrated reference-error bound from the 15
available G4(MP2)/W1-F12 pairs exists only at levels `α_ref ≥ 1/16 = 0.0625 > 0.05`. At any share of `α = 0.05` the
bound is `+∞`. **Target B is therefore not certifiable with calibrated guarantees on the data of this project, and
target C is not addressable at all** (no exact energies). "Total error = model error + reference error" is valid as
a bound (T3a), with failure probabilities added, never as an identity.

---

## T4. Graph-dependent risk

**T4a (Bonferroni is tight from marginal information; Lean `bonferroni_tight`).** For `m ≤ n` there are `m` events,
each of probability `1/n`, whose union has probability `m/n`. A graph-wide bound built only from edge-level
guarantees cannot beat the union bound (frozen `DRQR.E1.bonferroni_graph`).

**T4b (max-score uses joint information; frozen `DRQR.S1.graph_max_simultaneous_coverage`).** The max-score
threshold is valid under graph exchangeability whatever the within-graph dependence. It is tighter than Bonferroni
only to the extent that within-graph scores are dependent.

**Empirical answer to "can molecular graph structure give a meaningfully tighter valid bound than Bonferroni?":
NO on these data.** The within-graph intraclass correlation of `log r` is 0.056 (calibration) and 0.063 (QM9T).
The effective multiplicity `m_eff = graph miss / edge miss` is 7.17 against a mean graph size of 8.37 on the
calibration graphs, and 8.48 against 8.48 on QM9T. The graph-miss rate predicted by independent edges (0.048 /
0.064) matches the observed one (0.042 / 0.066). The Bonferroni/max-score threshold ratio goes from 0.50 at `m = 1`
to 1.33 at `m = 10`, crossing 1 at `m = 7` (`EXTENSION_TABLES.md` Table 5). The frozen finding (no advantage over
Bonferroni) is thus explained: edges within a formula graph are nearly independent after normalisation. No
dependence-aware theorem is proposed.

---

## T5. Decision-constrained certification

**Decision problem.** For each edge the policy chooses CERTIFY (cost `C_approx`, already paid) or ABSTAIN. ABSTAIN
means both endpoints are computed at the reference level (cost `C_reference` per molecule, shared between edges that
share a molecule). `C_calibration` is a one-time cost. The objective is to minimise the number of reference
molecules subject to `P(any wrong certificate in G) ≤ α`.

**T5a (with a fixed calibrated bound the problem is solved exactly; Lean
`certify_all_resolvable_min_evaluations`, `wrong_subset_of_certified_subset`, `sdiff_resolvable_eq_unresolved`).**
Among all policies that certify only resolvable edges (`|δ̂_e| > d_e`), certify-all-resolvable leaves the smallest
set of molecules for the reference, and its wrong-certificate set contains that of every sub-policy. Its risk is
bounded by the graph-max guarantee. Certifying a non-resolvable edge leaves the calibrated guarantee, and T1a-type
laws can then make it wrong. So within the frozen framework the decision-aware policy is **exactly** the frozen
decision rule. There is nothing to optimise.

**T5b (data-adaptive risk allocation is invalid; Lean `adaptive_allocation_invalid`).** Suppose the budget `α` is
redistributed across edges after looking at the approximate gaps, for example greedily to the edges that need the
least level. Take two independent zero-gap edges at nominal `α = 2/20`. The static split certifies wrongly with
probability `39/400 ≤ 40/400`, while the adaptive split does so with probability `76/400`. Empirically, the
adaptive rule (F_adapt) produced 5 wrong certificates on QM9T, against 2 for the frozen rule (`EXTENSION_RESULTS.md`).

**T5c (prose proposition, not formalised in Lean): the pre-data weighted-allocation problem is NP-hard in general
and trivial at the sizes that occur.** Fix in advance the per-edge levels `a_e` needed to certify. They must come
from information independent of the test outcomes, otherwise T5b applies. The problem is then to maximise the
reference cost saved subject to `Σ_{certified} a_e ≤ α`. A molecule is saved only if **all** its incident edges are
certified.
* *(i) Knapsack case.* With vertex-disjoint edges, heterogeneous molecule costs `c` and weights `a_e`, this is
  exactly 0/1 knapsack: item = edge, value = cost of its two molecules, weight = `a_e`. It is weakly NP-hard and
  admits an FPTAS (Ibarra & Kim 1975).
* *(ii) Equal costs, equal weights.* Set `a_e = α/k`, so at most `k` edges are certified. Take a `D`-regular graph.
  A set `S` of `t` molecules is saved with `k = Dt − t(t−1)/2` certified edges iff `S` spans `t(t−1)/2` edges,
  i.e. iff `S` is a clique. Deciding whether `t` molecules can be saved within budget `k` therefore decides CLIQUE on
  regular graphs, which is NP-complete.
* *Relevance.* Frozen formula graphs have at most 10 edges, so exhaustive search over `2^10` subsets is immediate.
  All molecules of one formula have the same size, so cost-proportional weights are equal and the allocation reduces
  to Bonferroni (verified: F_bf ≡ BF, `info.F_bf.identical_to_BF = true`). Complexity is not the obstacle; validity
  (T5b) is.

---

## T6. Cost-aware reference evaluation (graph construction)

Choosing *which pairs* receive reference calculations under a budget `B_ref` is a budgeted edge-selection problem.
It contains the cases of T5c: knapsack (weakly NP-hard, FPTAS) and, with shared molecules, a clique-type
selection (NP-hard in general).
It also changes the graph-construction rule, which is **frozen**, and any selection that uses approximate gaps
inherits the selection issue of T5b. No theorem is proposed. G6 is **not** made a contribution.

---

## Summary

| class | status | formal object |
|---|---|---|
| T1 shift | impossibility + known conditional bound (LP/TV/density ratio) | `arbitrary_shift_impossible`, `shift_coupling_coverage`, `density_ratio_transfer`, frozen `coverage_transfer` |
| T2 conditional | known Mondrian validity; small-group impossibility; marginal ⇏ group | `mondrian_marginal`, `marginal_not_groupwise`, `conformal_rank_exceeds`, frozen `graph_max_simultaneous_coverage` |
| T3 reference | union-bound composition, tight; data impossibility for W1-F12 | `reference_composition`, `composition_tight`, `certified_sign_vs_target`, `fifteen_pairs_insufficient` |
| T4 graph risk | Bonferroni tight from marginal info; empirically no dependence gain | `bonferroni_tight`, frozen `bonferroni_graph`, frozen graph-max theorem |
| T5 decision | exact (trivial) within the framework; adaptive allocation invalid; pre-data weighting NP-hard in general, trivial at graph sizes ≤ 10 (prose) | `certify_all_resolvable_min_evaluations`, `wrong_subset_of_certified_subset`, `adaptive_allocation_invalid` |
| T6 cost-aware graph | not pursued (frozen graph rule; knapsack-hard) | — |
