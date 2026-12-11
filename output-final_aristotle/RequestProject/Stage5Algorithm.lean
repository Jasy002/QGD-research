module

public import Mathlib
public import RequestProject.Stage5

/-!
# Stage 5 (continued): DRQR-S as an algorithm, and its correspondence with the run model

Earlier stages related the DRQR-S pseudocode to the abstract `DRQRRun` model by inspection only.
This file defines DRQR-S as a recursion on boxes (`drqrsBox`) and proves:

* `drqrsBox_frozen` : certified candidates receive no further refinement, i.e. quantum
  computation stops on them;
* `drqrsBox_valid`, `drqrsRun` : on the good event the recursion is a `DRQRRun`;
* `coverage_all_prob` : the good event has probability at least `1 − d`;
* `drqrs_run_whp` : hence, with probability at least `1 − d`, DRQR-S driven by actual shot means
  is a `DRQRRun`. All the `DRQRRun` cost bounds (`drqr_cost_per_insider`, ...) then apply.
* `b7_far_candidate_stays_ambiguous`, `drqrsBox_refined_of_ambiguous`,
  `floor_of_stat_coverage` : the B.7 negative result for the algorithm itself. With adversarial
  admissible biases, a far selected candidate stays ambiguous, and keeps being refined, in every
  round run at a biased level, because synchronised budgets tie it to the hardest comparison.
-/

@[expose] public section

open MeasureTheory ProbabilityTheory Real Finset
open scoped NNReal

namespace DRQR.Stage5
variable {n : ℕ}
open Classical in
/-- **DRQR-S as an executable recursion.** `y i s` is the round-`s` estimate for candidate `i`
and `w s` the synchronised round-`s` half-width. Round `0` gives every candidate the interval
`y i 0 ± w 0`. In round `s+1` a candidate that is already certified (in or out) is frozen and
gets no new shots. Every other candidate has its interval intersected with `y i (s+1) ± w (s+1)`. -/
noncomputable def drqrsBox (k : ℕ) (y : Fin n → ℕ → ℝ) (w : ℕ → ℝ) : ℕ → Box n
  | 0 => ⟨fun i => y i 0 - w 0, fun i => y i 0 + w 0⟩
  | s + 1 =>
    ⟨fun i => if CertainIn (drqrsBox k y w s) k i ∨ CertainOut (drqrsBox k y w s) k i then
        (drqrsBox k y w s).lo i else max ((drqrsBox k y w s).lo i) (y i (s + 1) - w (s + 1)),
     fun i => if CertainIn (drqrsBox k y w s) k i ∨ CertainOut (drqrsBox k y w s) k i then
        (drqrsBox k y w s).hi i else min ((drqrsBox k y w s).hi i) (y i (s + 1) + w (s + 1))⟩

/-- Certified candidates are never refined again; quantum computation on them stops. -/
theorem drqrsBox_frozen (k : ℕ) (y : Fin n → ℕ → ℝ) (w : ℕ → ℝ) (s : ℕ) (i : Fin n)
    (h : CertainIn (drqrsBox k y w s) k i ∨ CertainOut (drqrsBox k y w s) k i) :
    (drqrsBox k y w (s + 1)).lo i = (drqrsBox k y w s).lo i ∧
    (drqrsBox k y w (s + 1)).hi i = (drqrsBox k y w s).hi i := by
  simp [drqrsBox, h]

/-- If every round interval covers the truth, every DRQR-S box is valid. -/
theorem drqrsBox_valid (k : ℕ) (y : Fin n → ℕ → ℝ) (w : ℕ → ℝ) (μ : Fin n → ℝ)
    (hcov : ∀ i s, |y i s - μ i| ≤ w s) (s : ℕ) : Consistent (drqrsBox k y w s) μ := by
  induction s with
  | zero =>
    intro i
    have := abs_le.mp (hcov i 0)
    simp only [drqrsBox]; constructor <;> linarith
  | succ s ih =>
    intro i
    have h1 := abs_le.mp (hcov i (s + 1))
    have h2 := ih i
    simp only [drqrsBox]
    split_ifs
    · exact h2
    · exact ⟨max_le h2.1 (by linarith), le_min h2.2 (by linarith)⟩

