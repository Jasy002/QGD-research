module

public import Mathlib

/-!
# Stage 1: the pre-registered decision rule

Executable form of criteria S1-A … S1-P and of the three-layer / overall mapping fixed in
`analysis/S1/S1_PROTOCOL.md` §6–§7 (committed before any Stage-1 statistic was computed). The recorded
statistics are in `RequestProject/S1Data.lean`; the evaluation is in `RequestProject/S1Decision.lean`; the
Python twin is `analysis/S1/scripts/s1_decide.py`.

All statistics refer to the TEST graphs of the formula-disjoint split B, graph type P1 (each of up to 10
anchors joined to its most Morgan-similar isomer), bond-corrected errors, graph-max calibration (M-GM),
`α = 0.05`. Thresholds are pre-registered decision criteria, not derived constants.
-/

@[expose] public section

namespace DRQR.S1

/-- Decision-bearing statistics of one primary MultiXC-QM9 level. -/
structure SLevel where
  name : String
  /-- graph coverage `P(∀ e ∈ G, s_e ≤ d_e)` over TEST graphs and its Clopper–Pearson upper limit -/
  gcov : ℚ
  gcovHi : ℚ
  /-- fraction of TEST graphs with at least one wrong certified edge, and its CP upper limit -/
  gwrong : ℚ
  gwrongHi : ℚ
  /-- median of `d^graph / (2B)` -/
  medianR : ℚ
  /-- fraction of TEST edges certified only by the graph bound (`d^graph < Δ̂ ≤ 2B`) and the wrong fraction among them -/
  fracNew : ℚ
  fracWrongNew : Option ℚ
  /-- graph coverages of the eligible leave-one-element-class-out holdouts -/
  loeo : List ℚ
  /-- aromatic-holdout graph coverage -/
  aromCov : ℚ
  /-- energy-adaptive (P4) graphs, protocol-matched calibration: graph coverage and CP upper limit -/
  adaptCov : ℚ
  adaptCovHi : ℚ
  /-- median `d^graph` of P1 and of random-isomer P2 graphs, and median `d^graph / (2 B_atoms)` -/
  medDP1 : ℚ
  medDP2 : ℚ
  medRatoms : ℚ
  /-- robust graph-only certifications with a 1 kcal/mol reference margin, per TEST edge -/
  robustNew : ℚ
  /-- exact binomial power to reject graph coverage 0.95 when it is 0.90 -/
  power090 : ℚ

/-- Everything the Stage-1 decision reads. -/
structure S1Input where
  levels : List SLevel
  /-- all automated leakage assertions passed (S1-B) -/
  leakageOk : Bool
  /-- two final runs gave byte-identical result files (S1-J) -/
  rerunIdentical : Bool
  /-- the graph-max theorem (`DRQR.S1.graph_max_simultaneous_coverage`) is proved and matches the
  implementation (S1-K); recorded as an input because a proof is not a Boolean datum -/
  formalOk : Bool

/-- `x ≤ t` where a missing value compares false. -/
def leOpt (x : Option ℚ) (t : ℚ) : Bool :=
  match x with
  | some a => decide (a ≤ t)
  | none => false

/-- The per-level criteria. -/
inductive Crit
  | A | C | D | E | F | G | H | I | P
  deriving DecidableEq, Repr

/-- Per-level test of each criterion (`S1_PROTOCOL.md` §6). -/
def sTest : Crit → SLevel → Bool
  | .A, L => decide (92 / 100 ≤ L.gcov) && decide (95 / 100 ≤ L.gcovHi)
  | .C, L => decide (L.gwrong ≤ 1 / 20) && decide (L.gwrongHi ≤ 1 / 10)
  | .D, L => decide (L.medianR ≤ 3 / 5)
  | .E, L => decide (1 / 20 ≤ L.fracNew) && leOpt L.fracWrongNew (1 / 20)
  | .F, L => !L.loeo.isEmpty && L.loeo.all (fun c => decide (85 / 100 ≤ c)) && decide (85 / 100 ≤ L.aromCov)
  | .G, L => decide (92 / 100 ≤ L.adaptCov) && decide (95 / 100 ≤ L.adaptCovHi)
  | .H, L => decide (L.medDP1 < 85 / 100 * L.medDP2) && decide (L.medRatoms ≤ 3 / 5)
  | .I, L => decide (1 / 50 ≤ L.robustNew)
  | .P, L => decide (4 / 5 ≤ L.power090)

/-- A criterion holds on a majority: at least 3 of the 4 primary levels. -/
def sHolds (I : S1Input) (c : Crit) : Bool :=
  decide (3 ≤ I.levels.countP (sTest c))

/-- Layer outcomes. -/
inductive Layer
  | pass | conditional | fail
  deriving DecidableEq, Repr

/-- Layer 1, statistical validity: PASS if A, F, P; CONDITIONAL if A only; FAIL if not A. -/
def layer1 (I : S1Input) : Layer :=
  if !sHolds I .A then .fail else if sHolds I .F && sHolds I .P then .pass else .conditional

/-- Layer 2, certification safety: PASS if C and G; CONDITIONAL if C only; FAIL if not C. -/
def layer2 (I : S1Input) : Layer :=
  if !sHolds I .C then .fail else if sHolds I .G then .pass else .conditional

/-- Layer 3, scientific utility: PASS if D, E, H, I; CONDITIONAL if D and E only; FAIL otherwise. -/
def layer3 (I : S1Input) : Layer :=
  if !(sHolds I .D && sHolds I .E) then .fail else if sHolds I .H && sHolds I .I then .pass else .conditional

/-- Overall Stage-1 status. -/
inductive Status
  | survives | narrowed | fails
  deriving DecidableEq, Repr

/-- The pre-registered overall mapping (`S1_PROTOCOL.md` §7). -/
def s1Status (I : S1Input) : Status :=
  if !(I.leakageOk && I.rerunIdentical && I.formalOk) then .fails
  else if layer1 I = .fail || layer2 I = .fail || layer3 I = .fail then .fails
  else if layer1 I = .pass && layer2 I = .pass && layer3 I = .pass then .survives
  else .narrowed

end DRQR.S1
