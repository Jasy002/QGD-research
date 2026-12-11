module

public import Mathlib

/-!
# Stage 2: the pre-registered external-validation decision rule

Executable form of criteria X-A … X-2 and of the status mapping fixed in `analysis/S2/S2_PROTOCOL.md` §6–§7
(committed before any Stage-2 outcome statistic was computed). The recorded statistics are in
`RequestProject/S2Data.lean` (generated); the evaluation is in `RequestProject/S2Decision.lean`; the Python twin
is the end of `analysis/S2/scripts/s2_main.py`.

All statistics refer to the external population X1 = PDS(10-14) (all isomer sets, graph rule X1-A), level
GFN2-xTB, the frozen Stage-1 calibration (graph-max, bond correction, P1 graphs, `α = 0.05`), unless stated.
Thresholds are pre-registered decision criteria, not derived constants.
-/

@[expose] public section

namespace DRQR.S2

/-- Everything the Stage-2 decision reads. -/
structure S2Input where
  /-- X1-A graph coverage and its Clopper–Pearson upper limit -/
  gcov : ℚ
  gcovHi : ℚ
  /-- X1-A edge coverage -/
  ecov : ℚ
  /-- fraction of X1-A graphs with at least one wrong certified edge -/
  gwrong : ℚ
  /-- median `d / (2B)` on X1-A -/
  medianR : ℚ
  /-- fraction of X1-A edges certified only by the graph bound, their number and the wrong ones among them -/
  fracNew : ℚ
  nNew : ℕ
  nWrongNew : ℕ
  /-- energy-adaptive (P4) X1 graphs, protocol-matched calibration: graph coverage -/
  adaptCov : ℚ
  /-- graph certificates checked against a higher reference (W1-F12 on X2, experiment on X1), the number
  reversed, and the number reversed although the gap exceeded `d + u*` -/
  nCertHigher : ℕ
  nRevHigher : ℕ
  nRobustRev : ℕ
  /-- median graph bound `d` on X1-A and the reference-resolution margin `u*` (kcal/mol) -/
  medianD : ℚ
  uStar : ℚ
  /-- exact binomial power to reject graph coverage 0.95 when it is 0.90, with the X1-A graph count -/
  power090 : ℚ
  /-- X2 (C8H8) all-pairs edge coverage against W1-F12 -/
  x2EdgeCov : ℚ
  /-- automated leakage assertions (X-B), byte-identical rerun (X-R), consistency gate with Stage 1 -/
  leakageOk : Bool
  rerunIdentical : Bool
  gateOk : Bool

/-- The criteria of `S2_PROTOCOL.md` §6. -/
inductive XCrit
  | A | E | C | D | G | S | H | U | B | P | two
  deriving DecidableEq, Repr

/-- Test of each criterion. -/
def xTest (I : S2Input) : XCrit → Bool
  | .A => decide (85 / 100 ≤ I.gcov) && decide (95 / 100 ≤ I.gcovHi)
  | .E => decide (90 / 100 ≤ I.ecov)
  | .C => decide (I.gwrong ≤ 1 / 10)
  | .D => decide (I.medianR ≤ 3 / 5)
  | .G => decide (1 / 20 ≤ I.fracNew) &&
      (if I.nNew < 20 then decide (I.nWrongNew = 0) else decide ((I.nWrongNew : ℚ) ≤ (I.nNew : ℚ) / 20))
  | .S => decide (85 / 100 ≤ I.adaptCov)
  | .H => decide ((I.nRevHigher : ℚ) ≤ (max 1 I.nCertHigher : ℕ) / 20) && decide (I.nRobustRev = 0)
  | .U => decide (I.uStar < I.medianD)
  | .B => I.leakageOk
  | .P => decide (4 / 5 ≤ I.power090)
  | .two => decide (90 / 100 ≤ I.x2EdgeCov)

/-- Final research status (the four options of the Stage-2 brief). -/
inductive Status
  | A_abandon | B_narrowConditional | C_robustLimitedDomain | D_broad | void
  deriving DecidableEq, Repr

/-- K1: external coverage fails materially. -/
def k1 (I : S2Input) : Bool := !(xTest I .A && xTest I .E)

/-- The mapping of `S2_PROTOCOL.md` §7. Status D is never reachable with one external data set at one level. -/
def s2Status (I : S2Input) : Status :=
  if !(I.leakageOk && I.rerunIdentical && I.gateOk) then .void
  else if k1 I && !xTest I .C then .A_abandon
  else if k1 I || !xTest I .P || !xTest I .H || !xTest I .U then .B_narrowConditional
  else if [XCrit.A, .E, .C, .D, .G, .S, .H, .U, .P].all (xTest I) then .C_robustLimitedDomain
  else .B_narrowConditional

/-- Answer to the final central question. -/
def centralAnswer : Status → String
  | .C_robustLimitedDomain => "YES"
  | .B_narrowConditional => "PARTIALLY"
  | .A_abandon => "NO"
  | .D_broad => "YES"
  | .void => "NO"

end DRQR.S2
