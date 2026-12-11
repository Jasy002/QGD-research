module

public import RequestProject.S2Theory

/-!
# Extension audit: what can and cannot be added to the Certification Graph

No empirical number enters this file. Nothing here modifies or re-proves the frozen E0/E1/S1/S2 results; the
frozen theorems that already cover a gap are cited, not duplicated:

* union bound over the edges of a graph: `DRQR.E1.bonferroni_graph`;
* total-variation transfer of coverage: `DRQR.S2.coverage_transfer`;
* deterministic reference margin: `DRQR.S1.certify_sound_with_reference_margin`;
* pointwise-tighter bounds need fewer evaluations: `DRQR.S2.evaluations_mono`.

Every statement below is elementary. None of them is a new conformal-prediction theorem; each one pins down the
exact logical content of one step of the extension audit (see `analysis/EXTENSION/EXTENSION_THEORY.md`):

* **G1, shift.** `arbitrary_shift_impossible` (no certification rule is safe under an arbitrary deployment law);
  `shift_coupling_bound` / `shift_coupling_coverage` (the additive "`d_cal + Δ_shift`" form is valid exactly
  when the deployment score is within `ε` of a calibration-law score except on an event of probability `ρ`;
  the price is `α + ρ`); `density_ratio_transfer` (bounded density ratio `w` turns `α` into `w · α`).
* **G2, groups.** `mondrian_marginal` (group-wise validity implies marginal validity);
  `marginal_not_groupwise` (marginal `0.95` is compatible with `0.5` in a 10 % subgroup);
  `conformal_rank_exceeds` (a group or reference set with `(n + 1) α < 1` has an infinite conformal threshold).
* **G3, reference.** `reference_composition` (model error at `a` and reference error at `b` give target error
  at `a + b` with failure probability at most the sum, under any dependence); `composition_tight` (the sum
  cannot be replaced by the larger of the two); `certified_sign_vs_target`.
* **G5, graph-wide.** `bonferroni_tight` (from marginal edge guarantees alone, the union bound is attained).
* **G4/G6, decisions.** `certify_all_resolvable_min_evaluations`, `wrong_subset_of_certified_subset`
  (given a calibrated bound, certifying every resolvable edge minimises the expensive evaluations and never adds
  risk); `adaptive_allocation_invalid` (allocating the error budget after looking at the approximate gaps breaks
  the family-wise guarantee: 76/400 > 40/400).
-/

@[expose] public section

namespace DRQR.Ext

open Finset MeasureTheory

/-! ## G1 — distribution shift -/

/-- **No certification rule is safe under an arbitrary shift.** Observations are pairs `(x, δ)`: `x` is all the
information the certifier sees (approximate gap, features, calibration output) and `δ` the reference gap.
A rule certifies the sign of `g x`. Whatever the rule and whatever it guarantees under the calibration law, if it
certifies at least one `x₀` with `g x₀ ≠ 0`, the deployment law concentrated at `(x₀, −g x₀)` makes the certificate
wrong with probability one. -/
theorem arbitrary_shift_impossible {X : Type*} [MeasurableSpace X] (cert : X → Prop) (g : X → ℝ)
    {x₀ : X} (hc : cert x₀) (hg : g x₀ ≠ 0) :
    ∃ Q : Measure (X × ℝ), IsProbabilityMeasure Q ∧
      Q {ω | cert ω.1 ∧ ω.2 * g ω.1 < 0} = 1 := by
  refine ⟨Measure.dirac (x₀, -g x₀), inferInstance, Measure.dirac_apply_of_mem ?_⟩
  refine ⟨hc, ?_⟩
  have : 0 < g x₀ * g x₀ := mul_self_pos.2 hg
  simp only
  linarith

/-- **The additive shift form, derived.** On one probability space, let `RP` be a normalised score with the
calibration law and `RQ` the deployment score. Whatever their joint law,
`μ(RQ > q + ε) ≤ μ(RP > q) + μ(|RQ − RP| > ε)`. -/
theorem shift_coupling_bound {Ω : Type*} [MeasurableSpace Ω] (μ : Measure Ω) (RP RQ : Ω → ℝ) (q ε : ℝ) :
    μ {ω | q + ε < RQ ω} ≤ μ {ω | q < RP ω} + μ {ω | ε < |RQ ω - RP ω|} := by
  refine (measure_mono ?_).trans (measure_union_le _ _)
  intro ω hω
  simp only [Set.mem_setOf_eq, Set.mem_union] at hω ⊢
  by_contra h
  push_neg at h
  have := le_abs_self (RQ ω - RP ω)
  linarith [h.1, h.2]

