module

public import Mathlib

/-!
# Decision-relevant quantum refinement: the decision layer

We have `n` candidate molecules. The (unknown) true score of molecule `i` is `μ i`
(larger is better, e.g. `μ i = -ΔG_bind`). The downstream screening decision is
*top-`k` selection*: molecule `i` is advanced iff fewer than `k` molecules are strictly
better than it (ties are treated inclusively).

At any moment the pipeline holds, for every molecule, a confidence interval
`[B.lo i, B.hi i]` (from a calibrated classical model, possibly intersected with
the intervals produced by quantum refinements at various fidelity levels).

Main results of this file:

* `certainIn_sound`, `certainOut_sound` : the two certificates are sound.
* `canFlip_iff_ambiguous` : a molecule can change the downstream decision
  (there are two value vectors compatible with all current evidence under which
  it is respectively selected and rejected) **iff** it is `Ambiguous`.
  Hence the ambiguous set is exactly the set of molecules on which quantum
  refinement can matter.
* `decision_certified` : once no molecule is ambiguous, the certified selection
  coincides with the true top-`k` membership for every compatible value vector,
  so quantum computation can stop.
* `certainIn_mono`, `certainOut_mono`, `ambiguous_mono` : settled molecules stay
  settled under any further refinement (the ambiguous set only shrinks).
* `no_ambiguous_of_gap` : per-molecule precision requirement. If each interval is
  narrower than that molecule's distance to a threshold separating the top-`k`,
  the decision is certified. Far-from-boundary molecules need only coarse precision.
* `certainInTol_sound` : `ε`-relaxed version (indifference zone), needed because
  quantum estimates have non-vanishing bias floors.
-/

@[expose] public section

namespace DRQR

open Finset

variable {n : ℕ}

/-- Current evidence: a lower and an upper confidence bound for every molecule. -/
structure Box (n : ℕ) where
  lo : Fin n → ℝ
  hi : Fin n → ℝ

/-- The evidence is well formed if every interval is non-empty. -/
def Box.WellFormed (B : Box n) : Prop := ∀ i, B.lo i ≤ B.hi i

/-- A value vector `μ` is compatible with the evidence `B`. -/
def Consistent (B : Box n) (μ : Fin n → ℝ) : Prop :=
  ∀ i, B.lo i ≤ μ i ∧ μ i ≤ B.hi i

/-- `ε`-tolerant top-`k` membership: fewer than `k` molecules beat `i` by more than `ε`. -/
def InTopKTol (k : ℕ) (ε : ℝ) (μ : Fin n → ℝ) (i : Fin n) : Prop :=
  (univ.filter (fun j => μ i + ε < μ j)).card < k

/-- Exact top-`k` membership (ties inclusive): fewer than `k` molecules strictly beat `i`. -/
def InTopK (k : ℕ) (μ : Fin n → ℝ) (i : Fin n) : Prop :=
  (univ.filter (fun j => μ i < μ j)).card < k

/-- Certificate "`i` is in the (ε-tolerant) top-`k`": fewer than `k` other molecules
could possibly beat `i` by more than `ε`. -/
def CertainInTol (B : Box n) (k : ℕ) (ε : ℝ) (i : Fin n) : Prop :=
  (univ.filter (fun j => j ≠ i ∧ B.lo i + ε < B.hi j)).card < k

/-- Certificate "`i` is in the top-`k`". -/
def CertainIn (B : Box n) (k : ℕ) (i : Fin n) : Prop :=
  (univ.filter (fun j => j ≠ i ∧ B.lo i < B.hi j)).card < k

/-- Certificate "`i` is not in the top-`k`": at least `k` other molecules surely beat `i`. -/
def CertainOut (B : Box n) (k : ℕ) (i : Fin n) : Prop :=
  k ≤ (univ.filter (fun j => j ≠ i ∧ B.hi i < B.lo j)).card

/-- A molecule is *ambiguous* (decision-relevant) if neither certificate holds. -/
def Ambiguous (B : Box n) (k : ℕ) (i : Fin n) : Prop :=
  ¬ CertainIn B k i ∧ ¬ CertainOut B k i

lemma certainInTol_zero (B : Box n) (k : ℕ) (i : Fin n) :
    CertainInTol B k 0 i ↔ CertainIn B k i := by
  simp [CertainInTol, CertainIn]

