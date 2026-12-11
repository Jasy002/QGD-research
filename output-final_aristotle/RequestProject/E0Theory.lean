module

public import Mathlib

/-!
# E0: the mathematics behind the empirical premise test

These results fix what the E0 measurements can and cannot mean. No empirical number enters this file.

* **Independent envelope** (`indep_diff_le`, `indep_diff_sharp`). Absolute bounds `|b_i|, |b_k| ≤ B` give
  exactly `|b_i − b_k| ≤ 2B` and nothing better. This is the baseline the certification graph must beat.
* **Composition artifact** (`isomer_diff_eq`, `isomer_diff_le`, `linear_correction_isomer_invariant`,
  `raw_ratio_artifact`). If the bias has an additive per-atom part, it cancels exactly between molecules of
  equal composition, whatever its size. A tiny ratio `|b_i − b_k| / (2B_raw)` is therefore possible with no
  cancellation at all in the chemically meaningful residual. This is why E0 judged the raw MultiXC-QM9 ratios
  to be a baseline artifact and required a composition-corrected envelope.
* **Decision bridge** (`certify_sound`, `indep_cannot_certify`, `edge_certifies_beyond_indep`,
  `violated_edge_misleads`). An edge bound `d < 2B` certifies strictly more pairs, soundly when the edge holds.
  When the edge is violated, the same rule can certify the wrong order. This explains the nonzero
  "wrong among newly certifiable" rates in the E0 decision-impact table, where `d` is an empirical quantile.
* **Calibrated edges** (`card_covered_ge`, `covered_le_threshold`, `conformal_coverage`,
  `all_edges_hold_prob`). The finite-sample guarantee that a rank-calibrated edge bound *would* carry under
  exchangeability, plus a union bound over edges. This is the form of guarantee that E0 section T proposes
  for E1, not a property of the E0 numbers themselves.
-/

@[expose] public section

namespace DRQR.E0

open Finset

/-! ## 1. The independent envelope -/

/-- Absolute bounds give the independent differential envelope `2B`. -/
theorem indep_diff_le {bi bk B : ℝ} (hi : |bi| ≤ B) (hk : |bk| ≤ B) : |bi - bk| ≤ 2 * B := by
  have := abs_sub bi bk
  linarith

/-- The independent envelope is attained: absolute bounds alone never give anything below `2B`. -/
theorem indep_diff_sharp {B : ℝ} (hB : 0 ≤ B) :
    ∃ bi bk : ℝ, |bi| ≤ B ∧ |bk| ≤ B ∧ |bi - bk| = 2 * B := by
  refine ⟨B, -B, by rw [abs_of_nonneg hB], by rw [abs_neg, abs_of_nonneg hB], ?_⟩
  rw [show B - -B = 2 * B by ring, abs_of_nonneg (by linarith)]

/-! ## 2. Additive composition artifacts -/

section Composition

variable {α ι : Type*} [Fintype ι]

/-- Additive composition term `∑_t c_t n_t`: per-atom-type (or per-bond-type) coefficients `c` times counts
`n`. -/
def compTerm (c n : ι → ℝ) : ℝ := ∑ t, c t * n t

/-- Model: bias = composition term + residual. For two molecules of equal composition (isomers), the
differential bias is exactly the residual difference. The composition term cancels whatever its size. -/
theorem isomer_diff_eq (c : ι → ℝ) (n : α → ι → ℝ) (e : α → ℝ) {i k : α} (h : n i = n k) :
    (compTerm c (n i) + e i) - (compTerm c (n k) + e k) = e i - e k := by
  rw [h]; ring

/-- Isomers: residuals bounded by `ε` give a differential bias of at most `2ε`, independent of the (possibly
huge) composition coefficients `c`. -/
theorem isomer_diff_le (c : ι → ℝ) (n : α → ι → ℝ) (e : α → ℝ) {ε : ℝ} (he : ∀ j, |e j| ≤ ε)
    {i k : α} (h : n i = n k) :
    |(compTerm c (n i) + e i) - (compTerm c (n k) + e k)| ≤ 2 * ε := by
  rw [isomer_diff_eq c n e h]; exact indep_diff_le (he i) (he k)

/-- Subtracting any linear composition correction `ĉ` (fitted however one likes) leaves isomer differential
biases unchanged. Isomer comparisons are therefore invariant under atom-count corrections. -/
theorem linear_correction_isomer_invariant (chat : ι → ℝ) (n : α → ι → ℝ) (b : α → ℝ) {i k : α}
    (h : n i = n k) :
    (b i - compTerm chat (n i)) - (b k - compTerm chat (n k)) = b i - b k := by
  rw [h]; ring