/-- **Shift-aware certificate (Lévy–Prokhorov-type coupling assumption).** If the calibrated threshold `q`
fails with probability `≤ α` under the calibration law, and the deployment score is within `ε` of a
calibration-law score except with probability `≤ ρ`, then the widened threshold `q + ε` (edge bound
`σ̂ (q + ε)`) fails with probability `≤ α + ρ`. Neither `ε` nor `ρ` can be estimated from calibration data. -/
theorem shift_coupling_coverage {Ω : Type*} [MeasurableSpace Ω] (μ : Measure Ω) (RP RQ : Ω → ℝ)
    {q ε : ℝ} {α ρ : ENNReal} (hα : μ {ω | q < RP ω} ≤ α) (hρ : μ {ω | ε < |RQ ω - RP ω|} ≤ ρ) :
    μ {ω | q + ε < RQ ω} ≤ α + ρ :=
  (shift_coupling_bound μ RP RQ q ε).trans (add_le_add hα hρ)

/-- **Bounded density ratio.** If `Q ≤ w · P` on measurable events and the miss event has `P`-probability
`≤ α`, it has `Q`-probability `≤ w · α`. -/
theorem density_ratio_transfer {Ω : Type*} [MeasurableSpace Ω] (P Q : Measure Ω) {w α : ENNReal}
    (hw : ∀ s, MeasurableSet s → Q s ≤ w * P s) {A : Set Ω} (hA : MeasurableSet A) (hP : P A ≤ α) :
    Q A ≤ w * α :=
  (hw A hA).trans (mul_le_mul_right hP w)

/-! ## G2 — group-conditional validity -/

/-- **Group-wise (Mondrian) validity implies marginal validity.** If the groups are disjoint and measurable,
cover the miss event, and the miss probability inside every group is at most `α` times the group probability,
then the marginal miss probability is at most `α` times the probability of the union of the groups. -/
theorem mondrian_marginal {Ω ι : Type*} [MeasurableSpace Ω] (P : Measure Ω) (G : Finset ι) (grp : ι → Set Ω)
    (hmeas : ∀ g ∈ G, MeasurableSet (grp g)) (hdisj : Set.PairwiseDisjoint (↑G) grp) {miss : Set Ω}
    (hmiss : MeasurableSet miss) (hcover : miss ⊆ ⋃ g ∈ G, grp g) {α : ENNReal}
    (h : ∀ g ∈ G, P (miss ∩ grp g) ≤ α * P (grp g)) :
    P miss ≤ α * P (⋃ g ∈ G, grp g) := by
  have hdisj' : Set.PairwiseDisjoint (↑G) (fun g => miss ∩ grp g) :=
    hdisj.mono fun g => Set.inter_subset_right
  have hm : miss = ⋃ g ∈ G, miss ∩ grp g := by
    rw [← Set.inter_iUnion₂]
    exact (Set.inter_eq_left.2 hcover).symm
  rw [hm, measure_biUnion_finset hdisj' fun g hg => hmiss.inter (hmeas g hg),
    measure_biUnion_finset hdisj hmeas, Finset.mul_sum]
  exact Finset.sum_le_sum h

/-- **Marginal validity does not give group validity.** Forty formula graphs, a rare family of four graphs
(10 %), two misses, both in the rare family: marginal miss rate `2/40 = 0.05` (coverage `0.95`), miss rate in
the family `2/4 = 0.5`. -/
theorem marginal_not_groupwise :
    let miss : Finset (Fin 40) := {0, 1}
    let rare : Finset (Fin 40) := {0, 1, 2, 3}
    miss.card = 2 ∧ (miss ∩ rare).card = 2 ∧ rare.card = 4 := by
  decide

/-- **Small groups have an infinite conformal threshold.** The split-conformal rank is
`⌈(n + 1)(1 − α)⌉`; when `(n + 1) α < 1` it exceeds the number `n` of calibration units, so no finite bound
exists. (At `α = 0.05` this needs `n ≥ 19`; at `α = 0.025`, `n ≥ 39`.) -/
theorem conformal_rank_exceeds {n : ℕ} {α : ℝ} (h : ((n : ℝ) + 1) * α < 1) :
    (n : ℤ) < ⌈((n : ℝ) + 1) * (1 - α)⌉ := by
  rw [Int.lt_ceil]
  push_cast
  nlinarith

