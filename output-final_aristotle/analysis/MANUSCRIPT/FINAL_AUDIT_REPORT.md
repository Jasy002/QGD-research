# FINAL AUDIT REPORT (Phases 1 and 4)

Auditor stance: hostile. Objects audited: frozen stages E0, E1, S1, S2, FINAL, EXTENSION (read-only), the Lean
development in `RequestProject/`, and the manuscript package in `analysis/MANUSCRIPT/`. No frozen result, threshold,
rule or verdict was changed. All fixes applied below are documentation, presentation or claim-weakening fixes.

Severity scale: **FATAL** (core claim false or evidence void) · **MAJOR** (claim must be narrowed or evidence added)
· **MODERATE** (must be disclosed / reframed) · **MINOR** (wording/documentation).

## Summary

* FATAL findings: **0**.
* MAJOR findings: **4** (M-1 external validation underpowered; M-2 no advantage over Bonferroni; M-3 validity
  on QM9 is by design / data re-use; M-4 reference-relative correctness). None can be fixed without new data;
  all are handled by narrowing claims (ledger C2, C6, C7–C10) and by explicit disclosure. None blocks a narrowly
  stated manuscript.
* MODERATE: 12. MINOR: 8. All fixable items were fixed (see "Fix applied").

## Item-by-item audit (A–X)