lemma inTopKTol_zero (k : ℕ) (μ : Fin n → ℝ) (i : Fin n) :
    InTopKTol k 0 μ i ↔ InTopK k μ i := by
  simp [InTopKTol, InTopK]

/-- Soundness of the `ε`-tolerant inclusion certificate. -/
theorem certainInTol_sound {B : Box n} {μ : Fin n → ℝ} (hμ : Consistent B μ)
    {k : ℕ} {ε : ℝ} (hε : 0 ≤ ε) {i : Fin n} (h : CertainInTol B k ε i) :
    InTopKTol k ε μ i := by
  unfold InTopKTol
  refine lt_of_le_of_lt (card_le_card ?_) h
  intro j hj
  simp only [mem_filter, mem_univ, true_and] at hj ⊢
  refine ⟨?_, ?_⟩
  · rintro rfl; linarith
  · linarith [(hμ i).1, (hμ j).2]

/-- Soundness of the inclusion certificate. -/
theorem certainIn_sound {B : Box n} {μ : Fin n → ℝ} (hμ : Consistent B μ)
    {k : ℕ} {i : Fin n} (h : CertainIn B k i) : InTopK k μ i := by
  rw [← inTopKTol_zero]
  exact certainInTol_sound hμ le_rfl ((certainInTol_zero B k i).2 h)

/-- Soundness of the exclusion certificate. -/
theorem certainOut_sound {B : Box n} {μ : Fin n → ℝ} (hμ : Consistent B μ)
    {k : ℕ} {i : Fin n} (h : CertainOut B k i) : ¬ InTopK k μ i := by
  unfold InTopK
  refine not_lt.2 (le_trans h (card_le_card ?_))
  intro j hj
  simp only [mem_filter, mem_univ, true_and] at hj ⊢
  linarith [(hμ i).2, (hμ j).1, hj.2]