/-- The fifteen G4(MP2)/W1-F12 pairs available in this project cannot calibrate a reference-error bound at any
level `α < 1/16`, in particular not at `0.05` or at any share of it. -/
theorem fifteen_pairs_insufficient {α : ℝ} (hα : α < 1 / 16) :
    (15 : ℤ) < ⌈((15 : ℕ) + 1 : ℝ) * (1 - α)⌉ :=
  conformal_rank_exceeds (by push_cast; linarith)

/-! ## G3 — reference uncertainty -/

/-- **Reference composition (any dependence).** Approximate gap `δ̂`, reference gap `δ_ref` (e.g. G4(MP2)) and
target gap `δ*` (a higher-level reference or the exact value). The target error exceeds `a + b` only if the model
error exceeds `a` or the reference error exceeds `b`, so the failure probabilities add. No independence is used. -/
theorem reference_composition {Ω : Type*} [MeasurableSpace Ω] (μ : Measure Ω) (dhat dref dtgt : Ω → ℝ)
    (a b : ℝ) :
    μ {ω | a + b < |dhat ω - dtgt ω|} ≤
      μ {ω | a < |dhat ω - dref ω|} + μ {ω | b < |dref ω - dtgt ω|} := by
  refine (measure_mono ?_).trans (measure_union_le _ _)
  intro ω hω
  simp only [Set.mem_setOf_eq, Set.mem_union] at hω ⊢
  by_contra h
  push_neg at h
  have := abs_sub_le (dhat ω) (dref ω) (dtgt ω)
  linarith [h.1, h.2]

/-- **The sum of failure probabilities is attained.** Twenty equally likely cases; the model error is large
only in case 0 and the reference error only in case 1. Each fails with probability `1/20`, their sum fails with
probability `2/20`: calibrating both parts at level `α` gives only `2α` for the total. -/
theorem composition_tight :
    let A : Fin 20 → ℕ := fun ω => if ω = 0 then 10 else 0
    let B : Fin 20 → ℕ := fun ω => if ω = 1 then 10 else 0
    (univ.filter fun ω => 1 < A ω).card = 1 ∧ (univ.filter fun ω => 1 < B ω).card = 1 ∧
      (univ.filter fun ω => 1 + 1 < A ω + B ω).card = 2 := by
  decide

/-- **Certification against the target.** If the model error is at most `a`, the reference error at most `b`,
and the approximate gap exceeds `a + b`, the target gap has the certified sign. -/
theorem certified_sign_vs_target {dhat dref dtgt a b : ℝ} (ha : |dhat - dref| ≤ a) (hb : |dref - dtgt| ≤ b)
    (hgap : a + b < |dhat|) : 0 < dtgt * dhat := by
  have htri : |dhat - dtgt| ≤ a + b := (abs_sub_le dhat dref dtgt).trans (add_le_add ha hb)
  have h0 : 0 ≤ |dhat - dtgt| := abs_nonneg _
  rcases le_or_gt 0 dhat with h | h
  · rw [abs_of_nonneg h] at hgap
    have := le_abs_self (dhat - dtgt)
    have h1 : 0 < dtgt := by linarith
    have h2 : 0 < dhat := by linarith
    exact mul_pos h1 h2
  · rw [abs_of_neg h] at hgap
    have := neg_abs_le (dhat - dtgt)
    have h1 : dtgt < 0 := by linarith
    exact mul_pos_of_neg_of_neg h1 h

/-! ## G5 — graph-wide risk -/

/-- **Marginal edge guarantees cannot beat the union bound.** For `m ≤ n` there are `m` events, each of
probability `1/n` in a uniform space of `n` cases, whose union has probability `m/n`. Hence any graph-wide
bound tighter than Bonferroni must use joint (dependence) information, as the graph-max calibration does. -/
theorem bonferroni_tight {m n : ℕ} (hmn : m ≤ n) :
    ∃ F : Fin m → Finset (Fin n), (∀ j, (F j).card = 1) ∧ (univ.biUnion F).card = m := by
  refine ⟨fun j => {Fin.castLE hmn j}, fun j => card_singleton _, ?_⟩
  rw [card_biUnion]
  · simp
  · intro i _ j _ hij
    simp only [disjoint_singleton_left, mem_singleton]
    exact fun h => hij (Fin.castLE_injective hmn h)

