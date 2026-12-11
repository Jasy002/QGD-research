module

public import Mathlib
public import RequestProject.Stage3Assembly

/-!
# Stage 5: the coverage lemma and the multi-level negative result

This file formalises two items that earlier stages left as hand arguments.

**Coverage lemma (probabilistic good event).** One quantum refinement of molecule `i` at a
fidelity level with bias bound `b` returns `N` shots `yⱼ = μᵢ + βᵢ + Zⱼ`. Here `βᵢ` is the
level's systematic bias (`|βᵢ| ≤ b`) and the shot noises `Zⱼ` are independent and
sub-Gaussian with variance proxy `c`. The interval `ȳ ± (b + r)` with
`r = √(2 c log(2/δ) / N)` contains `μᵢ` with probability at least `1 − δ`.
* `shot_mean_deviation_le` : `P(|ȳ − μ| > b + r) ≤ 2 exp(−N r² / (2c))`.
* `shot_interval_coverage` : the `δ` form.
* `box_valid_prob` : a union bound over the `n` candidates. The whole box is valid
  (`Consistent`) with probability at least `1 − ∑ δᵢ`.
* `anytime_soundness_from_shots`, `anytime_soundness_runningBox` : end-to-end. In the
  reward-table model, with round-`s` risk `d / (n (s+1)(s+2))`, no certified label of the
  running-intersection box is wrong at any round, with probability at least `1 − d`. This
  discharges the coverage hypothesis of `certified_labels_anytime` from shot-level assumptions.

**Single-level oracle comparison (`STAGE3.md` B.8).** This completes the `1/ρ²` shot conversion
and the integer rounding that were done by hand before.
* `stat_radius_le_iff`, `contShots_scale`, `single_level_shot_ratio` (factor `16 = 4²`).
* `single_level_candidate_cost`, `single_level_total_cost` :
  `C_DRQR ≤ 64 R*_wc + n (B₀ + 4c)` (continuous shots for the oracle, `⌈·⌉` for DRQR-S).

**Multi-level negative result (`STAGE3.md` B.7, box-level part).** At a biased level every
valid interval has half-width at least the bias bound `b`. An adversary can choose admissible
biases so that a far selected candidate is never certified in at that level.
* `far_candidate_not_certified` : the generic counting lemma.
* `b7_instance_not_certified` : the concrete B.7 instance (`b = 0.4`, gap `1`, far
  candidates at `m + 1`).
* `b7_ratio_ge_half_F` : the cost-ratio arithmetic `F A₂ / (F A₁ + A₂) ≥ F / 2` once
  `A₂ ≥ F A₁`, so the DRQR-S / oracle cost ratio grows linearly in `F`.
-/

@[expose] public section

namespace DRQR.Stage5

open MeasureTheory ProbabilityTheory Real Finset
open scoped NNReal

/-! ## Coverage lemma -/

section Coverage

variable {Ω : Type*} [MeasurableSpace Ω] (P : Measure Ω) [IsProbabilityMeasure P]

/-- Sample mean of `N` shots `μ + β + Z j`. -/
noncomputable def shotMean (μ β : ℝ) (Z : ℕ → Ω → ℝ) (N : ℕ) (ω : Ω) : ℝ :=
  μ + β + (∑ j ∈ range N, Z j ω) / N

