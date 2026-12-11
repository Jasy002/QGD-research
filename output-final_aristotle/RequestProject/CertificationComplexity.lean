module

public import Mathlib
public import RequestProject.DecisionRelevance

/-!
# Stage 2: exact certification condition and bias-limited impossibility

* `worstCaseCertified_iff_threshold`, `worstCaseCertified_iff_pairwise` : exact condition
  under which half-widths `w` certify the top-`k` decision for **every** admissible estimate.
* `bias_limited_indistinguishable`, `bias_limited_error_ge_half` : the matching
  information-theoretic lower bound. If a boundary pair satisfies `μ i - μ j ≤ 2 (b i + b j)`,
  no procedure (adaptive or not, any number of shots) using only the levels with these bias
  bounds can decide the membership of `j` with error below `1/2`.
* `midpoint_dist_ge_half` : reduction to the usual midpoint gap quantity, within a factor 2
  in distance.
-/

@[expose] public section

namespace DRQR

open Finset MeasureTheory

variable {n : ℕ}

/-- The box of intervals `[e i - w i, e i + w i]` built from estimates `e` and half-widths `w`. -/
def boxOf (e w : Fin n → ℝ) : Box n := ⟨fun i => e i - w i, fun i => e i + w i⟩

noncomputable instance instDecidableInTopK (k : ℕ) (μ : Fin n → ℝ) : DecidablePred (InTopK k μ) :=
  fun _ => inferInstanceAs (Decidable (_ < _))

/-- Half-widths `w` certify the top-`k` decision *in the worst case*: for every estimate vector
within the stated half-widths of the truth, no candidate is ambiguous. -/
def WorstCaseCertified (μ w : Fin n → ℝ) (k : ℕ) : Prop :=
  ∀ e : Fin n → ℝ, (∀ i, |e i - μ i| ≤ w i) → ∀ i, ¬ Ambiguous (boxOf e w) k i

lemma consistent_boxOf {μ e w : Fin n → ℝ} (h : ∀ i, |e i - μ i| ≤ w i) :
    Consistent (boxOf e w) μ := by
  intro i
  have := abs_le.1 (h i)
  simp only [boxOf]
  constructor <;> linarith [this.1, this.2]

/-- Sufficiency (a threshold `t` separating the true top-`k` with `2 w i < |μ i - t|`). -/
theorem worstCaseCertified_of_threshold {μ w : Fin n → ℝ} {k : ℕ} {t : ℝ}
    (hk : (univ.filter (fun i => t < μ i)).card = k) (hw : ∀ i, 2 * w i < |μ i - t|) :
    WorstCaseCertified μ w k := by
  intro e he i
  refine no_ambiguous_of_gap (consistent_boxOf he) hk (fun j => ?_) i
  simp only [boxOf]
  linarith [hw j]

/-- A finite strict separation can be realised by a single threshold. -/
lemma exists_threshold_sep (A : Finset (Fin n)) (f g : Fin n → ℝ)
    (h : ∀ i ∈ A, ∀ j ∉ A, f j < g i) :
    ∃ t : ℝ, (∀ i ∈ A, t < g i) ∧ ∀ j ∉ A, f j < t := by
  classical
  by_cases hA : A.Nonempty
  · obtain ⟨i0, hi0, hmin⟩ := exists_min_image A g hA
    by_cases hB : (univ \ A).Nonempty
    · obtain ⟨j0, hj0, hmax⟩ := exists_max_image (univ \ A) f hB
      simp only [mem_sdiff, mem_univ, true_and] at hj0 hmax
      have hlt := h i0 hi0 j0 hj0
      refine ⟨(f j0 + g i0) / 2, fun i hi => ?_, fun j hj => ?_⟩
      · linarith [hmin i hi]
      · linarith [hmax j hj]
    · refine ⟨g i0 - 1, fun i hi => by linarith [hmin i hi], fun j hj => ?_⟩
      exact absurd ⟨j, by simp [hj]⟩ hB
  · refine ⟨∑ l, |f l| + 1, fun i hi => absurd ⟨i, hi⟩ hA, fun j _ => ?_⟩
    have h1 : |f j| ≤ ∑ l, |f l| :=
      single_le_sum (f := fun l => |f l|) (fun l _ => abs_nonneg _) (mem_univ j)
    linarith [le_abs_self (f j)]