/-- **Pseudocode ↔ run-model correspondence.** On the good event, the DRQR-S recursion is a
`DRQRRun`, so every deterministic cost result for `DRQRRun` applies to it. -/
noncomputable def drqrsRun (k : ℕ) (y : Fin n → ℕ → ℝ) (w : ℕ → ℝ) (μ : Fin n → ℝ)
    (hcov : ∀ i s, |y i s - μ i| ≤ w s) : DRQRRun n k μ w where
  B := drqrsBox k y w
  valid := drqrsBox_valid k y w μ hcov
  nested := by
    intro s i
    simp only [drqrsBox]
    split_ifs
    · exact ⟨le_rfl, le_rfl⟩
    · exact ⟨le_max_left _ _, min_le_left _ _⟩
  init := by
    intro i; right; right
    simp only [drqrsBox]; linarith
  refine := by
    intro s i hin hout
    have hnot : ¬ (CertainIn (drqrsBox k y w s) k i ∨ CertainOut (drqrsBox k y w s) k i) := by
      tauto
    simp only [drqrsBox, hnot, if_false]
    have := min_le_right ((drqrsBox k y w s).hi i) (y i (s + 1) + w (s + 1))
    have := le_max_right ((drqrsBox k y w s).lo i) (y i (s + 1) - w (s + 1))
    linarith

variable {Ω : Type*} [MeasurableSpace Ω]

/-- **Good event.** All (candidate, round) intervals, with round-`s` risk `d / (n (s+1)(s+2))`,
cover the truth simultaneously with probability at least `1 − d`. -/
theorem coverage_all_prob (P : Measure Ω) [IsProbabilityMeasure P] (μ : Fin n → ℝ)
    (β b : Fin n → ℕ → ℝ) (Z : Fin n → ℕ → ℕ → Ω → ℝ) (c : Fin n → ℕ → ℝ≥0)
    (N : Fin n → ℕ → ℕ) {d : ℝ} (hd : 0 < d) (hd1 : d ≤ 1)
    (hind : ∀ i s, iIndepFun (Z i s) P) (hc : ∀ i s, 0 < c i s)
    (hsub : ∀ i s j, HasSubgaussianMGF (Z i s j) (c i s) P) (hβ : ∀ i s, |β i s| ≤ b i s)
    (hN : ∀ i s, 0 < N i s) :
    P {ω | ¬ ∀ i s, |shotMean (μ i) (β i s) (Z i s) (N i s) ω - μ i| ≤ roundRadius b c N d i s}
      ≤ ENNReal.ofReal d := by
  rcases Nat.eq_zero_or_pos n with hn | hn
  · subst hn
    calc _ ≤ P ∅ := by
          apply measure_mono; intro ω hω; exact (hω fun i => i.elim0).elim
      _ ≤ _ := by simp
  have hnr : (1:ℝ) ≤ n := by exact_mod_cast hn
  have hsubset : {ω | ¬ ∀ i s, |shotMean (μ i) (β i s) (Z i s) (N i s) ω - μ i| ≤
      roundRadius b c N d i s} ⊆ ⋃ p : Fin n × ℕ, {ω | roundRadius b c N d p.1 p.2 <
        |shotMean (μ p.1) (β p.1 p.2) (Z p.1 p.2) (N p.1 p.2) ω - μ p.1|} := by
    intro ω hω
    simp only [Set.mem_setOf_eq, not_forall, not_le] at hω
    obtain ⟨i, s, h⟩ := hω
    exact Set.mem_iUnion.mpr ⟨(i, s), h⟩
  calc _ ≤ _ := measure_mono hsubset
    _ ≤ ∑' p : Fin n × ℕ, P {ω | roundRadius b c N d p.1 p.2 <
        |shotMean (μ p.1) (β p.1 p.2) (Z p.1 p.2) (N p.1 p.2) ω - μ p.1|} := measure_iUnion_le _
    _ ≤ ∑' p : Fin n × ℕ, ENNReal.ofReal (d / (n * ((p.2 + 1) * (p.2 + 2)))) := by
        refine ENNReal.tsum_le_tsum fun ⟨i, s⟩ => ?_
        have hpos : 0 < (n:ℝ) * ((s + 1) * (s + 2)) := by positivity
        have hge : 1 ≤ (n:ℝ) * ((s + 1) * (s + 2)) := by
          have : (1:ℝ) ≤ (s + 1) * (s + 2) := by nlinarith [(Nat.cast_nonneg s : (0:ℝ) ≤ s)]
          nlinarith
        have hδ : 0 < d / (n * ((s + 1) * (s + 2))) := div_pos hd hpos
        have hδ1 : d / (n * ((s + 1) * (s + 2))) ≤ 1 := by
          rw [div_le_one hpos]; linarith
        rw [← ofReal_measureReal]
        exact ENNReal.ofReal_le_ofReal
          (shot_interval_coverage P (hind i s) (hc i s) (hsub i s) (μ := μ i) (hβ i s) hδ hδ1 (hN i s))
    _ ≤ _ := tsum_candidate_round_le hd.le