/-- **Deviation bound for one biased refinement.** -/
theorem shot_mean_deviation_le {Z : ℕ → Ω → ℝ} (hind : iIndepFun Z P) {c : ℝ≥0}
    (hsub : ∀ j, HasSubgaussianMGF (Z j) c P) {μ β b r : ℝ} (hβ : |β| ≤ b) (hr : 0 ≤ r)
    {N : ℕ} (hN : 0 < N) :
    P.real {ω | b + r < |shotMean μ β Z N ω - μ|} ≤ 2 * exp (-(N * r ^ 2) / (2 * c)) := by
  have hNr : (0:ℝ) < N := by exact_mod_cast hN
  have hε : 0 ≤ (N:ℝ) * r := by positivity
  have h1 := HasSubgaussianMGF.measure_sum_range_ge_le_of_iIndepFun (n := N) hind (fun j _ => hsub j) hε
  have hind' : iIndepFun (fun j => -Z j) P :=
    hind.comp (fun _ x => -x) (fun _ => measurable_neg)
  have h2 := HasSubgaussianMGF.measure_sum_range_ge_le_of_iIndepFun (n := N) hind' (fun j _ => (hsub j).neg) hε
  have hexp : -((N:ℝ) * r) ^ 2 / (2 * N * c) = -(N * r ^ 2) / (2 * c) := by
    rcases eq_or_ne (c:ℝ) 0 with hc | hc
    · simp [hc]
    · field_simp
  rw [hexp] at h1 h2
  have hsubset : {ω | b + r < |shotMean μ β Z N ω - μ|} ⊆
      {ω | (N:ℝ) * r ≤ ∑ j ∈ range N, Z j ω} ∪
      {ω | (N:ℝ) * r ≤ ∑ j ∈ range N, (fun j => -Z j) j ω} := by
    intro ω hω
    simp only [Set.mem_setOf_eq, shotMean] at hω
    simp only [Set.mem_union, Set.mem_setOf_eq, Finset.sum_neg_distrib, Pi.neg_apply]
    set S := ∑ j ∈ range N, Z j ω
    have hb := abs_le.mp hβ
    have hS : r < |S / N| := by
      have : |μ + β + S / N - μ| ≤ |β| + |S / N| := by
        rw [show μ + β + S / N - μ = β + S / N by ring]; exact abs_add_le _ _
      linarith
    rw [abs_div, abs_of_pos hNr, lt_div_iff₀ hNr] at hS
    rcases le_abs'.mp (le_of_lt (by linarith : r * N < |S|)) with h | h
    · right; linarith
    · left; linarith
  calc P.real _ ≤ P.real ({ω | (N:ℝ) * r ≤ ∑ j ∈ range N, Z j ω} ∪
      {ω | (N:ℝ) * r ≤ ∑ j ∈ range N, (fun j => -Z j) j ω}) := measureReal_mono hsubset
    _ ≤ _ := measureReal_union_le _ _
    _ ≤ _ := by linarith

/-- **Coverage lemma (`δ` form).** -/
theorem shot_interval_coverage {Z : ℕ → Ω → ℝ} (hind : iIndepFun Z P) {c : ℝ≥0} (hc : 0 < c)
    (hsub : ∀ j, HasSubgaussianMGF (Z j) c P) {μ β b δ : ℝ} (hβ : |β| ≤ b)
    (hδ : 0 < δ) (hδ1 : δ ≤ 1) {N : ℕ} (hN : 0 < N) :
    P.real {ω | b + √(2 * c * log (2 / δ) / N) < |shotMean μ β Z N ω - μ|} ≤ δ := by
  have hNr : (0:ℝ) < N := by exact_mod_cast hN
  have hcr : (0:ℝ) < c := by exact_mod_cast hc
  have hlog : 0 ≤ log (2 / δ) := Real.log_nonneg (by rw [le_div_iff₀ hδ]; linarith)
  have h := shot_mean_deviation_le P hind hsub (μ := μ) hβ (Real.sqrt_nonneg (2 * c * log (2 / δ) / N)) hN
  have hsq : (√(2 * c * log (2 / δ) / N)) ^ 2 = 2 * c * log (2 / δ) / N :=
    Real.sq_sqrt (by positivity)
  rw [hsq] at h
  have he : -((N:ℝ) * (2 * c * log (2 / δ) / N)) / (2 * c) = -log (2 / δ) := by
    field_simp
  rw [he, Real.exp_neg, Real.exp_log (by positivity)] at h
  calc _ ≤ _ := h
    _ = δ := by field_simp

