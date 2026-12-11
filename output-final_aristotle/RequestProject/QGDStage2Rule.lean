module

/-!
# QGD-Δ Stage 2: the pre-registered decision rule (`analysis/STAGE2/STAGE2_ENHANCEMENT_PROTOCOL.md` §7.6, §13)

All quantities are integers: certificate differences and CI limits × 10 (lower limits rounded down, upper limits
rounded up, means rounded to nearest), p-values × 10⁴ (rounded up). The margin δ = 15 certificates is `150`.
-/

@[expose] public section

namespace DRQR.QGD2

/-- A paired contrast over training draws: mean difference, draw-bootstrap 95 % CI, Holm-adjusted p. -/
structure Contrast where
  mean10 : Int
  lo10 : Int
  hi10 : Int
  pHolm : Nat
  deriving Repr, DecidableEq

/-- Contrast decisions of protocol §7.6. -/
inductive Decision
  | supported
  | negative
  | equivalent
  | inconclusive
  deriving Repr, DecidableEq

/-- Smallest effect of interest, δ = 15 certificates (× 10). -/
def delta10 : Int := 150

/-- Protocol §7.6: supported / negative / equivalent (CI within ±δ) / inconclusive. -/
def classify (c : Contrast) : Decision :=
  if c.pHolm < 500 ∧ c.mean10 ≥ delta10 ∧ c.lo10 > 0 then .supported
  else if c.pHolm < 500 ∧ c.mean10 ≤ -delta10 ∧ c.hi10 < 0 then .negative
  else if -delta10 ≤ c.lo10 ∧ c.hi10 ≤ delta10 then .equivalent
  else .inconclusive

/-- A contrast is supported after a Bonferroni factor `k` on its raw p-value (used for the rung-A check against
several controls). -/
def supportedBonf (k : Nat) (meanP : Int) (lo : Int) (pRaw : Nat) : Bool :=
  decide (k * pRaw < 500 ∧ meanP ≥ delta10 ∧ lo > 0)

/-- A molecular-stratum contrast: supported if Holm p < 0.05, mean ≥ max(5, 5 % of the comparator mean), CI > 0. -/
structure StratumContrast where
  mean10 : Int
  lo10 : Int
  pHolm : Nat
  compMean10 : Int
  deriving Repr, DecidableEq

def stratumSupported (s : StratumContrast) : Bool :=
  decide (s.pHolm < 500 ∧ s.mean10 ≥ max 50 (s.compMean10 / 20) ∧ s.lo10 > 0)

/-- A raw (unadjusted) contrast used in rung A: mean × 10, CI lower limit × 10, raw p × 10⁴. -/
structure RawContrast where
  mean10 : Int
  lo10 : Int
  pRaw : Nat
  deriving Repr, DecidableEq

/-- Inputs of the §13 status mapping (primary MSE-CV arm, n = 8,000, 20 draws). -/
structure Stage2Input where
  P1 : Contrast
  P2 : Contrast
  P3 : Contrast
  P4 : Contrast
  P5 : Contrast
  P6 : Contrast
  P7 : Contrast
  P8 : Contrast
  /-- Q against each of C11, ND24, U0, MF, C11⊕MF, C11⊕U0. -/
  qVsControls : List RawContrast
  /-- C11⊕Q against each of C11, ND24, U0, MF, C11⊕MF, C11⊕U0. -/
  hybVsControls : List RawContrast
  gateQ : Bool
  gateHyb : Bool
  /-- mean 1,000-shot certificates minus C11, per model (× 10). -/
  shotMinusC11Q : Int
  shotMinusC11Hyb : Int
  /-- low data: (Q − C11, Q − MF) Holm-adjusted contrasts at n = 800, 2,000, 4,000. -/
  lowData : List (Contrast × Contrast)
  /-- strata: (Q − MF, Q − C11) per molecular class. -/
  strata : List (StratumContrast × StratumContrast)
  deriving Repr

/-- The five final statuses of the Stage-2 brief. -/
inductive Status
  | A_robustlyStrengthened
  | B_conditionalRegime
  | C_complementaryNoStandalone
  | D_noQuantumInformation
  | E_insufficientEvidence
  deriving Repr, DecidableEq

def allSupportedBonf (l : List RawContrast) : Bool :=
  l.all fun c => supportedBonf l.length c.mean10 c.lo10 c.pRaw

def rungA (i : Stage2Input) : Bool :=
  (allSupportedBonf i.qVsControls && i.gateQ && decide (i.shotMinusC11Q > 0)) ||
  (allSupportedBonf i.hybVsControls && i.gateHyb && decide (i.shotMinusC11Hyb > 0))

def lowDataSupportedSizes (i : Stage2Input) : Nat :=
  (i.lowData.filter fun p => classify p.1 = .supported ∧ classify p.2 = .supported).length

def rungB (i : Stage2Input) : Bool :=
  decide (lowDataSupportedSizes i ≥ 2) || i.strata.any fun s => stratumSupported s.1 && stratumSupported s.2

def rungC (i : Stage2Input) : Bool :=
  decide (classify i.P1 = .supported ∧ (classify i.P2 = .supported ∨ classify i.P3 = .supported))

def eqOrNeg (c : Contrast) : Bool :=
  decide (classify c = .equivalent ∨ classify c = .negative)

def rungD (i : Stage2Input) : Bool :=
  (eqOrNeg i.P2 || eqOrNeg i.P5) && (eqOrNeg i.P3 || eqOrNeg i.P6)

/-- Protocol §13, applied in the order A, B, C, D, E. -/
def stage2Status (i : Stage2Input) : Status :=
  if rungA i then .A_robustlyStrengthened
  else if rungB i then .B_conditionalRegime
  else if rungC i then .C_complementaryNoStandalone
  else if rungD i then .D_noQuantumInformation
  else .E_insufficientEvidence

/-- If neither beyond-mean-field contrast (P2, P5) is equivalent or negative, status D is impossible. -/
theorem not_D_of_mf_contrasts (i : Stage2Input) (h2 : eqOrNeg i.P2 = false) (h5 : eqOrNeg i.P5 = false) :
    stage2Status i ≠ .D_noQuantumInformation := by
  have hD : rungD i = false := by simp [rungD, h2, h5]
  unfold stage2Status
  rw [hD]
  cases rungA i <;> cases rungB i <;> cases rungC i <;> simp

end DRQR.QGD2