/-- The pairwise condition implies the threshold condition. -/
lemma threshold_of_pairwise {μ w : Fin n → ℝ} {k : ℕ}
    (hcard : (univ.filter (fun i => InTopK k μ i)).card = k)
    (hpair : ∀ i j, InTopK k μ i → ¬ InTopK k μ j → 2 * (w i + w j) < μ i - μ j)
    (hw : ∀ i, 0 ≤ w i) :
    ∃ t, (univ.filter (fun i => t < μ i)).card = k ∧ ∀ i, 2 * w i < |μ i - t| := by
  classical
  set T := univ.filter (fun i => InTopK k μ i) with hT
  obtain ⟨t, ht1, ht2⟩ := exists_threshold_sep T (fun j => μ j + 2 * w j)
    (fun i => μ i - 2 * w i) (by
      intro i hi j hj
      simp only [hT, mem_filter, mem_univ, true_and] at hi hj
      linarith [hpair i j hi hj])
  have hin : ∀ i, InTopK k μ i → t < μ i - 2 * w i := fun i hi => ht1 i (by simp [hT, hi])
  have hout : ∀ j, ¬ InTopK k μ j → μ j + 2 * w j < t := fun j hj => ht2 j (by simp [hT, hj])
  refine ⟨t, ?_, fun i => ?_⟩
  · rw [← hcard]
    congr 1
    ext i
    simp only [hT, mem_filter, mem_univ, true_and]
    constructor
    · intro h
      by_contra hc
      linarith [hout i hc, hw i]
    · intro h
      linarith [hin i h, hw i]
  · by_cases hi : InTopK k μ i
    · rw [abs_of_pos (by linarith [hin i hi, hw i])]; linarith [hin i hi]
    · rw [abs_of_neg (by linarith [hout i hi, hw i])]; linarith [hout i hi]