/-- **The whole box is valid with probability `≥ 1 − ∑ δᵢ`.** -/
theorem box_valid_prob {n : ℕ} (μ β b δ : Fin n → ℝ) (Z : Fin n → ℕ → Ω → ℝ)
    (hind : ∀ i, iIndepFun (Z i) P) (c : Fin n → ℝ≥0) (hc : ∀ i, 0 < c i)
    (hsub : ∀ i j, HasSubgaussianMGF (Z i j) (c i) P) (hβ : ∀ i, |β i| ≤ b i)
    (hδ : ∀ i, 0 < δ i) (hδ1 : ∀ i, δ i ≤ 1) (N : Fin n → ℕ) (hN : ∀ i, 0 < N i) :
    P.real {ω | ¬ Consistent
      ⟨fun i => shotMean (μ i) (β i) (Z i) (N i) ω - (b i + √(2 * c i * log (2 / δ i) / N i)),
       fun i => shotMean (μ i) (β i) (Z i) (N i) ω + (b i + √(2 * c i * log (2 / δ i) / N i))⟩
      μ} ≤ ∑ i, δ i := by
  have hsubset : {ω | ¬ Consistent
      ⟨fun i => shotMean (μ i) (β i) (Z i) (N i) ω - (b i + √(2 * c i * log (2 / δ i) / N i)),
       fun i => shotMean (μ i) (β i) (Z i) (N i) ω + (b i + √(2 * c i * log (2 / δ i) / N i))⟩
      μ} ⊆ ⋃ i, {ω | b i + √(2 * c i * log (2 / δ i) / N i) <
        |shotMean (μ i) (β i) (Z i) (N i) ω - μ i|} := by
    intro ω hω
    simp only [Set.mem_setOf_eq, Consistent, not_forall] at hω
    obtain ⟨i, hi⟩ := hω
    refine Set.mem_iUnion.mpr ⟨i, ?_⟩
    simp only [Set.mem_setOf_eq]
    by_contra hle
    push_neg at hle
    exact hi ⟨by linarith [(abs_le.mp hle).2], by linarith [(abs_le.mp hle).1]⟩
  calc _ ≤ _ := measureReal_mono hsubset
    _ ≤ ∑ i, P.real {ω | b i + √(2 * c i * log (2 / δ i) / N i) <
        |shotMean (μ i) (β i) (Z i) (N i) ω - μ i|} := measureReal_iUnion_fintype_le _
    _ ≤ _ := Finset.sum_le_sum fun i _ =>
        shot_interval_coverage P (hind i) (hc i) (hsub i) (hβ i) (hδ i) (hδ1 i) (hN i)


/-- Radius of the round-`s` interval for candidate `i`. -/
noncomputable def roundRadius {n : ℕ} (b : Fin n → ℕ → ℝ) (c : Fin n → ℕ → ℝ≥0)
    (N : Fin n → ℕ → ℕ) (d : ℝ) (i : Fin n) (s : ℕ) : ℝ :=
  b i s + √(2 * c i s * log (2 / (d / (n * ((s + 1) * (s + 2))))) / N i s)

