# Breakthrough mission: search for a stronger research question (discovery and blueprint only)

* `BREAKTHROUGH_RESEARCH_BLUEPRINT.md` is the main report. It has:
  * sections A–W of the brief, the critical-rule checklist and the GO/NO-GO;
  * the 12-item research blueprint required before any implementation.
* `BREAKTHROUGH_LITERATURE_AUDIT.md` is the prior-art record:
  * search scope and limits;
  * a coded table of the closest work;
  * the adversarial "kill" searches;
  * the 16-candidate pool with verdicts.
* `scripts/` holds the three search scripts: `bt_literature.py`, `bt_kill_search.py` (which includes the forward
  citations) and `bt_kill_search2.py`.
* `results/` holds every query, hit count and retrieved record, with abstracts, plus the run logs.

**Machine-checked core** (`RequestProject/QDecisionBand.lean`, namespace `QDB`). There is no `sorry`, and the only
axioms are `propext`, `Classical.choice` and `Quot.sound`.

| Blueprint statement (§K) | Lean declaration |
|---|---|
| K1 Floor characterisation: the sign is determined by exact `g` iff `b < \|g\|` | `sign_determined_iff` |
| K2 Stopping rule is sound; it fires once `2w < \|g\| − b` | `stop_rule_sound`, `stop_rule_fires` |
| K3 Cost laws `T > 2κ/(\|g\|−b)` and `N > 4σ²/(\|g\|−b)²` | `heisenberg_time_suffices`, `sampling_shots_suffice` |
| K4 Chemical accuracy is neither sufficient nor necessary | `chemAcc_not_sufficient`, `chemAcc_not_necessary` |
| K5 Three-regime census is a partition | `regime`, `band_trichotomy` |
| K6 Combined error ≤ αC + αB + αQ | `wrong_decision_prob_le` |

The Lean file proves the deterministic and measure-theoretic steps. It does not prove the following, which the
blueprint states as assumptions:
* the coverage of each confidence interval or confidence sequence;
* conformal validity, which is already formalised for the E1 setting in `E1Theory.lean`;
* the cost models in physical units.

**Freeze respected.**
* No experiment was run and no implementation was started.
* The existing paper, the submitted abstract, QGD-Δ, Stage 1, Stage 2, earlier results, code and manuscript files
  are unchanged.
