module

public import RequestProject.E1Theory

/-!
# Stage 1: formula-cluster simultaneous (graph-max) calibration

No empirical number enters this file.

The Stage-1 bound is `d_e = σ̂_e · q`, where `q` is a rank-`k` threshold of the calibration values
`R_G = max_{e ∈ G} r_e` (one value per calibration graph, `r_e = s_e / σ̂_e`). The exchangeable objects are
**whole graphs** (formula units), not edges.

* `graph_max_simultaneous_coverage`: if the `N = n + 1` graph data are exchangeable and the graph score is
  a measurable function of one graph (so `σ̂` and the corrections must be fitted on independent data), then
  every edge of the test graph is covered simultaneously with probability `≥ k / N`.
* `graph_max_selection_safe`: the same bound holds for **any** sub-family of the test graph's edges chosen
  after seeing the data (for instance the certified edges), because the selection stays inside the graph.
* `graph_false_certification_le`: the probability that the test graph contains at least one wrong
  certificate is at most `1 − k/N`, stated as `N · P ≤ N − k`.
* `certify_sound_with_reference_margin`, `reference_margin_needed`: a bound calibrated against a reference
  with differential error `≤ u` certifies against the exact energies only with the enlarged gap `d + u`;
  without the margin a reference-valid certificate can be wrong.

Assumptions not covered by any theorem here: that QM9 formulas are exchangeable with the deployment
formulas, and that the calibration and test graphs are built by the same rule.
-/

@[expose] public section

namespace DRQR.S1

open Finset MeasureTheory DRQR.E0 DRQR.E1

section GraphMax

variable {N : ℕ} {X ε : Type*} [MeasurableSpace X]

/-- The vector of graph scores `(R (x i))_i` of a sample of `N` graphs. -/
def graphScores (R : X → ℝ) (x : Fin N → X) : Fin N → ℝ := fun i => R (x i)

omit [MeasurableSpace X] in
/-- The event "graph `j` is covered at rank `k`" is measurable in the graph scores. -/
theorem measurableSet_covered (k : ℕ) (j : Fin N) :
    MeasurableSet {v : Fin N → ℝ | Covered k v j} := by
  classical
  have hf : Measurable (fun v : Fin N → ℝ => (univ.filter (fun i => v i < v j)).card) := by
    simp_rw [card_filter]
    refine Finset.measurable_sum _ (fun i _ => ?_)
    exact Measurable.ite (measurableSet_lt (measurable_pi_apply i) (measurable_pi_apply j))
      measurable_const measurable_const
  exact hf (measurableSet_Iio (a := k))

theorem measurable_graphScores {R : X → ℝ} (hR : Measurable R) :
    Measurable (graphScores (N := N) R) :=
  measurable_pi_lambda _ (fun i => hR.comp (measurable_pi_apply i))

/-- Exchangeable graph data give exchangeable graph scores. -/
theorem graphScores_exchangeable (P : Measure (Fin N → X))
    (hexch : ∀ σ : Equiv.Perm (Fin N), P.map (fun x => x ∘ σ) = P) {R : X → ℝ} (hR : Measurable R)
    (σ : Equiv.Perm (Fin N)) :
    (P.map (graphScores R)).map (fun v => v ∘ σ) = P.map (graphScores R) := by
  have hΦ := measurable_graphScores (N := N) hR
  have hσv : Measurable (fun v : Fin N → ℝ => v ∘ σ) := measurable_pi_lambda _ (fun i => measurable_pi_apply _)
  have hσx : Measurable (fun x : Fin N → X => x ∘ σ) := measurable_pi_lambda _ (fun i => measurable_pi_apply _)
  rw [Measure.map_map hσv hΦ]
  have : (fun v : Fin N → ℝ => v ∘ σ) ∘ graphScores R = graphScores R ∘ (fun x : Fin N → X => x ∘ σ) := by
    funext x; rfl
  rw [this, ← Measure.map_map hΦ hσx, hexch]

/-- Core: the rank-`k` coverage event of the test graph score has probability `≥ k/N`. -/
theorem graph_score_covered (P : Measure (Fin N → X)) [IsProbabilityMeasure P]
    (hexch : ∀ σ : Equiv.Perm (Fin N), P.map (fun x => x ∘ σ) = P) {R : X → ℝ} (hR : Measurable R)
    {k : ℕ} (hk : k ≤ N) (j : Fin N) :
    (k : ENNReal) ≤ N * P {x | Covered k (graphScores R x) j} := by
  have hΦ := measurable_graphScores (N := N) hR
  haveI : IsProbabilityMeasure (P.map (graphScores R)) := Measure.isProbabilityMeasure_map hΦ.aemeasurable
  have h := conformal_coverage (P.map (graphScores R)) (graphScores_exchangeable P hexch hR) hk j
  rwa [Measure.map_apply hΦ (measurableSet_covered k j)] at h