/-- **End-to-end anytime soundness from shot data.** Reward-table model: for every candidate `i`
and round `s` a batch of `N i s` shots with bias `β i s` (`|β i s| ≤ b i s`) and independent
sub-Gaussian noise is fixed in advance. Under the synchronised schedule, level and shot count
depend only on the round. The round-`s` interval has radius `roundRadius`, i.e. risk
`d / (n (s+1)(s+2))`. Let the box after round `t` contain every value that lies in all round
intervals; the running intersection does. Then with probability at least `1 − d` no candidate
carries a wrong certified label at any round. -/
theorem anytime_soundness_from_shots {n : ℕ} (μ : Fin n → ℝ) (k : ℕ)
    (β b : Fin n → ℕ → ℝ) (Z : Fin n → ℕ → ℕ → Ω → ℝ) (c : Fin n → ℕ → ℝ≥0)
    (N : Fin n → ℕ → ℕ) {d : ℝ} (hd : 0 < d) (hd1 : d ≤ 1)
    (hind : ∀ i s, iIndepFun (Z i s) P) (hc : ∀ i s, 0 < c i s)
    (hsub : ∀ i s j, HasSubgaussianMGF (Z i s j) (c i s) P) (hβ : ∀ i s, |β i s| ≤ b i s)
    (hN : ∀ i s, 0 < N i s) (B : ℕ → Ω → Box n)
    (hB : ∀ ω t i x, (∀ s, |shotMean (μ i) (β i s) (Z i s) (N i s) ω - x| ≤ roundRadius b c N d i s) →
      (B t ω).lo i ≤ x ∧ x ≤ (B t ω).hi i) :
    P {ω | ∃ t i, (label (B t ω) k i = .certifiedIn ∧ ¬ InTopK k μ i) ∨
        (label (B t ω) k i = .certifiedOut ∧ InTopK k μ i)} ≤ ENNReal.ofReal d := by
  rcases Nat.eq_zero_or_pos n with hn | hn
  · subst hn
    calc _ ≤ P ∅ := by
          apply measure_mono; rintro ω ⟨t, i, -⟩; exact i.elim0
      _ ≤ _ := by simp
  have hnr : (1:ℝ) ≤ n := by exact_mod_cast hn
  refine certified_labels_anytime P B μ k
    (fun p => {ω | |shotMean (μ p.1) (β p.1 p.2) (Z p.1 p.2) (N p.1 p.2) ω - μ p.1| ≤
      roundRadius b c N d p.1 p.2}) hd.le ?_ ?_
  · rintro ⟨i, s⟩
    have hpos : 0 < (n:ℝ) * ((s + 1) * (s + 2)) := by positivity
    have hge : 1 ≤ (n:ℝ) * ((s + 1) * (s + 2)) := by
      have : (1:ℝ) ≤ (s + 1) * (s + 2) := by nlinarith [(Nat.cast_nonneg s : (0:ℝ) ≤ s)]
      nlinarith
    have hδ : 0 < d / (n * ((s + 1) * (s + 2))) := div_pos hd hpos
    have hδ1 : d / (n * ((s + 1) * (s + 2))) ≤ 1 := by
      rw [div_le_one hpos]; linarith
    have h := shot_interval_coverage P (hind i s) (hc i s) (hsub i s) (μ := μ i) (hβ i s) hδ hδ1 (hN i s)
    have hcompl : {ω | |shotMean (μ i) (β i s) (Z i s) (N i s) ω - μ i| ≤ roundRadius b c N d i s}ᶜ
        = {ω | roundRadius b c N d i s < |shotMean (μ i) (β i s) (Z i s) (N i s) ω - μ i|} := by
      ext ω; simp [not_le]
    rw [hcompl, ← ofReal_measureReal]
    exact ENNReal.ofReal_le_ofReal h
  · intro ω hω t i
    exact hB ω t i (μ i) (fun s => hω (i, s))

/-- The running-intersection box after round `t`: the tightest of the round-`0..t` intervals. -/
noncomputable def runningBox {n : ℕ} (μ : Fin n → ℝ) (β b : Fin n → ℕ → ℝ)
    (Z : Fin n → ℕ → ℕ → Ω → ℝ) (c : Fin n → ℕ → ℝ≥0) (N : Fin n → ℕ → ℕ) (d : ℝ)
    (t : ℕ) (ω : Ω) : Box n :=
  ⟨fun i => (range (t + 1)).sup' nonempty_range_add_one
      (fun s => shotMean (μ i) (β i s) (Z i s) (N i s) ω - roundRadius b c N d i s),
   fun i => (range (t + 1)).inf' nonempty_range_add_one
      (fun s => shotMean (μ i) (β i s) (Z i s) (N i s) ω + roundRadius b c N d i s)⟩

