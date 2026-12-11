module

/-!
# QML stage: the pre-registered decision rule (`analysis/QML/QML_PROTOCOL.md` §7)

The rule maps recorded summary statistics of the QML experiment to one of the five verdicts A–E of the brief.
p-values are stored as integers in units of 10⁻⁵ and Clopper–Pearson limits in units of 10⁻³, so that every
comparison is decidable by the kernel. Lean checks only what the rule concludes from the recorded numbers; it does
not check the statistics themselves (computed by `analysis/QML/scripts/qml_eval.py`).
-/

@[expose] public section

namespace DRQR.QML

/-- The five verdicts of the brief. -/
inductive QMLStatus where
  | A_accepted
  | B_conditional
  | C_novelNotBetter
  | D_notNovel
  | E_rejected
  deriving DecidableEq, Repr

/-- Recorded statistics at the primary level (GFN2-xTB), in the format of the pre-registered rule. -/
structure QMLInput where
  /-- largest prior-art overlap score (0–6 scale of the brief) found by the novelty audit -/
  overlapMax : Nat
  certB0 : Nat
  certQ1 : Nat
  wrongB0 : Nat
  wrongQ1 : Nat
  /-- upper Clopper–Pearson limit of Q1 graph coverage, × 1000 -/
  gcovHiQ1 : Nat
  /-- paired per-graph certificate differences Q1 − comparator and Holm-adjusted p-values (× 10⁵) -/
  diffB0 : Int
  pB0 : Nat
  diffB3 : Int
  pB3 : Nat
  diffB4 : Int
  pB4 : Nat
  diffMF : Int
  pMF : Nat
  diffWL : Int
  pWL : Nat
  /-- certificates of Q1 with 1 000 shots, of Q1 under the analog noise model, and of B5-MF (ideal) -/
  certQ1shots1000 : Nat
  certQ1analog : Nat
  certMF : Nat
  /-- external X1: certificates and wrong certificates of Q1 and B0 -/
  x1CertQ1 : Nat
  x1WrongQ1 : Nat
  x1CertB0 : Nat
  x1WrongB0 : Nat

/-- significant improvement: positive difference with Holm-adjusted p < 0.05 -/
def sigBetter (d : Int) (p : Nat) : Bool := decide (0 < d) && decide (p < 5000)

/-- the advantage over the matched classical control survives 1 000 shots and the noise model -/
def noiseRobust (I : QMLInput) : Bool :=
  decide (I.certMF < I.certQ1shots1000) && decide (I.certMF < I.certQ1analog)

/-- external X1 evidence is not worse than B0 -/
def x1NotWorse (I : QMLInput) : Bool :=
  decide (I.x1CertB0 ≤ I.x1CertQ1) && decide (I.x1WrongQ1 ≤ I.x1WrongB0)

/-- The pre-registered rule, applied in the order E, D, A, B, C. -/
def qmlStatus (I : QMLInput) : QMLStatus :=
  if I.gcovHiQ1 < 900 ∨ I.wrongB0 + 3 < I.wrongQ1 ∨ I.certQ1 < I.certB0 then .E_rejected
  else if 5 ≤ I.overlapMax then .D_notNovel
  else if sigBetter I.diffB0 I.pB0 && sigBetter I.diffB3 I.pB3 && sigBetter I.diffB4 I.pB4 &&
      sigBetter I.diffMF I.pMF && sigBetter I.diffWL I.pWL && noiseRobust I && x1NotWorse I then .A_accepted
  else if sigBetter I.diffB0 I.pB0 && sigBetter I.diffMF I.pMF then .B_conditional
  else .C_novelNotBetter

/-- If Q1 does not certify more edges than the matched mean-field control, the rule can return neither A nor B,
whatever the other statistics are. -/
theorem not_accepted_without_matched_gain (I : QMLInput) (h : I.diffMF ≤ 0) :
    qmlStatus I ≠ .A_accepted ∧ qmlStatus I ≠ .B_conditional := by
  have hs : sigBetter I.diffMF I.pMF = false := by
    simp [sigBetter]; omega
  unfold qmlStatus
  simp only [hs, Bool.and_false, Bool.false_and]
  constructor <;> (repeat' split) <;> simp_all

end DRQR.QML