/-- Necessity: worst-case certification forces the pairwise condition and a top-`k` of size
exactly `k` (no exact tie at the boundary). -/
theorem pairwise_of_worstCaseCertified {μ w : Fin n → ℝ} {k : ℕ} (hw : ∀ i, 0 < w i)
    (hk : k ≤ n) (hcert : WorstCaseCertified μ w k) :
    (univ.filter (fun i => InTopK k μ i)).card = k ∧
      ∀ i j, InTopK k μ i → ¬ InTopK k μ j → 2 * (w i + w j) < μ i - μ j := by
  classical
  set T := univ.filter (fun i => InTopK k μ i) with hT
  -- pessimistic estimates: insiders pushed down, outsiders pushed up
  set e : Fin n → ℝ := fun i => if InTopK k μ i then μ i - w i else μ i + w i with he
  have hadm : ∀ i, |e i - μ i| ≤ w i := by
    intro i
    by_cases hi : InTopK k μ i
    · simp only [he, hi, if_true]; rw [abs_le]; constructor <;> linarith [hw i]
    · simp only [he, hi, if_false]; rw [abs_le]; constructor <;> linarith [hw i]
  set B := boxOf e w with hB
  have hcons : Consistent B μ := consistent_boxOf hadm
  have hstop : ∀ i, ¬ Ambiguous B k i := hcert e hadm
  have loT : ∀ i, InTopK k μ i → B.lo i = μ i - 2 * w i := by
    intro i hi; simp only [hB, boxOf, he, hi, if_true]; ring
  have hiT : ∀ i, InTopK k μ i → B.hi i = μ i := by
    intro i hi; simp only [hB, boxOf, he, hi, if_true]; ring
  have loN : ∀ i, ¬ InTopK k μ i → B.lo i = μ i := by
    intro i hi; simp only [hB, boxOf, he, hi, if_false]; ring
  have hiN : ∀ i, ¬ InTopK k μ i → B.hi i = μ i + 2 * w i := by
    intro i hi; simp only [hB, boxOf, he, hi, if_false]; ring
  -- insiders are certified in, outsiders certified out
  have cin : ∀ i, InTopK k μ i → CertainIn B k i := fun i hi =>
    (decision_certified hstop hcons i).1 hi
  have cout : ∀ j, ¬ InTopK k μ j → CertainOut B k j := by
    intro j hj
    by_contra hc
    exact hstop j ⟨fun h => hj (certainIn_sound hcons h), hc⟩
  -- upper bound on |T| and separation from the lowest insider
  have upper : T.Nonempty → T.card ≤ k := by
    intro hne
    obtain ⟨i0, hi0, hmin⟩ := exists_min_image T B.lo hne
    have hi0' : InTopK k μ i0 := by simpa [hT] using hi0
    have hc := cin i0 hi0'
    unfold CertainIn at hc
    set F := univ.filter (fun j => j ≠ i0 ∧ B.lo i0 < B.hi j) with hF
    have hsub1 : T.erase i0 ⊆ F := by
      intro j hj
      simp only [mem_erase, hT, mem_filter, mem_univ, true_and] at hj
      simp only [hF, mem_filter, mem_univ, true_and]
      refine ⟨hj.1, ?_⟩
      have := hmin j (by simp [hT, hj.2])
      rw [loT j hj.2] at this
      rw [hiT j hj.2]
      linarith [hw j]
    have := card_le_card hsub1
    rw [card_erase_of_mem hi0] at this
    omega
  -- lower bound on |T| from the highest outsider
  have lower : (univ \ T).Nonempty → k ≤ T.card ∧ ∃ j0 ∉ T,
      (∀ j ∉ T, B.hi j ≤ B.hi j0) ∧ k ≤ (T.filter (fun l => B.hi j0 < B.lo l)).card := by
    intro hne
    obtain ⟨j0, hj0, hmax⟩ := exists_max_image (univ \ T) B.hi hne
    simp only [mem_sdiff, mem_univ, true_and] at hj0 hmax
    have hj0' : ¬ InTopK k μ j0 := by simpa [hT] using hj0
    have hc := cout j0 hj0'
    unfold CertainOut at hc
    have hsub : univ.filter (fun l => l ≠ j0 ∧ B.hi j0 < B.lo l) ⊆
        T.filter (fun l => B.hi j0 < B.lo l) := by
      intro l hl
      simp only [mem_filter, mem_univ, true_and] at hl ⊢
      refine ⟨?_, hl.2⟩
      by_contra hlT
      have hlT' : ¬ InTopK k μ l := by simpa [hT] using hlT
      have := hmax l hlT
      rw [loN l hlT'] at hl
      rw [hiN l hlT'] at this
      linarith [hl.2, hw l]
    have h2 := le_trans hc (card_le_card hsub)
    exact ⟨le_trans h2 (card_le_card (filter_subset _ _)), j0, hj0, hmax, h2⟩
  have hcardT : T.card = k := by
    rcases T.eq_empty_or_nonempty with hE | hne
    · rcases (univ \ T).eq_empty_or_nonempty with hE2 | hne2
      · have : (univ : Finset (Fin n)) = ∅ := by
          rw [hE, sdiff_empty] at hE2; exact hE2
        have hn : n = 0 := by simpa using congrArg Finset.card this
        rw [hE]; simp; omega
      · have := (lower hne2).1; rw [hE] at this ⊢; simp at this ⊢; omega
    · rcases (univ \ T).eq_empty_or_nonempty with hE2 | hne2
      · have hTu : T = univ := by
          ext i; constructor
          · intro _; exact mem_univ _
          · intro _; by_contra h; have : i ∈ univ \ T := by simp [h]
            rw [hE2] at this; simp at this
        have := upper hne
        rw [hTu, card_univ, Fintype.card_fin] at this ⊢
        omega
      · exact le_antisymm (upper hne) (lower hne2).1
  refine ⟨hcardT, fun i j hi hj => ?_⟩
  have hiT' : i ∈ T := by simp [hT, hi]
  have hjT' : j ∉ T := by simp [hT, hj]
  obtain ⟨_, j0, hj0, hmax, hk2⟩ := lower ⟨j, by simp [hjT']⟩
  -- the filter is all of `T`
  have hfull : T.filter (fun l => B.hi j0 < B.lo l) = T := by
    apply eq_of_subset_of_card_le (filter_subset _ _)
    rw [hcardT]; exact hk2
  have h1 : B.hi j0 < B.lo i := by
    have : i ∈ T.filter (fun l => B.hi j0 < B.lo l) := by rw [hfull]; exact hiT'
    exact (mem_filter.1 this).2
  have h2 := hmax j hjT'
  rw [loT i hi] at h1
  rw [hiN j hj] at h2
  linarith

/-- **Exact worst-case certification condition (pairwise form).** For positive half-widths and
`k ≤ n`, the half-widths `w` certify the top-`k` decision for every admissible estimate iff the
true top-`k` has exactly `k` elements and every insider/outsider pair is separated by more than
`2 (w i + w j)`. -/
theorem worstCaseCertified_iff_pairwise {μ w : Fin n → ℝ} {k : ℕ} (hw : ∀ i, 0 < w i)
    (hk : k ≤ n) :
    WorstCaseCertified μ w k ↔
      (univ.filter (fun i => InTopK k μ i)).card = k ∧
        ∀ i j, InTopK k μ i → ¬ InTopK k μ j → 2 * (w i + w j) < μ i - μ j := by
  refine ⟨pairwise_of_worstCaseCertified hw hk, fun ⟨hc, hp⟩ => ?_⟩
  obtain ⟨t, ht1, ht2⟩ := threshold_of_pairwise hc hp (fun i => (hw i).le)
  exact worstCaseCertified_of_threshold ht1 ht2

/-- **Exact worst-case certification condition (threshold form): `U < Δ/2`.** For positive
half-widths and `k ≤ n`, worst-case certification holds iff there is a threshold `t` with exactly
`k` candidates above it such that every half-width is below half the candidate's own distance
to `t`: `w i < |μ i - t| / 2`. -/
theorem worstCaseCertified_iff_threshold {μ w : Fin n → ℝ} {k : ℕ} (hw : ∀ i, 0 < w i)
    (hk : k ≤ n) :
    WorstCaseCertified μ w k ↔
      ∃ t, (univ.filter (fun i => t < μ i)).card = k ∧ ∀ i, 2 * w i < |μ i - t| := by
  refine ⟨fun h => ?_, fun ⟨t, h1, h2⟩ => worstCaseCertified_of_threshold h1 h2⟩
  obtain ⟨hc, hp⟩ := pairwise_of_worstCaseCertified hw hk h
  exact threshold_of_pairwise hc hp (fun i => (hw i).le)

/-- **Bias floor, algorithm-free form.** If some insider/outsider pair has
`μ i - μ j ≤ 2 (w i + w j)`, the half-widths `w` do not certify the decision in the worst
case. In particular, with `w ≥ b` (the bias floor), no shot count helps when
`μ i - μ j ≤ 2 (b i + b j)`. -/
theorem not_worstCaseCertified_of_bias_floor {μ w b : Fin n → ℝ} {k : ℕ} (hw : ∀ i, 0 < w i)
    (hk : k ≤ n) (hwb : ∀ i, b i ≤ w i) {i j : Fin n} (hi : InTopK k μ i)
    (hj : ¬ InTopK k μ j) (hgap : μ i - μ j ≤ 2 * (b i + b j)) :
    ¬ WorstCaseCertified μ w k := by
  intro h
  have := (pairwise_of_worstCaseCertified hw hk h).2 i j hi hj
  linarith [hwb i, hwb j]

/-- **Bias floor, sufficiency.** If the true top-`k` has exactly `k` elements and every
insider/outsider pair satisfies `μ i - μ j > 2 (b i + b j)`, then half-widths slightly above the
bias floors (`b i + η` for some `η > 0`) certify the decision in the worst case. Together with
`not_worstCaseCertified_of_bias_floor` and `bias_limited_indistinguishable`, the pairwise
condition `μ i - μ j > 2 (b i + b j)` is the exact bias-limited certification threshold. -/
theorem exists_certifying_margin {μ b : Fin n → ℝ} (hb : ∀ i, 0 ≤ b i) {k : ℕ}
    (hcard : (univ.filter (fun i => InTopK k μ i)).card = k)
    (hpair : ∀ i j, InTopK k μ i → ¬ InTopK k μ j → 2 * (b i + b j) < μ i - μ j) :
    ∃ η : ℝ, 0 < η ∧ WorstCaseCertified μ (fun i => b i + η) k := by
  classical
  set P := (univ ×ˢ univ).filter (fun p : Fin n × Fin n => InTopK k μ p.1 ∧ ¬ InTopK k μ p.2)
    with hP
  set slack : Fin n × Fin n → ℝ := fun p => μ p.1 - μ p.2 - 2 * (b p.1 + b p.2) with hslack
  have hpos : ∀ p ∈ P, 0 < slack p := by
    intro p hp
    simp only [hP, mem_filter, mem_product, mem_univ, true_and] at hp
    simp only [hslack]; linarith [hpair p.1 p.2 hp.1 hp.2]
  obtain ⟨η, hη, hηle⟩ : ∃ η : ℝ, 0 < η ∧ ∀ p ∈ P, 4 * η < slack p := by
    by_cases hne : P.Nonempty
    · obtain ⟨p0, hp0, hmin⟩ := exists_min_image P slack hne
      refine ⟨slack p0 / 8, by linarith [hpos p0 hp0], fun p hp => ?_⟩
      linarith [hmin p hp, hpos p0 hp0]
    · refine ⟨1, one_pos, fun p hp => absurd ⟨p, hp⟩ hne⟩
  refine ⟨η, hη, ?_⟩
  obtain ⟨t, ht1, ht2⟩ := threshold_of_pairwise (w := fun i => b i + η) hcard (by
    intro i j hi hj
    have := hηle (i, j) (by simp [hP, hi, hj])
    simp only [hslack] at this
    linarith) (fun i => by linarith [hb i])
  exact worstCaseCertified_of_threshold ht1 ht2

/-- **Bias-limited indistinguishability.** Let `j` be the first candidate outside the top-`k`
(exactly `k` candidates strictly above it) and `i` any candidate above it. If
`μ i - μ j ≤ 2 (b i + b j)`, there is a second score vector `μ'` and bias vectors `β, β'`
within the bias bounds that produce **identical** biased means, while `j` is outside the top-`k`
under `μ` and inside it under `μ'`. -/
theorem bias_limited_indistinguishable {μ b : Fin n → ℝ} (hb : ∀ l, 0 ≤ b l) {k : ℕ}
    {i j : Fin n} (hj : (univ.filter (fun l => μ j < μ l)).card = k) (hij : μ j < μ i)
    (hgap : μ i - μ j ≤ 2 * (b i + b j)) :
    ∃ μ' β β' : Fin n → ℝ, (∀ l, |β l| ≤ b l) ∧ (∀ l, |β' l| ≤ b l) ∧
      (∀ l, μ l + β l = μ' l + β' l) ∧ ¬ InTopK k μ j ∧ InTopK k μ' j := by
  classical
  have hne : i ≠ j := fun h => by rw [h] at hij; exact lt_irrefl _ hij
  set β : Fin n → ℝ := fun l => if l = i then -b i else if l = j then b j else 0 with hβ
  set β' : Fin n → ℝ := fun l => if l = i then b i else if l = j then -b j else 0 with hβ'
  set μ' : Fin n → ℝ := fun l => μ l + β l - β' l with hμ'
  refine ⟨μ', β, β', fun l => ?_, fun l => ?_, fun l => by simp [hμ'], ?_, ?_⟩
  · simp only [hβ]; split_ifs <;> subst_vars <;> simp [abs_of_nonneg (hb _), hb]
  · simp only [hβ']; split_ifs <;> subst_vars <;> simp [abs_of_nonneg (hb _), hb]
  · unfold InTopK; rw [hj]; exact lt_irrefl k
  · unfold InTopK
    have hμ'i : μ' i = μ i - 2 * b i := by simp [hμ', hβ, hβ']; ring
    have hμ'j : μ' j = μ j + 2 * b j := by simp [hμ', hβ, hβ', hne.symm]; ring
    have hμ'l : ∀ l, l ≠ i → l ≠ j → μ' l = μ l := by
      intro l h1 h2; simp [hμ', hβ, hβ', h1, h2]
    have hsub : univ.filter (fun l => μ' j < μ' l) ⊆
        (univ.filter (fun l => μ j < μ l)).erase i := by
      intro l hl
      simp only [mem_filter, mem_univ, true_and, mem_erase] at hl ⊢
      by_cases hli : l = i
      · subst hli; rw [hμ'i, hμ'j] at hl; linarith
      by_cases hlj : l = j
      · subst hlj; exact absurd hl (lt_irrefl _)
      refine ⟨hli, ?_⟩
      rw [hμ'l l hli hlj, hμ'j] at hl
      linarith [hb j]
    have hmem : i ∈ univ.filter (fun l => μ j < μ l) := by simp [hij]
    have := card_le_card hsub
    rw [card_erase_of_mem hmem, hj] at this
    have : 0 < k := by rw [← hj]; exact card_pos.2 ⟨i, hmem⟩
    omega

/-- **No procedure beats a coin flip below the bias floor.** Suppose the whole observation
record of a procedure (adaptive or not, any number of shots) has a law that depends only on the
vector of biased means `μ + β`. Let `D` be the event "the procedure declares `j` in the top-`k`".
Under the hypotheses of `bias_limited_indistinguishable`, there is an alternative instance on
which the procedure errs with probability at least `1/2` on one of the two instances. -/
theorem bias_limited_error_ge_half {Ω : Type*} [MeasurableSpace Ω]
    (law : (Fin n → ℝ) → Measure Ω) (hprob : ∀ ν, IsProbabilityMeasure (law ν))
    {D : Set Ω} (hD : MeasurableSet D)
    {μ b : Fin n → ℝ} (hb : ∀ l, 0 ≤ b l) {k : ℕ} {i j : Fin n}
    (hj : (univ.filter (fun l => μ j < μ l)).card = k) (hij : μ j < μ i)
    (hgap : μ i - μ j ≤ 2 * (b i + b j)) :
    ∃ μ' β β' : Fin n → ℝ, (∀ l, |β l| ≤ b l) ∧ (∀ l, |β' l| ≤ b l) ∧
      ¬ InTopK k μ j ∧ InTopK k μ' j ∧
      (1 / 2 ≤ law (μ + β) D ∨ 1 / 2 ≤ law (μ' + β') Dᶜ) := by
  obtain ⟨μ', β, β', h1, h2, heq, h3, h4⟩ := bias_limited_indistinguishable hb hj hij hgap
  refine ⟨μ', β, β', h1, h2, h3, h4, ?_⟩
  have hsame : μ + β = μ' + β' := funext heq
  rw [← hsame]
  haveI := hprob (μ + β)
  have hsum : law (μ + β) D + law (μ + β) Dᶜ = 1 := by
    rw [measure_add_measure_compl hD, measure_univ]
  by_contra hcon
  push_neg at hcon
  have : law (μ + β) D + law (μ + β) Dᶜ < 1 / 2 + 1 / 2 := ENNReal.add_lt_add hcon.1 hcon.2
  rw [hsum, ENNReal.add_halves] at this
  exact lt_irrefl _ this

/-- Midpoint reduction: for a threshold `t` strictly between the `(k+1)`-th score `a` and the
`k`-th score `c`, every candidate is at least half as far from the midpoint as from `t`. -/
theorem midpoint_dist_ge_half {a c t x : ℝ} (hat : a < t) (htc : t < c) (hx : x ≤ a ∨ c ≤ x) :
    |x - t| / 2 ≤ |x - (a + c) / 2| := by
  rcases hx with hx | hx
  · rw [abs_of_neg (by linarith), abs_of_neg (by linarith)]; linarith
  · rw [abs_of_pos (by linarith), abs_of_pos (by linarith)]; linarith

end DRQR

end
