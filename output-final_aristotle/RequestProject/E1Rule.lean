module

public import Mathlib

/-!
# E1: the pre-registered decision rule

This file states, as executable Lean definitions, the decision criteria E1-A … E1-I and the decision
mapping fixed in `analysis/E1/E1_PROTOCOL.md` §8–§9. That protocol was committed before any E1 statistic was
computed. The recorded statistics are in `RequestProject/E1Data.lean`. The theorems applying the rule to
them are in `RequestProject/E1Decision.lean`. The Python twin of this rule is `analysis/E1/scripts/e1_decide.py`.

All statistics refer to the held-out TEST pairs of type P1 (anchor molecule and its most Morgan-similar
isomer), after the pre-specified composition/bond-additive correction, with the normalized split-conformal
edge (method M2) at `α = 0.05`. The thresholds are pre-registered decision criteria, not derived constants.
-/

@[expose] public section

namespace DRQR.E1

/-- Decision-bearing statistics of one primary MultiXC-QM9 level. -/
structure QLevel where
  name : String
  /-- cluster-bootstrap 95 % CI of held-out coverage `P(s ≤ d)` (clusters = formulas) -/
  covLo : ℚ
  covHi : ℚ
  /-- median of `d / (2B)` -/
  medianR : ℚ
  /-- fraction of TEST pairs newly certified: `d < Δ̂ ≤ 2B` -/
  fracNew : ℚ
  /-- false-certification rate among edge certifications and its cluster upper CI (`none`: no certification) -/
  fcr : Option ℚ
  fcrHi : Option ℚ
  /-- formula-disjoint split G2: number of pairs and coverage -/
  g2N : ℕ
  g2Cov : ℚ
  /-- leave-one-family-out coverages of the eligible families -/
  lofo : List ℚ
  /-- median edge of P1 pairs and of random-isomer P2 pairs (same method) -/
  medDP1 : ℚ
  medDP2 : ℚ
  /-- Bonferroni graphs: fraction with a violated edge, and new certifications per TEST P1 pair -/
  bonfViol : ℚ
  bonfNew : ℚ

/-- Statistics of one GMTKN55 level (secondary dataset). -/
structure GLevel where
  name : String
  cov : ℚ
  medianR : ℚ
  fracNew : ℚ
  fcr : Option ℚ

/-- Everything the E1 decision reads. -/
structure E1Input where
  qm9 : List QLevel
  gmtkn55 : List GLevel
  /-- all automated leakage assertions passed (E1-B) -/
  leakageOk : Bool
  /-- two full final runs gave byte-identical result files (E1-I) -/
  rerunIdentical : Bool

/-- `x ≤ t` where a missing value compares false. -/
def leOpt (x : Option ℚ) (t : ℚ) : Bool :=
  match x with
  | some a => decide (a ≤ t)
  | none => false

/-- The per-level QM9 criteria. -/
inductive Crit
  | A | C | D | E | F | G | H
  deriving DecidableEq, Repr

/-- Per-level test of each criterion (`E1_PROTOCOL.md` §8). -/
def qTest : Crit → QLevel → Bool
  | .A, L => decide (95 / 100 ≤ L.covHi) && decide (92 / 100 ≤ L.covLo)
  | .C, L => decide (L.medianR ≤ 3 / 5)
  | .D, L => decide (1 / 20 ≤ L.fracNew)
  | .E, L => leOpt L.fcr (1 / 20) && leOpt L.fcrHi (1 / 10)
  | .F, L => decide (200 ≤ L.g2N) && decide (9 / 10 ≤ L.g2Cov) && !L.lofo.isEmpty &&
      L.lofo.all (fun c => decide (85 / 100 ≤ c))
  | .G, L => decide (L.medDP1 < 85 / 100 * L.medDP2)
  | .H, L => decide (L.bonfViol ≤ 1 / 20) && decide (1 / 50 ≤ L.bonfNew)

/-- A QM9 criterion holds on a majority: at least 3 of the 4 primary levels. -/
def qHolds (I : E1Input) (c : Crit) : Bool :=
  decide (3 ≤ I.qm9.countP (qTest c))

/-- GMTKN55 secondary test at one level. -/
def gTest (L : GLevel) : Fin 4 → Bool
  | 0 => decide (9 / 10 ≤ L.cov)
  | 1 => decide (L.medianR ≤ 3 / 5)
  | 2 => decide (1 / 20 ≤ L.fracNew)
  | 3 => leOpt L.fcr (1 / 20)

/-- GMTKN55 secondary passes: each of its four tests holds on at least 4 of the 5 levels. -/
def gPass (I : E1Input) : Bool :=
  (List.finRange 4).all (fun t => decide (4 ≤ I.gmtkn55.countP (fun L => gTest L t)))

/-- The five permitted E1 decisions. -/
inductive Decision
  | abandon | reformulate | continueStatTheory | continueEmpirical | continueFullGraph
  deriving DecidableEq, Repr

/-- The pre-registered decision mapping (`E1_PROTOCOL.md` §9), applied in order. -/
def e1Decision (I : E1Input) : Decision :=
  if !(qHolds I .A && qHolds I .C && qHolds I .D && I.leakageOk && I.rerunIdentical) then .abandon
  else if !(qHolds I .E && qHolds I .F && qHolds I .G) then .reformulate
  else if !qHolds I .H then .continueStatTheory
  else if !gPass I then .continueEmpirical
  else .continueFullGraph

end DRQR.E1
