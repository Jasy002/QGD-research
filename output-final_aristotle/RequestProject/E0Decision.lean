module

public import RequestProject.E0Data

/-!
# E0: applying the pre-registered rule to the recorded statistics

The rule is `RequestProject/E0Rule.lean`; the data are `RequestProject/E0Data.lean`. Each theorem below is a
finite, kernel-checked evaluation of the rule on the recorded numbers.

What this does and does not establish. It shows that the E0 verdict, and each per-criterion outcome, follows
from the recorded summary statistics by exactly the pre-registered thresholds. It does **not** verify the
statistics themselves: bootstrap CIs, quantiles and medians were computed by the Python analysis in
`analysis/E0/scripts`. It is also not a statement about chemistry beyond those numbers.
-/

@[expose] public section

namespace DRQR.E0

/-- **E0 verdict.** Under the pre-registered rule the recorded statistics give CONDITIONAL PASS. -/
theorem e0_verdict_observed : e0Verdict qm9Primary gmtkn55Primary = .conditionalPass := by
  decide +kernel

/-- MultiXC-QM9 supports all eight criteria S1–S8. -/
theorem qm9_all_supported : allSupported qm9Primary = true := by decide +kernel

/-- MultiXC-QM9 triggers none of the fail conditions. -/
theorem qm9_not_fails : fails qm9Primary = false := by decide +kernel

/-- GMTKN55 fails, through fail condition (c): the energy-scale-control CI contains 1 on at least 4 of the 5
levels. -/
theorem gmtkn55_failC : failC gmtkn55Primary = true := by decide +kernel

/-- GMTKN55 does not trigger fail conditions (a) or (b). -/
theorem gmtkn55_not_failA_failB : failA gmtkn55Primary = false ∧ failB gmtkn55Primary = false := by
  decide +kernel

/-- GMTKN55 criterion outcomes: S1, S3, S5 and S8 are supported; S2, S4, S6 and S7 are not. -/
theorem gmtkn55_criteria :
    supports gmtkn55Primary .S1 = true ∧ supports gmtkn55Primary .S2 = false ∧
    supports gmtkn55Primary .S3 = true ∧ supports gmtkn55Primary .S4 = false ∧
    supports gmtkn55Primary .S5 = true ∧ supports gmtkn55Primary .S6 = false ∧
    supports gmtkn55Primary .S7 = false ∧ supports gmtkn55Primary .S8 = true := by
  decide +kernel

/-- GMTKN55: the similar-vs-random criterion S2 fails at **every** primary level, not just on a majority.
No level has an upper CI of `R_A` below 0.7. -/
theorem gmtkn55_S2_fails_every_level :
    gmtkn55Primary.levels.all (fun L => !levelTest .S2 L) = true := by decide +kernel

/-- GMTKN55: the energy-scale control S7 fails at every primary level. -/
theorem gmtkn55_S7_fails_every_level :
    gmtkn55Primary.levels.all (fun L => !levelTest .S7 L) = true := by decide +kernel

/-- MultiXC-QM9: the isomer control S7 (upper CI of most-similar/random isomer ratio `< 0.85`) holds at every
primary level. -/
theorem qm9_S7_every_level : qm9Primary.levels.all (levelTest .S7) = true := by decide +kernel

/-- Post-hoc and exploratory, not decision-bearing: after the bond-additive correction MultiXC-QM9 still
supports S1–S8 and triggers no fail condition. -/
theorem qm9_posthoc_all_supported :
    allSupported qm9BondAdditivePosthoc = true ∧ fails qm9BondAdditivePosthoc = false := by
  decide +kernel

/-- Replacing MultiXC-QM9 by its post-hoc corrected statistics does not change the verdict. -/
theorem e0_verdict_posthoc :
    e0Verdict qm9BondAdditivePosthoc gmtkn55Primary = .conditionalPass := by decide +kernel

/-- Sanity check that the rule is not constant: it can return each of the three verdicts. Feeding the QM9
statistics as both datasets gives PASS, and feeding the GMTKN55 statistics as both gives FAIL. -/
theorem e0Verdict_nontrivial :
    e0Verdict qm9Primary qm9Primary = .pass ∧ e0Verdict gmtkn55Primary gmtkn55Primary = .fail := by
  decide +kernel

end DRQR.E0
