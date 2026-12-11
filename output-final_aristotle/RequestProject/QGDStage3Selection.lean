module

/-!
# QGD-Δ Stage 3: the candidate-selection gate rule (`analysis/STAGE3/STAGE3_RESEARCH_QUESTION_DISCOVERY.md` §4, §16)

Each candidate research question is recorded with the outcome of the Stage-3 gates (novelty class, novelty of the
question relative to Stage 1/2, usefulness if successful, knowledge gained if unsuccessful, a credible test of the
quantum-specific contribution, falsifiability, feasibility without new hardware, and no need to replace the frozen
work). A candidate is admissible only if it passes every gate; the stage outcome is GO if some candidate is
admissible and "NO EXTENSION" otherwise.

The gate outcomes are the audit's judgements, recorded in the report with their reasons. The kernel checks only
how the rule applies to those recorded judgements; it does not check the judgements themselves.
-/

@[expose] public section

namespace DRQR.QGD3

/-- Novelty classes of the Stage-3 brief (§4). -/
inductive Novelty
  | directlyDone
  | partiallyDone
  | stronglyRelated
  | methodRelatedDifferentProblem
  | noClosePriorArt
  deriving Repr, DecidableEq, Inhabited

/-- A novelty class is disqualifying if the question is directly or partially done. -/
def Novelty.ok : Novelty → Bool
  | .directlyDone => false
  | .partiallyDone => false
  | _ => true

/-- Recorded gate outcomes for one candidate research question. -/
structure Candidate where
  /-- Short label used in the report (`C1` … `C12`). -/
  label : String
  novelty : Novelty
  /-- The question is not already asked and answered by Stage 1 or Stage 2. -/
  newQuestion : Bool
  /-- A scientifically useful capability follows if the hypothesis is supported. -/
  usefulIfSuccess : Bool
  /-- Scientifically meaningful knowledge follows if the hypothesis is rejected. -/
  informativeIfFailure : Bool
  /-- A credible test separates the quantum contribution from classical capacity or a generic mechanism. -/
  quantumSpecificTest : Bool
  /-- Explicit H1/H0 with a falsification criterion exist. -/
  falsifiable : Bool
  /-- Testable with the existing data and classical simulation, without quantum hardware. -/
  feasible : Bool
  /-- Does not require replacing the frozen QGD-Δ work, target or certification framework. -/
  noReplacement : Bool
  deriving Repr, DecidableEq, Inhabited

/-- The Stage-3 gates, all of which must hold (brief §4–§8 and the final rule). The strength test (§5) rejects a
candidate when both the success and the failure answers are weak; the final rule additionally rejects any
candidate that is weakly useful. -/
def admissible (c : Candidate) : Bool :=
  c.novelty.ok && c.newQuestion && (c.usefulIfSuccess || c.informativeIfFailure) && c.usefulIfSuccess &&
    c.quantumSpecificTest && c.falsifiable && c.feasible && c.noReplacement

/-- Stage outcome. -/
inductive Outcome
  | go
  | noExtension
  deriving Repr, DecidableEq

/-- GO if at least one candidate is admissible, otherwise "NO EXTENSION — KEEP THE EXISTING PAPER UNCHANGED". -/
def decision (cs : List Candidate) : Outcome :=
  if cs.any admissible then .go else .noExtension

/-- The rule gives GO exactly when some recorded candidate passes every gate. -/
theorem decision_eq_go_iff (cs : List Candidate) :
    decision cs = .go ↔ ∃ c ∈ cs, admissible c = true := by
  unfold decision
  constructor
  · intro h
    by_cases hc : cs.any admissible = true
    · exact List.any_eq_true.mp hc
    · simp [hc] at h
  · intro h
    simp [List.any_eq_true.mpr h]

/-- Recorded gate outcomes (reasons in `STAGE3_RESEARCH_QUESTION_DISCOVERY.md`, §3–§4). -/
def candidates : List Candidate := [
  -- C1 decision-aware finite-shot measurement allocation with shot-matched conformal certification
  ⟨"C1", .partiallyDone, true, false, true, true, true, true, true⟩,
  -- C2 decision-certified stopping of quantum energy-difference estimation for referred pairs
  ⟨"C2", .stronglyRelated, true, true, true, true, true, false, false⟩,
  -- C3 multireference-aware routing of referred pairs
  ⟨"C3", .stronglyRelated, true, false, true, false, true, true, true⟩,
  -- C4 formal equivalence / classical-surrogate test of the QGD features
  ⟨"C4", .methodRelatedDifferentProblem, false, false, true, true, true, true, true⟩,
  -- C5 quantum-data Δ-learning from measurements of a prepared low-level state
  ⟨"C5", .stronglyRelated, true, true, true, true, true, false, false⟩,
  -- C6 excited states / conical-intersection ordering
  ⟨"C6", .partiallyDone, true, true, true, true, true, false, false⟩,
  -- C7 certified barrier-height ordering with quantum-kernel Δ-learning
  ⟨"C7", .partiallyDone, true, false, true, false, true, true, false⟩,
  -- C8 low-data quantum inductive bias
  ⟨"C8", .partiallyDone, false, false, true, true, true, true, true⟩,
  -- C9 certification under distribution shift / size extrapolation
  ⟨"C9", .stronglyRelated, true, true, true, false, true, true, true⟩,
  -- C10 quantum–classical complementarity in a hybrid representation
  ⟨"C10", .partiallyDone, false, false, true, true, true, true, true⟩,
  -- C11 decision-focused (certificate-aware) training of the quantum model
  ⟨"C11", .partiallyDone, true, true, true, false, true, true, true⟩,
  -- C12 isomer pairs indistinguishable by 1-WL, resolved by quantum graph dynamics
  ⟨"C12", .stronglyRelated, true, false, true, true, true, true, true⟩
]

/-- No recorded candidate passes every gate. -/
theorem no_candidate_admissible : ∀ c ∈ candidates, admissible c = false := by decide

/-- Applying the rule to the recorded gate outcomes gives "NO EXTENSION". -/
theorem stage3_decision_observed : decision candidates = .noExtension := by decide

/-- The two best-ranked candidates fail for different reasons: C1 on novelty and usefulness, C2 on feasibility
and on requiring a replacement of the escalation reference. -/
theorem top_two_failing_gates :
    (candidates[0]!.novelty.ok = false ∧ candidates[0]!.usefulIfSuccess = false) ∧
    (candidates[1]!.feasible = false ∧ candidates[1]!.noReplacement = false ∧
      candidates[1]!.novelty.ok = true ∧ candidates[1]!.usefulIfSuccess = true) := by decide

end DRQR.QGD3