omit [MeasurableSpace Ω] in
/-- The running-intersection box satisfies the box hypothesis of
`anytime_soundness_from_shots`. -/
theorem runningBox_contains {n : ℕ} (μ : Fin n → ℝ) (β b : Fin n → ℕ → ℝ)
    (Z : Fin n → ℕ → ℕ → Ω → ℝ) (c : Fin n → ℕ → ℝ≥0) (N : Fin n → ℕ → ℕ) (d : ℝ)
    (ω : Ω) (t : ℕ) (i : Fin n) (x : ℝ)
    (hx : ∀ s, |shotMean (μ i) (β i s) (Z i s) (N i s) ω - x| ≤ roundRadius b c N d i s) :
    (runningBox μ β b Z c N d t ω).lo i ≤ x ∧ x ≤ (runningBox μ β b Z c N d t ω).hi i := by
  constructor
  · exact Finset.sup'_le nonempty_range_add_one _ fun s _ => by linarith [(abs_le.mp (hx s)).2]
  · exact Finset.le_inf' nonempty_range_add_one _ fun s _ => by linarith [(abs_le.mp (hx s)).1]

/-- **Corollary: the running-intersection DRQR box is anytime sound.** Under the assumptions of
`anytime_soundness_from_shots`, with the box after round `t` taken to be `runningBox`. -/
theorem anytime_soundness_runningBox (P : Measure Ω) [IsProbabilityMeasure P] {n : ℕ}
    (μ : Fin n → ℝ) (k : ℕ) (β b : Fin n → ℕ → ℝ) (Z : Fin n → ℕ → ℕ → Ω → ℝ)
    (c : Fin n → ℕ → ℝ≥0) (N : Fin n → ℕ → ℕ) {d : ℝ} (hd : 0 < d) (hd1 : d ≤ 1)
    (hind : ∀ i s, iIndepFun (Z i s) P) (hc : ∀ i s, 0 < c i s)
    (hsub : ∀ i s j, HasSubgaussianMGF (Z i s j) (c i s) P) (hβ : ∀ i s, |β i s| ≤ b i s)
    (hN : ∀ i s, 0 < N i s) :
    P {ω | ∃ t i, (label (runningBox μ β b Z c N d t ω) k i = .certifiedIn ∧ ¬ InTopK k μ i) ∨
        (label (runningBox μ β b Z c N d t ω) k i = .certifiedOut ∧ InTopK k μ i)} ≤
      ENNReal.ofReal d :=
  anytime_soundness_from_shots P μ k β b Z c N hd hd1 hind hc hsub hβ hN _
    (fun ω t i x hx => runningBox_contains μ β b Z c N d ω t i x hx)

end Coverage

/-! ## Single-level `64×` assembly (shot conversion and rounding) -/

section SingleLevel

/-- Continuous shot count for statistical radius `ρ`: `s √(κ/N) ≤ ρ ⟺ N ≥ κ s² / ρ²`. -/
noncomputable def contShots (s κ ρ : ℝ) : ℝ := κ * s ^ 2 / ρ ^ 2

/-- **Shot conversion.** The statistical half-width `s √(κ/N)` is at most `ρ` iff
`N ≥ contShots s κ ρ`. -/
theorem stat_radius_le_iff {s κ ρ N : ℝ} (hs : 0 ≤ s) (hκ : 0 ≤ κ) (hρ : 0 < ρ) (hN : 0 < N) :
    s * √(κ / N) ≤ ρ ↔ contShots s κ ρ ≤ N := by
  unfold contShots
  rw [div_le_iff₀ (by positivity)]
  have h1 : 0 ≤ s * √(κ / N) := by positivity
  rw [← sq_le_sq₀ h1 hρ.le, mul_pow, sq_sqrt (by positivity), ← mul_div_assoc,
    div_le_iff₀ hN]
  constructor <;> intro h <;> nlinarith

