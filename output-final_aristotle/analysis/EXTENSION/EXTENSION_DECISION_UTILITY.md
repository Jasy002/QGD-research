# EXTENSION_DECISION_UTILITY (gaps G4, G6, G10)

## 1. Formal decision problem

For every edge `e` of a deployed formula graph:

| quantity | meaning in this project |
|---|---|
| `C_approx` | GFN2-xTB energies of both molecules (already paid; seconds per molecule) |
| `C_reference` | one G4(MP2) calculation per molecule that is sent to the reference. It is shared by all uncertified edges containing the molecule. |
| `C_calibration` | one-time: reference energies of the calibration set (QM9: 36,801 G4(MP2) energies, public) plus, for D_ref, 6 W1-F12 molecules |
| P(wrong certification) | constrained at the graph level: `P(any wrong certificate in G) ≤ α` |
| benefit of avoiding evaluation | `C_reference` × (molecules no longer needed) |

Policy: CERTIFY or ABSTAIN (→ both endpoints computed at the reference level). Objective: minimise expected
reference cost subject to the graph-level risk constraint.

## 2. Solvability (EXTENSION_THEORY T5/T6)

* **Given a calibrated bound, the problem is solved exactly by the frozen rule.** Certify every resolvable edge
  (`certify_all_resolvable_min_evaluations`, `wrong_subset_of_certified_subset`). This is optimal within the policy
  class that stays inside the calibrated guarantee. It is not a claim of optimality over all conceivable procedures.
* **Re-allocating the risk budget after seeing approximate gaps is invalid** (`adaptive_allocation_invalid`:
  76/400 vs 40/400).
* **Pre-data weighted allocation** is NP-hard in general (knapsack; clique-type with shared molecules; prose
  proposition T5c). It is trivial at the frozen graph sizes (≤ 10 edges). With cost-proportional weights it
  coincides with Bonferroni, because all molecules of one formula have the same size.
* **Cost-aware graph construction (G6)** would change the frozen graph rule and inherits both obstacles. It is not
  pursued.

## 3. Empirical utility (QM9T: 181 graphs, 1,534 edges, 2,749 molecules; `EXTENSION_TABLES.md` Table 1)

| method | valid? | certificates | wrong | molecules avoided | vs 2B | extra calibration refs |
|---|---|---|---|---|---|---|
| 2B | yes | 42 | 0 | 61 | 0 | 0 |
| A (frozen) | yes | 287 | 2 | 493 (17.9 %) | +432 | 0 |
| BF = F_bf | yes | 185 | 0 | 312 | +251 | 0 |
| C_size | yes | 190 | 0 | 319 | +258 | 0 |
| C_comp | yes | 243 | 0 | 416 | +355 | 0 |
| E_flag | yes | 274 | 0 | 478 | +417 | 0 |
| G | yes | 150 | 0 | 258 | +197 | 0 |
| D_ref | yes | 0 | 0 | 0 | −61 | 6 (W1-F12) |
| F_adapt | **no** | 481 | 5 | 806 | +745 | 0 |

External sets, molecules avoided by A: X1A 6/126 and X3A 15/108. With one exception, every valid extension avoids **fewer or equally
many** molecules than A on every set. The exception is F_bf (≡ Bonferroni) on X1A: 10 vs 6, but fewer on QM9T
(312 vs 493). The only rule that avoids more everywhere, F_adapt, is invalid and produced more wrong certificates
(5 vs 2 on QM9T).

## 4. Net utility

With the QM9 calibration treated as sunk (it is public), the net utility of A on QM9T is 493 reference calculations
avoided. If the 36,801 calibration energies are charged, no single deployment batch of this size pays them back:
the break-even analysis in `FINAL_UTILITY.md` (frozen) is unchanged by the extension. Every valid extension has net
utility ≤ A's, and D_ref has negative net utility.

## 5. Verdict

* **G4 (decision-aware certification): closed as a negative/clarifying result.** Within the valid policy class the
  frozen decision rule is already cost-minimal, and data-adaptive alternatives are invalid. No new decision method
  survives. F_bf ≡ BF fails the survival rule and F_adapt is excluded as invalid.
* **G6 (cost-aware graph construction): not pursued** (frozen graph rule; complexity and selection obstacles).
* **G10 (practical necessity):** relative to 2B, the frozen method avoids 432 more reference calculations on QM9T
  and 13 more on X3A. Relative to Bonferroni (a standard alternative), the gain is 181 on QM9T and 0 on X3A, and on
  X1A Bonferroni avoids more (10 vs 6). Practical necessity **beyond Bonferroni** is therefore not established.
