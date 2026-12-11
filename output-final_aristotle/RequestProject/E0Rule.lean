module

public import Mathlib

/-!
# E0: the pre-registered decision rule

This file states, as executable Lean definitions, the decision rule fixed in
`analysis/E0/E0_PROTOCOL.md` §9. That protocol was committed before any pairwise statistic was computed.
The recorded statistics are in `RequestProject/E0Data.lean`. The theorems applying the rule to them are in
`RequestProject/E0Decision.lean`.

Per primary level the rule reads the following summary statistics (held-out test pairs):

* `tauG = d_A / (2 B_m)`: edge tightness against the global empirical envelope.
* `rALo`, `rAHi`: 95 % bootstrap CI of `R_A = median|Δb|(similar) / median|Δb|(random)`.
* `coverage`: held-out coverage of the calibrated edge bound `d_A`.
* `spearmanHi`: upper CI of Spearman(similarity, `|Δb|`).
* `ctrlLo`, `ctrlHi`: CI of the confound-control ratio. For MultiXC-QM9 this is most-similar vs random
  isomer; for GMTKN55 it is similar vs energy-scale-matched pairs.
* `tauL`: edge tightness against local (family) envelopes.
* the per-family `R_A` and leave-one-family-out `R_A`.

All thresholds (0.5, 0.7, 0.85, 0.9) are **pilot decision criteria** inherited from Stage 4, not derived
constants. Nothing in this file is a statement about chemistry. It only fixes what the rule concludes from
given numbers.
-/

@[expose] public section

namespace DRQR.E0

/-- Per-family statistics. `rA = none` / `lofoRA = none` encode a NaN (too few pairs). -/
structure FamilyStat where
  name : String
  nA : ℕ
  rA : Option ℚ
  lofoRA : Option ℚ

/-- Decision-bearing summary statistics of one primary fidelity level. -/
structure LevelStat where
  name : String
  tauG : ℚ
  rALo : ℚ
  rAHi : ℚ
  coverage : ℚ
  spearmanHi : ℚ
  ctrlLo : ℚ
  ctrlHi : ℚ
  tauL : ℚ
  families : List FamilyStat

/-- One dataset: its primary levels, the majority count (3 of 4 for MultiXC-QM9, 4 of 5 for GMTKN55),
and the point `R_A` of the three similarity metrics at the PBE-type level (criterion S5). -/
structure DatasetStat where
  levels : List LevelStat
  majority : ℕ
  metricRA : List ℚ

/-- `x < t`, where a NaN (`none`) compares false (as in the analysis script). -/
def ltOpt (x : Option ℚ) (t : ℚ) : Bool :=
  match x with
  | some a => decide (a < t)
  | none => false

/-- The `R_A` values of the families with at least 30 similar pairs (NaNs dropped). -/
def eligibleRA (L : LevelStat) : List ℚ :=
  (L.families.filter (fun f => decide (30 ≤ f.nA))).filterMap FamilyStat.rA

/-- S6 at one level. At least 75 % of eligible families have `R_A < 0.7`, and every leave-one-family-out
`R_A` is `< 0.7`. -/
def s6Level (L : LevelStat) : Bool :=
  decide (0 < (eligibleRA L).length) &&
  decide (3 * (eligibleRA L).length ≤ 4 * (eligibleRA L).countP (fun x => decide (x < 7 / 10))) &&
  L.families.all (fun f => ltOpt f.lofoRA (7 / 10))

/-- The eight pre-registered support criteria. -/
inductive Criterion
  | S1 | S2 | S3 | S4 | S5 | S6 | S7 | S8
  deriving DecidableEq, Repr

/-- The per-level test of each criterion (S5 is dataset-level; see `supports`). -/
def levelTest : Criterion → LevelStat → Bool
  | .S1, L => decide (L.tauG ≤ 1 / 2)
  | .S2, L => decide (L.rAHi < 7 / 10)
  | .S3, L => decide (9 / 10 ≤ L.coverage)
  | .S4, L => decide (L.spearmanHi < 0)
  | .S5, _ => true
  | .S6, L => s6Level L
  | .S7, L => decide (L.ctrlHi < 85 / 100)
  | .S8, L => decide (L.tauL ≤ 7 / 10)

/-- A dataset supports a criterion. S5 requires the point `R_A < 0.7` for all three similarity metrics. Every
other criterion must hold on a majority of the primary levels. -/
def supports (D : DatasetStat) : Criterion → Bool
  | .S5 => D.metricRA.all (fun x => decide (x < 7 / 10))
  | c => decide (D.majority ≤ D.levels.countP (levelTest c))

/-- All of S1–S8 are supported. -/
def allSupported (D : DatasetStat) : Bool :=
  [Criterion.S1, .S2, .S3, .S4, .S5, .S6, .S7, .S8].all (supports D)

/-- Fail condition (a): `tauG ≥ 0.7` on a majority of the levels. -/
def failA (D : DatasetStat) : Bool :=
  decide (D.majority ≤ D.levels.countP (fun L => decide (7 / 10 ≤ L.tauG)))

/-- Fail condition (b): lower CI of `R_A` is `≥ 0.85` on a majority of the levels. -/
def failB (D : DatasetStat) : Bool :=
  decide (D.majority ≤ D.levels.countP (fun L => decide (85 / 100 ≤ L.rALo)))

/-- Fail condition (c): the confound-control CI contains 1 on a majority of the levels. -/
def failC (D : DatasetStat) : Bool :=
  decide (D.majority ≤ D.levels.countP (fun L => decide (L.ctrlLo ≤ 1 ∧ 1 ≤ L.ctrlHi)))

/-- A dataset fails if any of the fail conditions (a), (b), (c) holds. -/
def fails (D : DatasetStat) : Bool := failA D || failB D || failC D

/-- The three possible E0 outcomes. -/
inductive Verdict
  | pass | conditionalPass | fail
  deriving DecidableEq, Repr

/-- The pre-registered E0 verdict from the two datasets:
* PASS if both datasets support S1–S8;
* FAIL if both datasets fail;
* CONDITIONAL PASS otherwise. -/
def e0Verdict (qm9 gmtkn55 : DatasetStat) : Verdict :=
  if allSupported qm9 && allSupported gmtkn55 then .pass
  else if fails qm9 && fails gmtkn55 then .fail
  else .conditionalPass

end DRQR.E0