/-! ## G4 / G6 — decisions -/

/-- Molecules that must be computed at the reference level when the edges of `U` are not certified. -/
noncomputable def evalsOf {α ε : Type*} [DecidableEq α] (U : Finset ε) (ends : ε → α × α) : Finset α :=
  U.biUnion (fun e => {(ends e).1, (ends e).2})

/-- Edges resolvable by a calibrated bound `d`: the approximate gap exceeds the bound. -/
noncomputable def resolvable {ε : Type*} (E : Finset ε) (d δhat : ε → ℝ) : Finset ε :=
  E.filter (fun e => d e < |δhat e|)

/-- **Certify-every-resolvable-edge minimises the expensive evaluations.** Among all policies that certify only
edges covered by the calibrated guarantee (a certified set `C` inside the resolvable set), certifying every
resolvable edge leaves the fewest molecules to compute. -/
theorem certify_all_resolvable_min_evaluations {α ε : Type*} [DecidableEq α] [DecidableEq ε]
    (E : Finset ε) (ends : ε → α × α) (d δhat : ε → ℝ) {C : Finset ε} (hC : C ⊆ resolvable E d δhat) :
    evalsOf (E \ resolvable E d δhat) ends ⊆ evalsOf (E \ C) ends :=
  biUnion_subset_biUnion_of_subset_left _ (sdiff_subset_sdiff subset_rfl hC)

/-- The unresolved set of the frozen pipeline is exactly the complement of the resolvable set. -/
theorem sdiff_resolvable_eq_unresolved {ε : Type*} [DecidableEq ε] (E : Finset ε) (d δhat : ε → ℝ) :
    E \ resolvable E d δhat = DRQR.S2.unresolved E d δhat := by
  ext e
  simp only [resolvable, DRQR.S2.unresolved, mem_sdiff, mem_filter, not_and, not_lt]
  constructor
  · exact fun ⟨h1, h2⟩ => ⟨h1, h2 h1⟩
  · exact fun ⟨h1, h2⟩ => ⟨h1, fun _ => h2⟩

/-- **Certifying fewer edges never removes a wrong certificate that certifying more would avoid.** The wrong
certificates of a sub-policy are a subset of those of the larger policy, so the graph-wide risk of any sub-policy
is at most that of certify-all (which is controlled by the graph-max guarantee). -/
theorem wrong_subset_of_certified_subset {ε : Type*} {C R : Finset ε} (hCR : C ⊆ R) (wrong : ε → Prop)
    [DecidablePred wrong] : C.filter wrong ⊆ R.filter wrong :=
  filter_subset_filter _ hCR

/-- Levels are in units of `1/20`; the edge needs level `u + 1` units, where `u` is uniform (the conformal p-value
of an edge whose reference gap is `0`, so every certificate of it is wrong). -/
def needUnits (u : Fin 20) : ℕ := u.val + 1

/-- Static allocation: `1/20` to each of the two edges (total `α = 2/20`), fixed before seeing the data. -/
def staticAny (ω : Fin 20 × Fin 20) : Bool := needUnits ω.1 ≤ 1 || needUnits ω.2 ≤ 1

/-- Data-adaptive allocation: the whole budget `2/20` is spent greedily on the edges that need least. -/
def adaptiveAny (ω : Fin 20 × Fin 20) : Bool :=
  needUnits ω.1 ≤ 2 || needUnits ω.2 ≤ 2

/-- **Allocating the error budget after seeing the approximate gaps is invalid.** Two independent edges with zero
reference gap; the nominal family-wise level is `α = 2/20 = 40/400`. The static allocation certifies (wrongly) in
`39` of `400` equally likely cases, within the level; the data-adaptive allocation in `76` of `400`, almost
twice the level. -/
theorem adaptive_allocation_invalid :
    (univ.filter fun ω => staticAny ω = true).card = 39 ∧
      (univ.filter fun ω => adaptiveAny ω = true).card = 76 ∧ 39 ≤ 40 ∧ 40 < 76 := by
  refine ⟨by decide, by decide, by norm_num, by norm_num⟩

end DRQR.Ext
