module

public import RequestProject.E0Theory

/-!
# E1: what the calibrated-edge guarantee does and does not cover

No empirical number enters this file.

* **Implementation form of split-conformal coverage** (`split_conformal_edge_coverage`). The E1 edge is
  `d = σ̂(x)·q̂`, with `q̂` the `k`-th smallest calibration score `r = s/σ̂`. Under exchangeability of the
  `N = n + 1` scores (calibration pairs plus the test pair), the test score is at most any threshold that at
  least `k` calibration scores do not exceed, with probability `≥ k/N`. `normalized_edge_iff` converts the
  normalized score back to the edge `s ≤ σ̂·q̂`.
* **Exchangeability is load-bearing** (`coverage_fails_without_exchangeability`). For a non-exchangeable law
  the coverage probability can be `0`.
* **Certification errors need edge violations** (`wrong_cert_violates_edge`, `wrong_cert_prob_le`,
  `conditional_fcr_le`). A wrong certificate forces `|b_i − b_k| > d`, so the unconditional probability of a
  wrong certificate is at most the miscoverage `α`. Conditionally on certifying, only `α / P(certify)` follows.
* **Selection breaks conditional coverage** (`selection_breaks_coverage`). Marginal coverage `(N−1)/N` is
  compatible with every certified pair being wrong.
* **Graph level** (`bonferroni_graph`, `gap_certified_acyclic`, `valid_edges_chain_sound`). Per-edge level
  `α/M` gives graph-wide failure `≤ α` over `M` edges. Direct gap certificates can never form a directed cycle,
  whether or not the edges are valid; with valid edges every certified chain agrees with the true order.
-/

@[expose] public section

namespace DRQR.E1

open Finset MeasureTheory DRQR.E0

/-! ## 1. Split-conformal coverage in the implemented form -/

section Conformal

variable {N : ℕ}

/-- **Split-conformal edge coverage, implementation form.** Scores `v : Fin N → ℝ` (calibration scores and
the test score `v j`) with an exchangeable joint law. `D v` is any threshold computed from the scores such that
at least `k` of the calibration scores (indices `i ≠ j`) are `≤ D v`, e.g. the `k`-th smallest calibration
score. Then `P(v j ≤ D v) ≥ k / N`. With `N = n + 1` and `k = ⌈(n+1)(1−α)⌉ ≤ n` this is coverage `≥ 1 − α`. -/
theorem split_conformal_edge_coverage (P : Measure (Fin N → ℝ)) [IsProbabilityMeasure P]
    (hexch : ∀ σ : Equiv.Perm (Fin N), P.map (fun v => v ∘ σ) = P) {k : ℕ} (hk : k ≤ N) (j : Fin N)
    (D : (Fin N → ℝ) → ℝ) (hD : ∀ v, k ≤ (univ.filter (fun i => i ≠ j ∧ v i ≤ D v)).card) :
    (k : ENNReal) ≤ N * P {v | v j ≤ D v} := by
  refine (conformal_coverage P hexch hk j).trans (mul_le_mul_right (measure_mono fun v hv => ?_) _)
  refine covered_le_threshold hv ((hD v).trans (card_le_card fun i hi => ?_))
  simp only [mem_filter, mem_univ, true_and] at hi ⊢
  exact hi.2

/-- Normalized scores: for a positive scale `σ`, `s/σ ≤ q ↔ s ≤ σ·q`. The calibrated edge `d = σ̂(x)·q̂`
covers `s` exactly when the normalized score is covered by `q̂`. -/
theorem normalized_edge_iff {s σ q : ℝ} (hσ : 0 < σ) : s / σ ≤ q ↔ s ≤ σ * q := by
  rw [div_le_iff₀ hσ, mul_comm]

/-- **Exchangeability is needed.** For every rank `k ≤ N − 1` there is a (non-exchangeable) probability law of the scores under which score `j` is covered at rank `k`
with probability `0`. -/
theorem coverage_fails_without_exchangeability {k : ℕ} (hk : k + 1 ≤ N) (j : Fin N) :
    ∃ P : Measure (Fin N → ℝ), IsProbabilityMeasure P ∧ P {v | Covered k v j} = 0 := by
  classical
  set v0 : Fin N → ℝ := fun i => if i = j then 1 else 0 with hv0
  refine ⟨Measure.dirac v0, inferInstance, ?_⟩
  have hfil : univ.filter (fun i => v0 i < v0 j) = univ.erase j := by
    ext i
    by_cases h : i = j <;> simp [hv0, h]
  have hnc : ¬ Covered k v0 j := by
    unfold Covered
    rw [hfil, card_erase_of_mem (mem_univ j), card_univ, Fintype.card_fin]
    omega
  rw [Measure.dirac_apply]
  simp [Set.indicator, hnc]

end Conformal

/-! ## 2. Certification errors, selection and the conditional false-certification rate -/

/-- **A wrong certificate forces an edge violation.** Pair quantities: true difference `μ`, differential error
`b`, observed difference `y = μ + b`. If the pair is certified (`d < |y|`) and the certified sign is wrong or
the truth is tied (`μ * y ≤ 0`), then `|b| > d`. -/
theorem wrong_cert_violates_edge {μ b d : ℝ} (hcert : d < |μ + b|) (hwrong : μ * (μ + b) ≤ 0) :
    d < |b| := by
  rcases abs_cases (μ + b) with ⟨h1, h2⟩ | ⟨h1, h2⟩ <;> rcases abs_cases b with ⟨h3, h4⟩ | ⟨h3, h4⟩ <;>
    nlinarith

