module

public import RequestProject.S1Theory

/-!
# Stage 2: the complete Certification-Graph decision pipeline

No empirical number enters this file.

Stage 1 proved that the graph-max bound covers every edge of an exchangeable test graph simultaneously
(`DRQR.S1.graph_max_simultaneous_coverage`). Stage 2 deploys the bound inside a complete decision procedure:

* for every edge `e` of the deployed graph, if the approximate gap exceeds the bound (`d_e < |δ̂_e|`) the order is
  **certified** from the approximate gap alone; otherwise both molecules are sent to the expensive reference and
  the order is taken from the reference (**fallback**).

Results:

* `pipeline_edge_correct`, `pipeline_all_correct_of_covered`: whenever the bound holds on every edge, the
  pipeline returns the reference order on every edge with a non-zero reference gap (deterministic).
* `pipeline_correct_prob`: under the Stage-1 exchangeability assumptions, the probability that the pipeline's
  output agrees with the reference on **all** edges of the test graph is at least `k / N`.
* `unresolved_mono`, `evaluations_mono`: a pointwise tighter bound never needs more expensive evaluations (the
  set of molecules sent to the reference shrinks). Nothing forces the graph bound to be pointwise below `2B`;
  the saving is therefore an empirical quantity.
* `coverage_transfer`: if the deployment law `Q` differs from an exchangeable law `P` by at most `δ` on
  measurable events (`P s ≤ Q s + δ`), coverage `≥ k/N` under `P` becomes coverage `≥ k/N − δ` under `Q`.
  This is the only formal statement about deployment outside the calibration population; `δ` is not
  estimated anywhere in this project.
-/

@[expose] public section

namespace DRQR.S2

open Finset MeasureTheory DRQR.E0 DRQR.E1 DRQR.S1

/-! ## The decision rule of one edge -/

/-- The output of the pipeline on one edge: the sign of the approximate gap `δ̂` if it is certified
(`d < |δ̂|`), otherwise the sign of the reference gap `δ` (obtained by the expensive evaluation). -/
noncomputable def pipelineSign (d δhat δ : ℝ) : ℝ :=
  if d < |δhat| then SignType.sign δhat else SignType.sign δ

/-- **Deterministic soundness of one edge.** If the differential error of the edge is within the bound
(`|δ̂ − δ| ≤ d`) and the reference gap is non-zero, the pipeline returns the reference order. -/
theorem pipeline_edge_correct {d δhat δ : ℝ} (hcov : |δhat - δ| ≤ d) (hδ : δ ≠ 0) :
    pipelineSign d δhat δ = SignType.sign δ := by
  unfold pipelineSign
  split_ifs with hc
  · rcases lt_or_gt_of_ne hδ with h | h
    · have h1 : δhat < 0 := by
        rcases le_or_gt 0 δhat with h0 | h0
        · rw [abs_of_nonneg h0] at hc
          have := (abs_le.1 hcov).2
          linarith
        · exact h0
      simp [sign_neg h, sign_neg h1]
    · have h1 : 0 < δhat := by
        rcases le_or_gt δhat 0 with h0 | h0
        · rw [abs_of_nonpos h0] at hc
          have := (abs_le.1 hcov).1
          linarith
        · exact h0
      simp [sign_pos h, sign_pos h1]
  · rfl

/-- **Deterministic soundness of the whole graph.** If every edge of a finite edge set is covered, the pipeline
returns the reference order on every edge whose reference gap is non-zero. -/
theorem pipeline_all_correct_of_covered {ε : Type*} (E : Finset ε) (d δhat δ : ε → ℝ)
    (hcov : ∀ e ∈ E, |δhat e - δ e| ≤ d e) :
    ∀ e ∈ E, δ e ≠ 0 → pipelineSign (d e) (δhat e) (δ e) = SignType.sign (δ e) :=
  fun e he hδ => pipeline_edge_correct (hcov e he) hδ