/-- Homogeneous ladder: bias bound, variance proxy and shot count depend only on the round. -/
noncomputable def homRadius (n : ℕ) (b : ℕ → ℝ) (c : ℕ → ℝ≥0) (N : ℕ → ℕ) (d : ℝ) (s : ℕ) : ℝ :=
  b s + √(2 * c s * log (2 / (d / (n * ((s + 1) * (s + 2))))) / N s)

/-- **DRQR-S is a valid run with probability `≥ 1 − d`.** Homogeneous ladder; shots are
independent and sub-Gaussian with bounded bias. Except on an event of probability at most `d`, the
DRQR-S recursion driven by the shot means is a `DRQRRun` with half-widths `homRadius`. -/
theorem drqrs_run_whp (P : Measure Ω) [IsProbabilityMeasure P] (k : ℕ) (μ : Fin n → ℝ)
    (β : Fin n → ℕ → ℝ) (b : ℕ → ℝ) (Z : Fin n → ℕ → ℕ → Ω → ℝ) (c : ℕ → ℝ≥0)
    (N : ℕ → ℕ) {d : ℝ} (hd : 0 < d) (hd1 : d ≤ 1)
    (hind : ∀ i s, iIndepFun (Z i s) P) (hc : ∀ s, 0 < c s)
    (hsub : ∀ i s j, HasSubgaussianMGF (Z i s j) (c s) P) (hβ : ∀ i s, |β i s| ≤ b s)
    (hN : ∀ s, 0 < N s) :
    P {ω | ¬ ∃ R : DRQRRun n k μ (homRadius n b c N d),
        R.B = drqrsBox k (fun i s => shotMean (μ i) (β i s) (Z i s) (N s) ω)
          (homRadius n b c N d)} ≤ ENNReal.ofReal d := by
  refine le_trans (measure_mono ?_) (coverage_all_prob P μ β (fun _ => b) Z (fun _ => c)
    (fun _ => N) hd hd1 hind (fun _ => hc) hsub hβ (fun _ => hN))
  intro ω hω
  simp only [Set.mem_setOf_eq] at hω ⊢
  intro hcov
  exact hω ⟨drqrsRun k _ _ μ hcov, rfl⟩

/-- If every round-`0..T` interval contains `[ℓ j, u j]`, so does every DRQR-S box up to round `T`. -/
theorem drqrsBox_contains (k : ℕ) (y : Fin n → ℕ → ℝ) (w : ℕ → ℝ) (ℓ u : Fin n → ℝ) (T : ℕ)
    (h : ∀ j s, s ≤ T → y j s - w s ≤ ℓ j ∧ u j ≤ y j s + w s) :
    ∀ s ≤ T, ∀ j, (drqrsBox k y w s).lo j ≤ ℓ j ∧ u j ≤ (drqrsBox k y w s).hi j := by
  intro s
  induction s with
  | zero => intro _ j; exact h j 0 (Nat.zero_le _)
  | succ s ih =>
    intro hs j
    have h1 := ih (by omega) j
    have h2 := h j (s + 1) hs
    simp only [drqrsBox]
    split_ifs
    · exact h1
    · exact ⟨max_le h1.1 h2.1, le_min h1.2 h2.2⟩