/-- Unconditional false-certification probability is at most the miscoverage probability. -/
theorem wrong_cert_prob_le {Ω : Type*} [MeasurableSpace Ω] (P : Measure Ω) (μ b d : Ω → ℝ) :
    P {ω | d ω < |μ ω + b ω| ∧ μ ω * (μ ω + b ω) ≤ 0} ≤ P {ω | d ω < |b ω|} :=
  measure_mono fun _ hω => wrong_cert_violates_edge hω.1 hω.2

/-- **Conditional false-certification rate.** Among certified pairs the wrong-certificate probability is at
most `P(miscoverage) / P(certified)`, which can exceed `α` when certification is rare. -/
theorem conditional_fcr_le {Ω : Type*} [MeasurableSpace Ω] (P : Measure Ω) (μ b d : Ω → ℝ) :
    P {ω | d ω < |μ ω + b ω| ∧ μ ω * (μ ω + b ω) ≤ 0} / P {ω | d ω < |μ ω + b ω|} ≤
      P {ω | d ω < |b ω|} / P {ω | d ω < |μ ω + b ω|} :=
  ENNReal.div_le_div_right (wrong_cert_prob_le P μ b d) _

/-- **Selection breaks conditional coverage.** For every `N ≥ 1` there are `N` pairs with `N − 1` covered
edges (`|b| ≤ d`), exactly one certified pair (`d < |μ + b|`), and that certified pair is wrong and violates its
edge. Marginal coverage `(N−1)/N` is therefore compatible with zero coverage among certified pairs. -/
theorem selection_breaks_coverage {N : ℕ} (hN : 1 ≤ N) :
    ∃ μ b d : Fin N → ℝ,
      (univ.filter (fun i => |b i| ≤ d i)).card = N - 1 ∧
      (univ.filter (fun i => d i < |μ i + b i|)).card = 1 ∧
      ∀ i, d i < |μ i + b i| → μ i * (μ i + b i) ≤ 0 ∧ d i < |b i| := by
  classical
  set i0 : Fin N := ⟨0, hN⟩
  refine ⟨fun i => if i = i0 then -1 else 0, fun i => if i = i0 then 3 else 0, fun _ => 1, ?_, ?_, ?_⟩
  · have : univ.filter (fun i : Fin N => |(if i = i0 then (3 : ℝ) else 0)| ≤ 1) = univ.erase i0 := by
      ext i
      by_cases h : i = i0 <;> simp [h]
    rw [this, card_erase_of_mem (mem_univ _), card_univ, Fintype.card_fin]
  · have : univ.filter (fun i : Fin N =>
        (1 : ℝ) < |(if i = i0 then (-1 : ℝ) else 0) + (if i = i0 then 3 else 0)|) = {i0} := by
      ext i
      by_cases h : i = i0
      · simp [h]; norm_num
      · simp [h]
    rw [this, card_singleton]
  · intro i hi
    by_cases h : i = i0
    · simp only [h, if_true] at hi ⊢; norm_num
    · simp [h] at hi; linarith

/-! ## 3. Graph level -/

/-- **Bonferroni over the graph.** If each of the `M = |E|` edges fails with probability at most `α / M`,
all edges hold simultaneously except with probability at most `α`. -/
theorem bonferroni_graph {Ω ε : Type*} [MeasurableSpace Ω] (P : Measure Ω) (E : Finset ε)
    (fail : ε → Set Ω) {α : ENNReal} (h : ∀ e ∈ E, P (fail e) ≤ α / E.card) :
    P (⋃ e ∈ E, fail e) ≤ α :=
  (all_edges_hold_prob P E fail h).trans ENNReal.mul_div_le

/-- **Direct gap certificates are acyclic.** Certify "`i` above `j`" when `y i − y j > d i j` with `d ≥ 0`
(`y` = approximate energies). Whatever the edges and whether or not they are valid, the certified relation has
no directed cycle. -/
theorem gap_certified_acyclic {ι : Type*} (y : ι → ℝ) (d : ι → ι → ℝ) (hd : ∀ i j, 0 ≤ d i j) (i : ι) :
    ¬ Relation.TransGen (fun a c => d a c < y a - y c) i i := by
  have key : ∀ a c, Relation.TransGen (fun a c => d a c < y a - y c) a c → y c < y a := by
    intro a c hac
    induction hac with
    | @single c' h' => have := hd a c'; linarith
    | @tail b' c' _ h' ih => have := hd b' c'; linarith
  exact fun h => lt_irrefl _ (key i i h)

/-- **Valid edges make certified chains sound.** If every edge used by a certificate holds
(`|b a − b c| ≤ d a c` where `y = μ + b`), then every certified chain from `i` to `j` implies `μ j < μ i`. -/
theorem valid_edges_chain_sound {ι : Type*} (μ b : ι → ℝ) (d : ι → ι → ℝ)
    (hvalid : ∀ a c, d a c < (μ a + b a) - (μ c + b c) → |b a - b c| ≤ d a c) {i j : ι}
    (h : Relation.TransGen (fun a c => d a c < (μ a + b a) - (μ c + b c)) i j) : μ j < μ i := by
  induction h with
  | @single c' h' => exact certify_sound (hvalid _ _ h') h'
  | @tail b' c' _ h' ih => exact (certify_sound (hvalid _ _ h') h').trans ih

end DRQR.E1