/-- **Graph-max simultaneous coverage.** Graph data `x : Fin N → X` (calibration graphs and the test graph
`j`) with an exchangeable law. Each graph `x` has an edge set `E x` and normalized edge scores `r x e`, and
`R x` dominates every edge score of its graph (e.g. `R x = max_{e ∈ E x} r x e`); `R` is measurable (it is
computed from one graph with a scale model fitted elsewhere). `D` is any threshold computed from the graph
scores such that at least `k` calibration graph scores are `≤ D` (e.g. the `k`-th smallest). Then all edges of
the test graph are covered simultaneously with probability `≥ k / N`. -/
theorem graph_max_simultaneous_coverage (P : Measure (Fin N → X)) [IsProbabilityMeasure P]
    (hexch : ∀ σ : Equiv.Perm (Fin N), P.map (fun x => x ∘ σ) = P) (R : X → ℝ) (hR : Measurable R)
    (E : X → Finset ε) (r : X → ε → ℝ) (hmax : ∀ x, ∀ e ∈ E x, r x e ≤ R x)
    {k : ℕ} (hk : k ≤ N) (j : Fin N) (D : (Fin N → ℝ) → ℝ)
    (hD : ∀ v, k ≤ (univ.filter (fun i => i ≠ j ∧ v i ≤ D v)).card) :
    (k : ENNReal) ≤ N * P {x | ∀ e ∈ E (x j), r (x j) e ≤ D (graphScores R x)} := by
  refine (graph_score_covered P hexch hR hk j).trans (mul_le_mul_right (measure_mono fun x hx => ?_) _)
  intro e he
  refine (hmax _ e he).trans ?_
  refine covered_le_threshold (v := graphScores R x) hx ((hD (graphScores R x)).trans
    (card_le_card (s := univ.filter (fun i => i ≠ j ∧ graphScores R x i ≤ D (graphScores R x)))
      (t := univ.filter (fun i => graphScores R x i ≤ D (graphScores R x))) fun i hi => ?_))
  simp only [mem_filter, mem_univ, true_and] at hi ⊢
  exact hi.2

/-- **Selection safety.** Any data-dependent sub-family `sel x ⊆ E x` of the test graph's edges (for instance
the edges certified after seeing the approximate gaps) is covered simultaneously with the same probability. -/
theorem graph_max_selection_safe (P : Measure (Fin N → X)) [IsProbabilityMeasure P]
    (hexch : ∀ σ : Equiv.Perm (Fin N), P.map (fun x => x ∘ σ) = P) (R : X → ℝ) (hR : Measurable R)
    (E sel : X → Finset ε) (hsel : ∀ x, sel x ⊆ E x) (r : X → ε → ℝ)
    (hmax : ∀ x, ∀ e ∈ E x, r x e ≤ R x) {k : ℕ} (hk : k ≤ N) (j : Fin N) (D : (Fin N → ℝ) → ℝ)
    (hD : ∀ v, k ≤ (univ.filter (fun i => i ≠ j ∧ v i ≤ D v)).card) :
    (k : ENNReal) ≤ N * P {x | ∀ e ∈ sel (x j), r (x j) e ≤ D (graphScores R x)} :=
  (graph_max_simultaneous_coverage P hexch R hR E r hmax hk j D hD).trans
    (mul_le_mul_right (measure_mono (by intro x hx e he; exact hx e (hsel _ he))) _)