/-- **The raw-envelope artifact.** For every residual scale `ε > 0` and every target ratio `r > 0` there is
an instance with the following properties:
* two molecules of the same composition (one atom type, coefficient `c`);
* residuals bounded by `ε` that show **no** cancellation (`|e_0 − e_1| = 2ε`, the full independent envelope
  of the residuals);
* the differential bias is nevertheless at most `r · 2B` for **every** valid raw envelope
  `B ≥ max |b_j|`.

A small ratio against a raw envelope is therefore no evidence of similarity-driven cancellation. -/
theorem raw_ratio_artifact {ε r : ℝ} (hε : 0 < ε) (hr : 0 < r) :
    ∃ (c : ℝ) (e : Fin 2 → ℝ), (∀ j, |e j| ≤ ε) ∧ |e 0 - e 1| = 2 * ε ∧
      ∀ B : ℝ, (∀ j, |c + e j| ≤ B) → |(c + e 0) - (c + e 1)| ≤ r * (2 * B) := by
  refine ⟨ε / r, ![ε, -ε], fun j => ?_, ?_, fun B hB => ?_⟩
  · fin_cases j <;> simp [abs_of_pos hε]
  · simp only [Matrix.cons_val_zero, Matrix.cons_val_one]
    rw [show ε - -ε = 2 * ε by ring, abs_of_pos (by linarith)]
  · have h0 := hB 0
    simp only [Matrix.cons_val_zero, Matrix.cons_val_one] at h0 ⊢
    have hc : 0 < ε / r := div_pos hε hr
    rw [abs_of_pos (by linarith)] at h0
    rw [show ε / r + ε - (ε / r + -ε) = 2 * ε by ring, abs_of_pos (by linarith)]
    have : ε ≤ r * B := by
      have h1 : r * (ε / r + ε) ≤ r * B := mul_le_mul_of_nonneg_left h0 hr.le
      have h2 : r * (ε / r + ε) = ε + r * ε := by field_simp
      nlinarith
    linarith

end Composition

/-! ## 3. From edge bounds to certification decisions

Observations are `y = μ + b` (true value plus systematic bias at a fixed level). The rule "declare
`μ_k < μ_i` when `y_i − y_k > D`" is sound whenever `|b_i − b_k| ≤ D`. -/

/-- Soundness of the gap rule with a differential bound `D` (either `2B` or an edge bound `d`). -/
theorem certify_sound {μi μk bi bk D : ℝ} (hD : |bi - bk| ≤ D)
    (hgap : D < (μi + bi) - (μk + bk)) : μk < μi := by
  have := le_abs_self (bi - bk)
  linarith

/-- With only absolute bounds, a gap `y_i − y_k ≤ 2B` cannot be certified. There are admissible biases that
reproduce the observations with the reversed (or tied) true order. -/
theorem indep_cannot_certify {yi yk B : ℝ} (hB : 0 ≤ B) (h : yi - yk ≤ 2 * B) :
    ∃ μi μk bi bk : ℝ, |bi| ≤ B ∧ |bk| ≤ B ∧ μi + bi = yi ∧ μk + bk = yk ∧ μi ≤ μk := by
  set δ := max 0 ((yi - yk) / 2) with hδ
  have h0 : 0 ≤ δ := le_max_left _ _
  have h1 : (yi - yk) / 2 ≤ δ := le_max_right _ _
  have h2 : δ ≤ B := max_le hB (by linarith)
  refine ⟨yi - δ, yk + δ, δ, -δ, by rw [abs_of_nonneg h0]; exact h2,
    by rw [abs_neg, abs_of_nonneg h0]; exact h2, by ring, by ring, by linarith⟩

/-- **What a tighter edge buys.** If `d < y_i − y_k ≤ 2B`, then:
* the independent envelope cannot certify the pair (an admissible reversal exists);
* the edge rule certifies it, and this is sound for every instance whose edge `|b_i − b_k| ≤ d` holds.