/-- **Decision-relevance characterization.** Molecule `i` is able to change the downstream
top-`k` decision (there exist two value vectors compatible with the evidence, one selecting
and one rejecting `i`) if and only if `i` is ambiguous. -/
theorem canFlip_iff_ambiguous {B : Box n} (hB : B.WellFormed) (k : ℕ) (i : Fin n) :
    (∃ μ μ' : Fin n → ℝ, Consistent B μ ∧ Consistent B μ' ∧
        InTopK k μ i ∧ ¬ InTopK k μ' i) ↔ Ambiguous B k i := by
  constructor
  · rintro ⟨μ, μ', hμ, hμ', hin, hout⟩
    exact ⟨fun h => hout (certainIn_sound hμ' h), fun h => certainOut_sound hμ h hin⟩
  · rintro ⟨hnin, hnout⟩
    refine ⟨fun j => if j = i then B.hi i else B.lo j,
            fun j => if j = i then B.lo i else B.hi j, ?_, ?_, ?_, ?_⟩
    · intro j
      by_cases hj : j = i
      · subst hj; simp [hB j]
      · simp [hj, hB j]
    · intro j
      by_cases hj : j = i
      · subst hj; simp [hB j]
      · simp [hj, hB j]
    · unfold InTopK
      unfold CertainOut at hnout
      push_neg at hnout
      convert hnout using 3
      ext j
      by_cases hj : j = i
      · subst hj; simp
      · simp [hj]
    · unfold InTopK
      unfold CertainIn at hnin
      have hset : univ.filter (fun j => (if i = i then B.lo i else B.hi i) <
            (if j = i then B.lo i else B.hi j)) =
          univ.filter (fun j => j ≠ i ∧ B.lo i < B.hi j) := by
        ext j
        by_cases hj : j = i
        · subst hj; simp
        · simp [hj]
      simp only [if_true] at hset ⊢
      rw [hset]
      exact hnin

/-- **Stopping certificate.** If no molecule is ambiguous, then for *every* value vector
compatible with the evidence, the true top-`k` membership of each molecule equals the
certified one. Thus further quantum refinement cannot change the decision. -/
theorem decision_certified {B : Box n} {k : ℕ} (hstop : ∀ i, ¬ Ambiguous B k i)
    {μ : Fin n → ℝ} (hμ : Consistent B μ) (i : Fin n) :
    InTopK k μ i ↔ CertainIn B k i := by
  constructor
  · intro h
    by_contra hc
    have hout : CertainOut B k i := by
      by_contra ho
      exact hstop i ⟨hc, ho⟩
    exact certainOut_sound hμ hout h
  · exact certainIn_sound hμ

/-- `B'` refines `B` (every interval of `B'` is contained in the corresponding one of `B`). -/
def Box.Refines (B' B : Box n) : Prop := ∀ i, B.lo i ≤ B'.lo i ∧ B'.hi i ≤ B.hi i

theorem certainIn_mono {B B' : Box n} (hr : B'.Refines B) {k : ℕ} {i : Fin n}
    (h : CertainIn B k i) : CertainIn B' k i := by
  refine lt_of_le_of_lt (card_le_card ?_) h
  intro j hj
  simp only [mem_filter, mem_univ, true_and] at hj ⊢
  exact ⟨hj.1, by linarith [(hr i).1, (hr j).2, hj.2]⟩

theorem certainOut_mono {B B' : Box n} (hr : B'.Refines B) {k : ℕ} {i : Fin n}
    (h : CertainOut B k i) : CertainOut B' k i := by
  refine le_trans h (card_le_card ?_)
  intro j hj
  simp only [mem_filter, mem_univ, true_and] at hj ⊢
  exact ⟨hj.1, by linarith [(hr i).2, (hr j).1, hj.2]⟩

/-- The ambiguous (decision-relevant) set can only shrink under refinement: a molecule that is
settled never needs quantum computation again. -/
theorem ambiguous_mono {B B' : Box n} (hr : B'.Refines B) {k : ℕ} {i : Fin n}
    (h : Ambiguous B' k i) : Ambiguous B k i :=
  ⟨fun hc => h.1 (certainIn_mono hr hc), fun hc => h.2 (certainOut_mono hr hc)⟩

/-- **Per-molecule precision requirement.** Suppose a threshold `t` separates the true top-`k`
(exactly `k` molecules have `t < μ i`), and the interval of every molecule is narrower than
that molecule's own distance `|μ i - t|` to the threshold. Then no molecule is ambiguous,
i.e. the decision is certified. Molecules far from the decision boundary therefore need only
coarse (possibly purely classical) precision. -/
theorem no_ambiguous_of_gap {B : Box n} {μ : Fin n → ℝ} (hμ : Consistent B μ)
    {k : ℕ} {t : ℝ} (hk : (univ.filter (fun i => t < μ i)).card = k)
    (hw : ∀ i, B.hi i - B.lo i < |μ i - t|) (i : Fin n) : ¬ Ambiguous B k i := by
  -- every interval lies strictly on one side of `t`
  have above : ∀ j, t < μ j → t < B.lo j := by
    intro j hj
    have := hw j
    rw [abs_of_pos (by linarith)] at this
    linarith [(hμ j).2]
  have below : ∀ j, ¬ t < μ j → B.hi j < t := by
    intro j hj
    push_neg at hj
    have := hw j
    rcases hj.lt_or_eq with hlt | heq
    · rw [abs_of_neg (by linarith)] at this
      linarith [(hμ j).1]
    · rw [heq, sub_self, abs_zero] at this
      linarith [(hμ j).1, (hμ j).2]
  rintro ⟨hnin, hnout⟩
  by_cases hi : t < μ i
  · apply hnin
    unfold CertainIn
    have hsub : univ.filter (fun j => j ≠ i ∧ B.lo i < B.hi j) ⊆
        (univ.filter (fun j => t < μ j)).erase i := by
      intro j hj
      simp only [mem_filter, mem_univ, true_and, mem_erase] at hj ⊢
      refine ⟨hj.1, ?_⟩
      by_contra hjt
      have := below j hjt
      have := above i hi
      linarith [hj.2]
    have hmem : i ∈ univ.filter (fun j => t < μ j) := by simp [hi]
    have := card_le_card hsub
    rw [card_erase_of_mem hmem, hk] at this
    have hkpos : 0 < k := by
      rw [← hk]; exact card_pos.2 ⟨i, hmem⟩
    omega
  · apply hnout
    unfold CertainOut
    rw [← hk]
    apply card_le_card
    intro j hj
    simp only [mem_filter, mem_univ, true_and] at hj ⊢
    refine ⟨?_, ?_⟩
    · rintro rfl; exact hi hj
    · linarith [below i hi, above j hj]

end DRQR

end