/-- **Graph-level false certification.** Edge quantities of a graph `x`: true difference `μ x e`,
differential error `b x e`, positive scale `σ x e`, normalized score `r = |b|/σ`, bound `d = σ · D` and
approximate difference `μ + b`. The probability that the test graph contains at least one certified edge
(`d < |μ + b|`) with a wrong or tied sign (`μ (μ + b) ≤ 0`) is at most `1 − k/N`. -/
theorem graph_false_certification_le (P : Measure (Fin N → X)) [IsProbabilityMeasure P]
    (hexch : ∀ σ : Equiv.Perm (Fin N), P.map (fun x => x ∘ σ) = P) (R : X → ℝ) (hR : Measurable R)
    (E : X → Finset ε) (μ b σ : X → ε → ℝ) (hσ : ∀ x e, 0 < σ x e)
    (hmax : ∀ x, ∀ e ∈ E x, |b x e| / σ x e ≤ R x) {k : ℕ} (hk : k ≤ N) (j : Fin N)
    (D : (Fin N → ℝ) → ℝ) (hD : ∀ v, k ≤ (univ.filter (fun i => i ≠ j ∧ v i ≤ D v)).card) :
    (N : ENNReal) * P {x | ∃ e ∈ E (x j), σ (x j) e * D (graphScores R x) < |μ (x j) e + b (x j) e| ∧
        μ (x j) e * (μ (x j) e + b (x j) e) ≤ 0} ≤ N - k := by
  set C := {x : Fin N → X | Covered k (graphScores R x) j} with hC
  have hCm : MeasurableSet C := (measurable_graphScores hR) (measurableSet_covered k j)
  have hcov := graph_score_covered P hexch hR hk j
  have hsub : {x : Fin N → X | ∃ e ∈ E (x j), σ (x j) e * D (graphScores R x) < |μ (x j) e + b (x j) e| ∧
      μ (x j) e * (μ (x j) e + b (x j) e) ≤ 0} ⊆ Cᶜ := by
    rintro x ⟨e, he, hcert, hwrong⟩ hxC
    have hle : R (x j) ≤ D (graphScores R x) := by
      refine covered_le_threshold (v := graphScores R x) hxC ((hD (graphScores R x)).trans
        (card_le_card (s := univ.filter (fun i => i ≠ j ∧ graphScores R x i ≤ D (graphScores R x)))
          (t := univ.filter (fun i => graphScores R x i ≤ D (graphScores R x))) fun i hi => ?_))
      simp only [mem_filter, mem_univ, true_and] at hi ⊢
      exact hi.2
    have h1 : |b (x j) e| ≤ σ (x j) e * D (graphScores R x) :=
      (normalized_edge_iff (hσ _ e)).1 ((hmax _ e he).trans hle)
    have h2 := wrong_cert_violates_edge hcert hwrong
    linarith
  have hPC : P Cᶜ = 1 - P C := prob_compl_eq_one_sub hCm
  have hPCle : P C ≤ 1 := prob_le_one
  calc (N : ENNReal) * P _ ≤ N * P Cᶜ := mul_le_mul_right (measure_mono hsub) _
    _ = N * (1 - P C) := by rw [hPC]
    _ = N - N * P C := by
        rw [ENNReal.mul_sub (fun _ _ => ENNReal.natCast_ne_top N), mul_one]
    _ ≤ N - k := tsub_le_tsub_left hcov _

end GraphMax

/-! ## Reference-level uncertainty -/

/-- **Certification against the exact energies needs a reference margin.** Exact energies `εi, εk`,
reference energies `εi + ei`, approximate energies `yi = εi + ei + bi`. If the calibrated edge holds against
the reference (`|bi − bk| ≤ d`) and the reference differential error is at most `u`, then a gap larger than
`d + u` certifies the exact order. -/
theorem certify_sound_with_reference_margin {εi εk ei ek bi bk d u : ℝ} (hd : |bi - bk| ≤ d)
    (hu : |ei - ek| ≤ u) (hgap : d + u < (εi + ei + bi) - (εk + ek + bk)) : εk < εi := by
  have h1 := le_abs_self (bi - bk)
  have h2 := le_abs_self (ei - ek)
  linarith

/-- **Without the margin a reference-valid certificate can be wrong.** For every `d ≥ 0` and `u > 0` there
are energies with a valid edge against the reference, reference differential error `≤ u`, a certified
reference-level gap `> d`, and the exact order reversed. -/
theorem reference_margin_needed {d u : ℝ} (hd : 0 ≤ d) (hu : 0 < u) :
    ∃ εi εk ei ek bi bk : ℝ, |bi - bk| ≤ d ∧ |ei - ek| ≤ u ∧
      d < (εi + ei + bi) - (εk + ek + bk) ∧ εi < εk := by
  refine ⟨0, u / 4, u, 0, d, 0, ?_, ?_, ?_, ?_⟩
  · simp [abs_of_nonneg hd]
  · simp [abs_of_pos hu]
  · linarith
  · linarith

end DRQR.S1