| id | area | finding (hostile) | severity | fixable without new data? | smallest legitimate fix | fix applied |
|---|---|---|---|---|---|---|
| A | Statistical validity | Theorem 1 is correct and matches the implementation (rank k = ⌈(n+1)(1−α)⌉, ∞ if k > n, ties conservative). Validity is marginal over calibration draws, not conditional. | MODERATE | yes | State marginal nature; report Beta 5 % quantile 0.919 | Manuscript §6, §7.4; ledger C1 |
| B | Calibration/test separation | TRAIN/CAL/TEST are formula-disjoint by a fixed hash; σ̂ and corrections fitted on TRAIN only; automated leakage assertions passed (S1-B). **But** QM9 had been inspected in E0/E1 (post-E1 re-analysis). | MAJOR (M-3) | no (no pristine QM9 exists) | Disclose as re-analysis; never call S1 independent confirmation | §7.1, §13 item 6; ledger C2 |
| C | Exchangeability | Holds by design for random formula split only. External sets are not exchangeable with QM9; results there are empirical. | MAJOR (part of M-3/M-1) | no | Restrict theorem claims to exchangeable formula graphs | §6, §9 preamble, §13 item 2 |
| D | Dependence | Edges within a graph share molecules (handled by graph unit). Graphs are independent units by design. Within-graph ICC 0.056/0.063 → little to gain over Bonferroni. Molecules can appear in only one formula (formula-disjoint) → no cross-graph sharing. | MINOR | yes | Report ICC | §8.5; ledger C6 |
| E | Graph-level simultaneous validity | Per-edge methods fail at graph level (0.652–0.807); simultaneous methods restore it. Pseudo-graph ablation (0.94–0.965) shows formula grouping is not the validity source. | MODERATE | yes | Reframe: simultaneity + design are the source | §8.1; ledger C3 |
| F | Multiple testing | Four levels × five methods × several sets, no multiplicity adjustment; levels share test graphs. | MODERATE | yes | Label comparisons descriptive; no significance claims | §7.4, §13 item 11 |
| G | Selection effects | Graph-max was suggested by E1's failure on the same QM9 data; X2 all-pairs analysis post hoc; hydrocarbon subgroup identified post hoc. | MODERATE | yes | Disclose each as post hoc / exploratory | §7.1, §9.3, §11.1 |
| H | Post-selection inference | Selection of edges to certify *inside* a graph is covered (Corollary 2). Selection of the *method* after seeing QM9 is not covered by any theorem; extension-stage results are exploratory. Adaptive budget allocation was invalid (5 vs 2 wrong). | MODERATE | yes | State limits; keep size-band exploratory | §6 (iv), §10, §11.3 |
| I | Finite-sample validity | Exact finite-sample statement (k/N = 137/144). Correct. | — (pass) | — | — | — |
| J | Confidence intervals | CP intervals over graphs are correct but describe the realised (calibration-conditional) coverage; theorem is marginal. X2 CP interval over edges is meaningless (one graph) and is not reported as a coverage CI. | MODERATE | yes | Explain interpretation; mark X2 "not a coverage sample" | §7.4; Table 4 |
| K | Power | X1 power 0.371, X3 0.211. Internally, the pre-registered S1-P criterion passed (power 0.812 at true coverage 0.90 with 181 graphs, i.e. 0.95 vs 0.90 barely distinguishable; 0.95 vs 0.93 not), but all subgroup tests are underpowered (14–102 graphs). Coverage deviations of 0.05 are undetectable externally. | MAJOR (M-1) | no | Report as underpowered; no "validated" language | §9, §13 item 5; ledger C7, C8 |
| L | Distribution shift | No guarantee under shift (formal and empirical); density-ratio weighting vacuous (classifier accuracy 1.000); TV bound unhelpful. | MAJOR (M-1) | no | State explicitly; keep negative results | §6, §9, §11; ledger C13, C14 |
| M | External validation | Pre-registered ≥ 180 external graphs not met (X3: 16). X1 below 5 % usefulness threshold. X2 failed (2/180 wrong; 2B dominated). | MAJOR (M-1) | no (would need new G4(MP2) data) | Call it "limited and underpowered"; report failures | §9; ledger C7–C9 |
| N | Chemical-space coverage | QM9 ≤ 9 heavy atoms, C/H/N/O/F, one conformer; aromatic holdout 0.667 at PBE/SZ; CH graphs 0.714–0.857; polyynes adversarial. | MODERATE | yes | Domain restriction and failure classes in main text | §11.1, §13 items 3, 7; ledger C11 |
| O | Reference uncertainty | G4(MP2)–W1-F12 95th percentile 1.686 kcal/mol from 15 pairs; no conformal bound possible (α < 1/16 impossible); 1 kcal/mol margin lowers coverage to 0.851–0.939. | MAJOR (M-4) | no | Certificates stated as G4(MP2)-relative only | §3, §9.4, §13 item 1; ledger C10 |
| P | G4(MP2) interpretation | G4(MP2) is a reference, not truth; G4(MP2) vs experiment 13/77 opposite orders on X1 (thermal terms, unreported experimental uncertainty). | MODERATE | yes | Descriptive only; no error-rate interpretation | §9.4 |
| Q | Higher-level reference comparison | Only C8H8 (W1-F12); single chemical family; strained cages dominate failures. | MODERATE | no | Disclose as adversarial single graph | §9.3 |
| R | Computational cost | Savings exclude 36,801 calibration evaluations; break-even ≈ 2,831 X3-sized deployments; wall-clock of G4(MP2) not measured; BF savings comparable. | MAJOR→narrowed (part of M-2) | yes (accounting disclosure) | Conditional wording everywhere | §7.5, §8.4, §13 item 9; ledger C5 |
| S | Reproducibility | Clean clone: S1, S2, FINAL byte-identical; EXTENSION identical up to 1e-13 float round-off. X1/X3 GFN2-xTB recomputation depends on tblite version (not re-run from scratch; frozen CSVs used). | MINOR | yes | Checklist with PARTIAL where applicable | REPRODUCIBILITY_CHECKLIST.md |
| T | Lean formalisation | Build passes, no `sorry`, standard axioms. **But**: Lean does not verify Python correspondence; `marginal_not_groupwise`, `adaptive_allocation_invalid`, `arbitrary_shift_impossible` are small counterexamples/constructions; several decision-layer files merely encode frozen numbers (`*Data.lean`, `*Decision.lean`). | MODERATE | yes | Describe precisely; never call Lean results "new theorems" | §6, Table 6, §13 item 12; ledger C14 |
| U | Literature overlap | Max-score simultaneous calibration [diquigiovanni2022]; max-rank vs Bonferroni [maxrank2023]; group-level conformal [dunn2023, lee2023hier]; certify-or-abstain [ccc2026]. | MAJOR for any novelty-theory claim; MODERATE otherwise | yes | Position as integration/application | §2, §12.2; LITERATURE_POSITIONING.md |
| V | Novelty | Category C (integration/application); size-band = D. | MODERATE | yes | Safe/forbidden statements | NOVELTY_STATEMENT.md |
| W | Quantum relevance | No quantum computation anywhere; the original research question mentions hybrid quantum–classical allocation. | MODERATE | yes | Motivation only; explicit "not tested" | §1, §12.4, §13 item 14; ledger C15 |
| X | Manuscript claims | Initial draft risks: "first", "superior", "validated", "guaranteed savings", "exact". Automated scan + manual review: all remaining hits negated/limiting. X3 graph-size comparability and polyyne failure class needed explicit statement. | MINOR | yes | Two limitation-only ledger amendments (A1, A2); wording fixes | REVISION_LOG.md; PRESUBMISSION_CHECKLIST.md |