/-- **B.7 for the DRQR-S algorithm: a far candidate stays ambiguous through every biased round.**
In rounds `0..T` the level has bias bound `b`. Every round interval contains the bias-floor
interval `[μ j + β j − b, μ j + β j + b]` of the biased mean; this holds on the good event, see
`floor_of_stat_coverage`. The adversary sets `β i = −b` on a far selected candidate `i`. The set
`S` holds `k` competitors: the first rejected candidate with `β = +b` and `μ i − μ r < 4b`, and
the other selected candidates with `μ i − 2b < μ j`. Then `i` is ambiguous in every DRQR-S box up
to round `T`. So it is refined, and pays, in every one of those rounds, however far it is from
the boundary. -/
theorem b7_far_candidate_stays_ambiguous (k : ℕ) (y : Fin n → ℕ → ℝ) (w : ℕ → ℝ)
    (μ β : Fin n → ℝ) (b : ℝ) (T : ℕ)
    (hcov : ∀ j s, |y j s - μ j| ≤ w s)
    (hfloor : ∀ j s, s ≤ T → y j s - w s ≤ μ j + β j - b ∧ μ j + β j + b ≤ y j s + w s)
    (hβ : ∀ j, |β j| ≤ b) (i : Fin n) (hβi : β i = -b) (hin : InTopK k μ i)
    (S : Finset (Fin n)) (hSi : i ∉ S) (hSk : k ≤ S.card)
    (hS : ∀ j ∈ S, (β j = b ∧ μ i - μ j < 4 * b) ∨ μ i - 2 * b < μ j) :
    ∀ s ≤ T, Ambiguous (drqrsBox k y w s) k i := by
  intro s hs
  have hc := drqrsBox_contains k y w (fun j => μ j + β j - b) (fun j => μ j + β j + b) T hfloor s hs
  refine ⟨fun hci => ?_, fun hco => certainOut_sound (drqrsBox_valid k y w μ hcov s) hco hin⟩
  unfold CertainIn at hci
  have hsub : S ⊆ univ.filter (fun j => j ≠ i ∧
      (drqrsBox k y w s).lo i < (drqrsBox k y w s).hi j) := by
    intro j hj
    simp only [mem_filter, mem_univ, true_and]
    refine ⟨fun h => hSi (h ▸ hj), ?_⟩
    have hli := (hc i).1
    have hhj := (hc j).2
    have hbj := (abs_le.mp (hβ j)).1
    simp only at hli hhj
    rw [hβi] at hli
    rcases hS j hj with ⟨h1, h2⟩ | h2
    · rw [h1] at hhj; linarith
    · linarith
  have := card_le_card hsub
  omega

/-- Statistical coverage of the biased mean, `|y − (μ + β)| ≤ w − b`, implies both the coverage of
`μ` (given `|β| ≤ b`) and the bias-floor containment used in `b7_far_candidate_stays_ambiguous`. -/
theorem floor_of_stat_coverage {y w μ β b : ℝ} (hβ : |β| ≤ b) (h : |y - (μ + β)| ≤ w - b) :
    |y - μ| ≤ w ∧ (y - w ≤ μ + β - b ∧ μ + β + b ≤ y + w) := by
  have h1 := abs_le.mp h
  have h2 := abs_le.mp hβ
  refine ⟨abs_le.mpr ⟨by linarith, by linarith⟩, by linarith, by linarith⟩

/-- An ambiguous candidate is refined in the next round: its interval is intersected with the
new one. -/
theorem drqrsBox_refined_of_ambiguous (k : ℕ) (y : Fin n → ℕ → ℝ) (w : ℕ → ℝ) (s : ℕ)
    (i : Fin n) (h : Ambiguous (drqrsBox k y w s) k i) :
    (drqrsBox k y w (s + 1)).lo i = max ((drqrsBox k y w s).lo i) (y i (s + 1) - w (s + 1)) ∧
    (drqrsBox k y w (s + 1)).hi i = min ((drqrsBox k y w s).hi i) (y i (s + 1) + w (s + 1)) := by
  have hnot : ¬ (CertainIn (drqrsBox k y w s) k i ∨ CertainOut (drqrsBox k y w s) k i) := by
    rintro (h1 | h1)
    · exact h.1 h1
    · exact h.2 h1
  simp [drqrsBox, hnot]

end DRQR.Stage5

end