/-- **Probability that the complete pipeline is right on the whole test graph.** Graph data `x : Fin N → X`
with an exchangeable law; each graph has edges `E x`, reference gaps `δ x e`, approximate gaps `δhat x e`,
positive scales `σ x e`, and a graph score `R` dominating every normalized edge score `|δ̂ − δ| / σ`
(Stage-1 graph-max score, measurable, fitted on independent data). The bound is `σ · D` with `D` the rank-`k`
threshold of the calibration scores. Then with probability `≥ k / N` the pipeline returns the reference order on
every edge of the test graph with a non-zero reference gap, whatever edges are certified. -/
theorem pipeline_correct_prob {N : ℕ} {X ε : Type*} [MeasurableSpace X]
    (P : Measure (Fin N → X)) [IsProbabilityMeasure P]
    (hexch : ∀ σ : Equiv.Perm (Fin N), P.map (fun x => x ∘ σ) = P) (R : X → ℝ) (hR : Measurable R)
    (E : X → Finset ε) (δ δhat σ : X → ε → ℝ) (hσ : ∀ x e, 0 < σ x e)
    (hmax : ∀ x, ∀ e ∈ E x, |δhat x e - δ x e| / σ x e ≤ R x) {k : ℕ} (hk : k ≤ N) (j : Fin N)
    (D : (Fin N → ℝ) → ℝ) (hD : ∀ v, k ≤ (univ.filter (fun i => i ≠ j ∧ v i ≤ D v)).card) :
    (k : ENNReal) ≤ N * P {x | ∀ e ∈ E (x j), δ (x j) e ≠ 0 →
      pipelineSign (σ (x j) e * D (graphScores R x)) (δhat (x j) e) (δ (x j) e) = SignType.sign (δ (x j) e)} := by
  refine (graph_max_simultaneous_coverage P hexch R hR E (fun x e => |δhat x e - δ x e| / σ x e) hmax hk j D hD).trans
    (mul_le_mul_right (measure_mono fun x hx => ?_) _)
  intro e he hδ
  exact pipeline_edge_correct ((normalized_edge_iff (hσ _ e)).1 (hx e he)) hδ

/-! ## Expensive evaluations -/

/-- Edges left unresolved by bound `d` (approximate gap not larger than the bound). -/
noncomputable def unresolved {ε : Type*} (E : Finset ε) (d δhat : ε → ℝ) : Finset ε :=
  E.filter (fun e => |δhat e| ≤ d e)

/-- Molecules that must be sent to the reference: the endpoints of the unresolved edges. -/
noncomputable def evaluations {α ε : Type*} [DecidableEq α] (E : Finset ε) (ends : ε → α × α)
    (d δhat : ε → ℝ) : Finset α :=
  (unresolved E d δhat).biUnion (fun e => {(ends e).1, (ends e).2})

theorem unresolved_mono {ε : Type*} (E : Finset ε) {d d' δhat : ε → ℝ} (hdd : ∀ e ∈ E, d e ≤ d' e) :
    unresolved E d δhat ⊆ unresolved E d' δhat := by
  intro e he
  simp only [unresolved, mem_filter] at he ⊢
  exact ⟨he.1, he.2.trans (hdd e he.1)⟩

/-- **A pointwise tighter bound never needs more expensive evaluations.** -/
theorem evaluations_mono {α ε : Type*} [DecidableEq α] (E : Finset ε) (ends : ε → α × α)
    {d d' δhat : ε → ℝ} (hdd : ∀ e ∈ E, d e ≤ d' e) :
    evaluations E ends d δhat ⊆ evaluations E ends d' δhat :=
  biUnion_subset_biUnion_of_subset_left _ (unresolved_mono E hdd)

theorem card_evaluations_mono {α ε : Type*} [DecidableEq α] (E : Finset ε) (ends : ε → α × α)
    {d d' δhat : ε → ℝ} (hdd : ∀ e ∈ E, d e ≤ d' e) :
    (evaluations E ends d δhat).card ≤ (evaluations E ends d' δhat).card :=
  card_le_card (evaluations_mono E ends hdd)

/-- The saving is not automatic: there are bounds that are tighter on one edge and looser on another, and
then the tighter-on-average bound can need more evaluations. Concretely, two disjoint edges with gaps `1`,
bound `d = (2, 0)` versus `d' = (0, 1)`: `d` leaves edge 0 unresolved and `d'` leaves edge 1 unresolved,
so neither evaluation set contains the other. -/
theorem evaluations_not_mono_in_general :
    ∃ (d d' : Fin 2 → ℝ), evaluations (univ : Finset (Fin 2)) (fun e => (e, e)) d (fun _ => 1) = {0} ∧
      evaluations (univ : Finset (Fin 2)) (fun e => (e, e)) d' (fun _ => 1) = {1} := by
  refine ⟨![2, 0], ![0, 1], ?_, ?_⟩ <;>
  · ext x
    fin_cases x <;> simp [evaluations, unresolved]

/-! ## Deployment outside the calibration law -/

/-- **Coverage transfer.** If an event has probability `≥ k/N` under a law `P` for which the conformal argument
holds, and the deployment law `Q` satisfies `P s ≤ Q s + δ` for every measurable event (e.g. `δ` = total
variation distance), then the event has probability `≥ k/N − δ` under `Q`, written without subtraction as
`k ≤ N · (Q A + δ)`. -/
theorem coverage_transfer {Ω : Type*} [MeasurableSpace Ω] (P Q : Measure Ω) {δ : ENNReal} {A : Set Ω}
    (hA : MeasurableSet A) (hPQ : ∀ s, MeasurableSet s → P s ≤ Q s + δ) {N k : ℕ}
    (hcov : (k : ENNReal) ≤ N * P A) : (k : ENNReal) ≤ N * (Q A + δ) :=
  hcov.trans (mul_le_mul_right (hPQ A hA) _)

end DRQR.S2