### Additional hostile findings (not in the A–X list)

| id | finding | severity | handling |
|---|---|---|---|
| Z1 | X2 all-pairs graph lies outside the P1 graph rule; on it 2B certified 384/0 wrong vs GM 180/2 — the calibrated bound is not tighter for dissimilar pairs (median d/(2B) 1.534). | MAJOR→disclosed | ledger C4 limitation, C9; §8.3, §9.3 |
| Z2 | Size-band per-band coverage is matched by Bonferroni (0.964/0.943/0.972, 185 certificates). | MODERATE | ledger C12; §10 |
| Z3 | User-supplied summary says "45 C8H8 isomers"; the frozen data contain 44 distinct isomers (946 = 44·43/2 pairs); the source publication reports 45 isomers. | MINOR (terminology) | manuscript uses "44 distinct C8H8 isomers" (Table 1, §7.2, §9.3) |
| Z4 | User-supplied summary gives X1 cost saving implicitly via "16–31 %"; the frozen QM9 range across all four levels is 1.8–31.1 % (PBE/SZ 1.8 %). | MINOR | manuscript states "2–31 %" with per-level values |
| Z5 | "Newly certified beyond 2B" fractions (17.1/14.1/22.9 %) are graph-only certifications; PBE/SZ 2.3 % — the "14–23 %" range holds for three of four levels only. | MINOR | stated as "at three of four levels" |
| Z6 | X3 approximate order wrong on 8/72 edges; none certified. Positive for safety but based on 16 graphs. | MINOR | §9.2 |

## Phase 4 — Final validation check

| # | question | assessment | new experiment necessary? |
|---|---|---|---|
| 1 | Internal validation | Adequate for the narrow in-distribution claim (181 graphs, 4 levels, 200 re-splits). | No |
| 2 | X1 | Underpowered but honestly reported; enlarging requires new G4(MP2) data not available in the project. | No (for the narrow claim) |
| 3 | X2 | Adversarial failure documented; it is a negative result, not a coverage estimate. | No |
| 4 | PAF64 (X3) | 16 graphs; target 180 not met; reported as limited. More data would strengthen but is not needed to support the *weakened* claim. | No |
| 5 | Size-band | Exploratory; claim limited accordingly. | No |
| 6 | Higher-level reference | Only 15 pairs; claim restricted to G4(MP2)-relative correctness. A reference-uncertainty bound would require ≥ 19 exchangeable pairs at α = 0.05 plus a new higher-level dataset; this would change the scope (not needed for the frozen claim). | No |
| 7 | Bonferroni comparison | Complete for the "no demonstrated superiority" claim. | No |
| 8 | Shift robustness | Negative result established formally and empirically; no positive shift claim is made. | No |
| 9 | Chemical subgroups | Failure classes documented; underpowered; no uniformity claim made. | No |
| 10 | Savings | Conditional accounting disclosed. | No |
| 11 | Power | Explicitly reported; claims weakened to match. | No |

**NO MAJOR EXPERIMENTAL BLOCKER REMAINS** for the narrow, frozen claim set. Additional external G4(MP2) data
(≥ 169 graphs for power 0.8 at true coverage 0.90) would be required for any *stronger* external-validity claim; that
claim is not made.