/-- **Inverse-square scaling.** If the oracle radius is at most `a` times DRQR's radius, DRQR needs
at most `a²` times the oracle's shots. -/
theorem contShots_scale {s κ ρD ρO a : ℝ} (hκ : 0 ≤ κ) (hρD : 0 < ρD) (hρO : 0 < ρO)
    (h : ρO ≤ a * ρD) :
    contShots s κ ρD ≤ a ^ 2 * contShots s κ ρO := by
  unfold contShots
  have hks : 0 ≤ κ * s ^ 2 := by positivity
  rw [mul_div_assoc', div_le_div_iff₀ (by positivity) (by positivity)]
  have : ρO ^ 2 ≤ (a * ρD) ^ 2 := pow_le_pow_left₀ hρO.le h 2
  nlinarith [mul_le_mul_of_nonneg_left this hks]

/-- **Single-level shot ratio `16`.** `a < c` are the `(k+1)`-th and `k`-th scores, `t` is the
oracle's feasible threshold, `μ` a candidate outside `(a, c)`, and `g` the boundary gap with
`4b < g`. DRQR's target radius `(|μ − m| + g/2)/4 − b` (midpoint `m`) is positive. Its
continuous shot count is at most `16` times the oracle's at radius `|μ − t|/2 − b`. -/
theorem single_level_shot_ratio {s κ b g a c t μ : ℝ} (hκ : 0 ≤ κ) (hb0 : 0 ≤ b)
    (hat : 2 * b < t - a) (htc : 2 * b < c - t) (hμ : μ ≤ a ∨ c ≤ μ)
    (hg : 4 * b < g) (hx : g / 2 ≤ |μ - (a + c) / 2|) (hρt : 0 < |μ - t| / 2 - b) :
    0 < (|μ - (a + c) / 2| + g / 2) / 4 - b ∧
    contShots s κ ((|μ - (a + c) / 2| + g / 2) / 4 - b) ≤
      16 * contShots s κ (|μ - t| / 2 - b) := by
  obtain ⟨hD, h2⟩ := drqr_radius_vs_oracle hg hx
  have h1 := midpoint_radius_vs_threshold hb0 hat htc hμ
  refine ⟨hD, ?_⟩
  have := contShots_scale (s := s) (a := 4) hκ hD hρt (by linarith)
  norm_num at this; linarith

/-- **Single-level per-candidate cost `64×` (with integer rounding).** DRQR-S doubles the budget
(`γ = 2`) while the budget is below the cost `cc ⌈N_D⌉` of its target radius. Then its total
spend on the candidate is at most `B₀ + 64 · (oracle cost at threshold t) + 4 cc`. -/
theorem single_level_candidate_cost {B₀ cc s κ b g a c t μ : ℝ} {S : ℕ} (hB₀ : 0 < B₀)
    (hcc : 0 ≤ cc) (hκ : 0 ≤ κ) (hb0 : 0 ≤ b)
    (hat : 2 * b < t - a) (htc : 2 * b < c - t) (hμ : μ ≤ a ∨ c ≤ μ)
    (hg : 4 * b < g) (hx : g / 2 ≤ |μ - (a + c) / 2|) (hρt : 0 < |μ - t| / 2 - b)
    (hS : ∀ r < S, B₀ * 2 ^ r <
      cc * ⌈contShots s κ ((|μ - (a + c) / 2| + g / 2) / 4 - b)⌉₊) :
    ∑ r ∈ range (S + 1), B₀ * 2 ^ r ≤ B₀ + 64 * (cc * contShots s κ (|μ - t| / 2 - b)) + 4 * cc := by
  obtain ⟨hD, hratio⟩ := single_level_shot_ratio (s := s) hκ hb0 hat htc hμ hg hx hρt
  have hgeo := geometric_budget_total hB₀ (by norm_num : (1:ℝ) < 2) (by positivity) S hS
  norm_num at hgeo
  have hceil : (⌈contShots s κ ((|μ - (a + c) / 2| + g / 2) / 4 - b)⌉₊ : ℝ) ≤
      contShots s κ ((|μ - (a + c) / 2| + g / 2) / 4 - b) + 1 :=
    (Nat.ceil_lt_add_one (by unfold contShots; positivity)).le
  nlinarith [mul_le_mul_of_nonneg_left hceil hcc, mul_le_mul_of_nonneg_left hratio hcc]

/-- **Single-level total cost.** Summing `single_level_candidate_cost` over the candidates:
`C_DRQR ≤ 64 · R*_wc + n (B₀ + 4 cc)`, where `R*_wc = ∑ᵢ cc · contShots s κ ρᵢ` is the oracle
cost at the common feasible threshold `t`. -/
theorem single_level_total_cost {n : ℕ} {B₀ cc s κ b g a c t : ℝ} (μ : Fin n → ℝ)
    (S : Fin n → ℕ) (hB₀ : 0 < B₀) (hcc : 0 ≤ cc) (hκ : 0 ≤ κ) (hb0 : 0 ≤ b)
    (hat : 2 * b < t - a) (htc : 2 * b < c - t) (hμ : ∀ i, μ i ≤ a ∨ c ≤ μ i)
    (hg : 4 * b < g) (hx : ∀ i, g / 2 ≤ |μ i - (a + c) / 2|)
    (hρt : ∀ i, 0 < |μ i - t| / 2 - b)
    (hS : ∀ i, ∀ r < S i, B₀ * 2 ^ r <
      cc * ⌈contShots s κ ((|μ i - (a + c) / 2| + g / 2) / 4 - b)⌉₊) :
    ∑ i, ∑ r ∈ range (S i + 1), B₀ * 2 ^ r ≤
      64 * ∑ i, cc * contShots s κ (|μ i - t| / 2 - b) + n * (B₀ + 4 * cc) := by
  calc ∑ i, ∑ r ∈ range (S i + 1), B₀ * 2 ^ r
      ≤ ∑ i, (B₀ + 64 * (cc * contShots s κ (|μ i - t| / 2 - b)) + 4 * cc) :=
        sum_le_sum fun i _ => single_level_candidate_cost hB₀ hcc hκ hb0 hat htc (hμ i) hg
          (hx i) (hρt i) (hS i)
    _ = _ := by rw [sum_add_distrib, sum_add_distrib, ← mul_sum]; simp; ring

end SingleLevel

/-! ## Multi-level negative result (B.7, box-level part) -/

section NegativeResult

variable {n : ℕ}

/-- **Counting lemma.** At a level with bias bound `b`, let every interval be
`[μⱼ + βⱼ − Uⱼ, μⱼ + βⱼ + Uⱼ]` with `|βⱼ| ≤ b` and `Uⱼ ≥ b` (a valid interval cannot be narrower
than the bias floor). Take candidate `i` with adversarial bias `βᵢ = −b` and a set `S` of at
least `k` other candidates, each either having adversarial bias `βⱼ = +b` with
`μᵢ − μⱼ < 4b`, or satisfying `μᵢ − 2b < μⱼ`. Then `i` is not certified in. -/
theorem far_candidate_not_certified (k : ℕ) (μ β U : Fin n → ℝ) (b : ℝ)
    (hβ : ∀ j, |β j| ≤ b) (hU : ∀ j, b ≤ U j) (i : Fin n) (hβi : β i = -b)
    (S : Finset (Fin n)) (hSi : i ∉ S) (hSk : k ≤ S.card)
    (hS : ∀ j ∈ S, (β j = b ∧ μ i - μ j < 4 * b) ∨ μ i - 2 * b < μ j) :
    ¬ CertainIn ⟨fun j => μ j + β j - U j, fun j => μ j + β j + U j⟩ k i := by
  unfold CertainIn
  intro h
  have hsub : S ⊆ univ.filter (fun j => j ≠ i ∧ μ i + β i - U i < μ j + β j + U j) := by
    intro j hj
    simp only [mem_filter, mem_univ, true_and]
    refine ⟨fun h => hSi (h ▸ hj), ?_⟩
    have hUi := hU i; have hUj := hU j
    have hbj := (abs_le.mp (hβ j)).1
    rcases hS j hj with ⟨h1, h2⟩ | h2
    · rw [hβi, h1]; linarith
    · rw [hβi]; linarith
  have := card_le_card hsub
  simp only at h
  omega

/-- **The B.7 instance.** Level-1 bias `b = 0.4`, midpoint `m`, gap `1`. The first rejected
candidate `r` sits at `m − 0.5` with bias `+0.4`. Candidate `i` is a far selected candidate at
`m + 1` with bias `−0.4`. The set `T` holds the other `k − 1` selected candidates, all at
`μ ≥ m + 0.5`. Then whatever the level-1 half-widths `Uⱼ ≥ 0.4` are, `i` is not certified in. -/
theorem b7_instance_not_certified (k : ℕ) (m : ℝ) (μ β U : Fin n → ℝ)
    (hβ : ∀ j, |β j| ≤ 0.4) (hU : ∀ j, 0.4 ≤ U j) (i r : Fin n) (hir : i ≠ r)
    (hμi : μ i = m + 1) (hβi : β i = -0.4) (hμr : μ r = m - 0.5) (hβr : β r = 0.4)
    (T : Finset (Fin n)) (hTi : i ∉ T) (hTr : r ∉ T) (hTk : k - 1 ≤ T.card)
    (hT : ∀ j ∈ T, m + 0.5 ≤ μ j) :
    ¬ CertainIn ⟨fun j => μ j + β j - U j, fun j => μ j + β j + U j⟩ k i := by
  rcases Nat.eq_zero_or_pos k with rfl | hk
  · simp [CertainIn]
  refine Stage5.far_candidate_not_certified k μ β U 0.4 hβ hU i hβi (insert r T) ?_ ?_ ?_
  · simp [hir, hTi]
  · rw [card_insert_of_notMem hTr]; omega
  · intro j hj
    rcases mem_insert.mp hj with rfl | hj
    · left; refine ⟨hβr, ?_⟩; rw [hμi, hμr]; norm_num
    · right; have := hT j hj; rw [hμi]; linarith

/-- **Cost-ratio arithmetic.** If DRQR-S spends at least `A₂` on each of `F` far candidates
while the oracle spends `F A₁ + A₂`, the ratio is at least `F / 2` once `A₂ ≥ F A₁`. -/
theorem b7_ratio_ge_half_F {F A₁ A₂ : ℝ} (hF : 0 ≤ F) (hA₁ : 0 ≤ A₁) (hA₂ : 0 < A₂)
    (hlarge : F * A₁ ≤ A₂) :
    F / 2 ≤ F * A₂ / (F * A₁ + A₂) := by
  have hpos : 0 < F * A₁ + A₂ := by positivity
  rw [div_le_div_iff₀ (by norm_num) hpos]
  nlinarith [mul_le_mul_of_nonneg_left hlarge hF]

/-- **The ratio is unbounded.** For every target `M` there is a number of far candidates and a
cost ratio `A₂ / A₁` for which the DRQR-S / oracle ratio exceeds `M`. -/
theorem b7_ratio_unbounded (M : ℝ) :
    ∃ F A₁ A₂ : ℝ, 0 < A₁ ∧ 0 < A₂ ∧ M < F * A₂ / (F * A₁ + A₂) := by
  set F := 2 * |M| + 2 with hFdef
  have hF : 0 < F := by positivity
  refine ⟨F, 1, F, one_pos, hF, ?_⟩
  have : F * F / (F * 1 + F) = F / 2 := by field_simp; ring
  rw [this, hFdef]
  have := le_abs_self M
  linarith

end NegativeResult

end DRQR.Stage5