The pairs with `d < gap ≤ 2B` are exactly the "newly certifiable" pairs of the E0 decision-impact table. -/
theorem edge_certifies_beyond_indep {yi yk B d : ℝ} (hB : 0 ≤ B) (hd : d < yi - yk)
    (h2B : yi - yk ≤ 2 * B) :
    (∃ μi μk bi bk : ℝ, |bi| ≤ B ∧ |bk| ≤ B ∧ μi + bi = yi ∧ μk + bk = yk ∧ μi ≤ μk) ∧
    (∀ μi μk bi bk : ℝ, μi + bi = yi → μk + bk = yk → |bi - bk| ≤ d → μk < μi) := by
  refine ⟨indep_cannot_certify hB h2B, fun μi μk bi bk hi hk he => ?_⟩
  exact certify_sound he (by rw [hi, hk]; exact hd)

/-- A violated edge can mislead. For any edge value `d ≥ 0` and any gap `g > d` that the edge rule would
certify, some instance has observed gap `g` while the true order is reversed or tied, and in it the edge is
violated. Empirical-quantile edges therefore carry a nonzero wrong-certificate rate. -/
theorem violated_edge_misleads {d g : ℝ} (hd : 0 ≤ d) (hg : d < g) :
    ∃ μi μk bi bk : ℝ, (μi + bi) - (μk + bk) = g ∧ μi ≤ μk ∧ d < |bi - bk| := by
  refine ⟨0, 0, g, 0, by ring, le_rfl, ?_⟩
  rw [sub_zero, abs_of_pos (by linarith)]; exact hg

/-! ## 4. Rank-calibrated edges: finite-sample coverage under exchangeability

Scores `v_0, …, v_{N−1}` are the differential biases `|b_i − b_k|` of `N` pairs (calibration pairs plus one
test pair). The test score `v_j` is *covered* by the rank-`k` calibrated edge if fewer than `k` other scores
lie strictly below it. Equivalently, `v_j` is at most the `k`-th smallest of the other scores; see
`covered_le_threshold`. -/

section Conformal

variable {N : ℕ}

/-- `v j` is covered at rank `k`: fewer than `k` scores are strictly smaller than `v j`. -/
def Covered (k : ℕ) (v : Fin N → ℝ) (j : Fin N) : Prop :=
  (univ.filter (fun i => v i < v j)).card < k

noncomputable instance (k : ℕ) (v : Fin N → ℝ) (j : Fin N) : Decidable (Covered k v j) := by
  unfold Covered; infer_instance

/-- Meaning of coverage. If `d` is any threshold with at least `k` of the scores `≤ d` (for instance the
`k`-th smallest calibration score), then a covered test score satisfies `v j ≤ d`. -/
theorem covered_le_threshold {k : ℕ} {v : Fin N → ℝ} {j : Fin N} (hj : Covered k v j) {d : ℝ}
    (hd : k ≤ (univ.filter (fun i => v i ≤ d)).card) : v j ≤ d := by
  by_contra h
  push_neg at h
  have hsub : univ.filter (fun i => v i ≤ d) ⊆ univ.filter (fun i => v i < v j) := by
    intro i hi
    simp only [mem_filter, mem_univ, true_and] at hi ⊢
    linarith
  have := card_le_card hsub
  unfold Covered at hj
  omega

/-- **Deterministic core of split-conformal coverage.** For any scores and any `k ≤ N`, at least `k` of the
`N` indices are covered at rank `k`. -/
theorem card_covered_ge {k : ℕ} (hk : k ≤ N) (v : Fin N → ℝ) :
    k ≤ (univ.filter (Covered k v)).card := by
  classical
  by_cases hU : (univ.filter (fun j => ¬ Covered k v j)).Nonempty
  · obtain ⟨u, hu, hmin⟩ := exists_min_image _ v hU
    simp only [mem_filter, mem_univ, true_and] at hu
    have hu' : k ≤ (univ.filter (fun i => v i < v u)).card := by
      unfold Covered at hu; omega
    refine hu'.trans (card_le_card ?_)
    intro i hi
    simp only [mem_filter, mem_univ, true_and] at hi ⊢
    by_contra hc
    have := hmin i (by simp [hc])
    linarith
  · have hall : univ.filter (Covered k v) = univ := by
      apply filter_true_of_mem
      intro j _
      by_contra hc
      exact hU ⟨j, by simp [hc]⟩
    rw [hall, card_univ, Fintype.card_fin]; exact hk

open MeasureTheory

/-- **Finite-sample coverage of a rank-calibrated edge.** Let the joint law `P` of the `N` scores be
exchangeable, i.e. invariant under every permutation of coordinates. Then the probability that a given score
(the test pair) is covered at rank `k` is at least `k / N`, stated as `k ≤ N · P(covered)`. Taking
`k = ⌈(1 − α) N⌉` gives coverage at least `1 − α`. No distributional assumption beyond exchangeability is
needed. -/
theorem conformal_coverage (P : Measure (Fin N → ℝ)) [IsProbabilityMeasure P]
    (hexch : ∀ σ : Equiv.Perm (Fin N), P.map (fun v => v ∘ σ) = P) {k : ℕ} (hk : k ≤ N)
    (j : Fin N) : (k : ENNReal) ≤ N * P {v | Covered k v j} := by
  classical
  have hmeasS : ∀ j', MeasurableSet {v : Fin N → ℝ | Covered k v j'} := by
    intro j'
    have hf : Measurable (fun v : Fin N → ℝ => (univ.filter (fun i => v i < v j')).card) := by
      simp_rw [card_filter]
      refine Finset.measurable_sum _ (fun i _ => ?_)
      exact Measurable.ite (measurableSet_lt (measurable_pi_apply i) (measurable_pi_apply j'))
        measurable_const measurable_const
    exact hf (measurableSet_Iio (a := k))
  have hσ : ∀ j', P {v | Covered k v j'} = P {v | Covered k v j} := by
    intro j'
    have hf : Measurable (fun v : Fin N → ℝ => v ∘ Equiv.swap j' j) :=
      measurable_pi_lambda _ (fun i => measurable_pi_apply _)
    have hpre : {v : Fin N → ℝ | Covered k v j'} =
        (fun v => v ∘ Equiv.swap j' j) ⁻¹' {v | Covered k v j} := by
      ext v
      simp only [Set.mem_setOf_eq, Set.mem_preimage, Covered, Function.comp, Equiv.swap_apply_right]
      rw [card_filter, card_filter]
      rw [Equiv.sum_comp (Equiv.swap j' j) (fun i => if v i < v j' then 1 else 0)]
    rw [hpre, ← Measure.map_apply hf (hmeasS j), hexch]
  have hsum : (k : ENNReal) ≤ ∑ j', P {v | Covered k v j'} := by
    calc (k : ENNReal) = ∫⁻ _, (k : ENNReal) ∂P := by simp
      _ ≤ ∫⁻ v, ∑ j', ({v | Covered k v j'} : Set (Fin N → ℝ)).indicator 1 v ∂P := by
        apply lintegral_mono
        intro v
        have hv : ∑ j', ({v | Covered k v j'} : Set (Fin N → ℝ)).indicator (1 : (Fin N → ℝ) → ENNReal) v =
            ((univ.filter (Covered k v)).card : ENNReal) := by
          simp [Set.indicator_apply, Finset.sum_boole]
        show (k : ENNReal) ≤ ∑ j', ({v | Covered k v j'} : Set (Fin N → ℝ)).indicator 1 v
        rw [hv]
        exact_mod_cast card_covered_ge hk v
      _ = ∑ j', ∫⁻ v, ({v | Covered k v j'} : Set (Fin N → ℝ)).indicator 1 v ∂P :=
        lintegral_finset_sum _ (fun j' _ => measurable_one.indicator (hmeasS j'))
      _ = ∑ j', P {v | Covered k v j'} := by
        refine sum_congr rfl (fun j' _ => ?_)
        exact lintegral_indicator_one (hmeasS j')
  calc (k : ENNReal) ≤ ∑ j', P {v | Covered k v j'} := hsum
    _ = ∑ _j' : Fin N, P {v | Covered k v j} := sum_congr rfl (fun j' _ => hσ j')
    _ = N * P {v | Covered k v j} := by simp [sum_const, card_univ, nsmul_eq_mul]

/-- Union bound over the edges of a certification graph. If each edge `e ∈ E` fails with probability at most
`α`, then all edges hold simultaneously except with probability at most `|E| · α`. -/
theorem all_edges_hold_prob {Ω ε : Type*} [MeasurableSpace Ω] (P : Measure Ω) (E : Finset ε)
    (fail : ε → Set Ω) {α : ENNReal} (h : ∀ e ∈ E, P (fail e) ≤ α) :
    P (⋃ e ∈ E, fail e) ≤ E.card * α := by
  calc P (⋃ e ∈ E, fail e) ≤ ∑ e ∈ E, P (fail e) := measure_biUnion_finset_le E fail
    _ ≤ ∑ _e ∈ E, α := sum_le_sum h
    _ = E.card * α := by rw [sum_const, nsmul_eq_mul]

end Conformal

end DRQR.E0
