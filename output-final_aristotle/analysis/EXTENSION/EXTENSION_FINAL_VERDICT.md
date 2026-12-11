# EXTENSION_FINAL_VERDICT

## Final decision

**B. EXTENSION SURVIVES AS A REFINED CONDITIONAL METHOD**

This decision follows the pre-registered rules (`EXTENSION_PROTOCOL.md` §5; `results/ext_results.json → verdicts`).
Exactly one component survives: size-band Mondrian calibration (C_size). The combined framework is not retained.
C and D are excluded: no new algorithmic framework survives and no new formal theory was proved (every proved
statement is elementary / known). The refinement is narrow. It adds a formal per-size-band guarantee **within** the
calibrated size range and abstains outside it. The bulk of the stage's scientific output is negative: impossibility
results, infeasibility results and failed components.

## Scientific importance audit (Part XXI)

| question | answer | evidence |
|---|---|---|
| 1. Reduces false molecular order decisions? | In distribution, all valid components had 0 wrong certificates on QM9T (A: 2), but they certify fewer pairs; a uniformly conservative threshold does the same. Externally: no reduction. On X2ALL, E_flag increased wrong certificates. | Table 1 |
| 2. Reduces expensive reference calculations? | **No.** Every valid extension avoids ≤ as many molecules as A, except Bonferroni-equivalent F_bf on X1A (10 vs 6). | EXTENSION_DECISION_UTILITY |
| 3. Reliable under chemical distribution shift? | **No.** Shift-aware variants are vacuous (no support overlap) or leave X3 coverage at 0.875. | EXTENSION_SHIFT_ANALYSIS |
| 4. Interpretable uncertainty? | Partly: C_size gives a per-band coverage statement, and the T1b form makes any shift allowance explicit as `σ̂ε` at level `1 − α − ρ`. | EXTENSION_THEORY |
| 5. Identifies when to abstain? | Only trivially: abstain outside the calibrated size range (C_size, E_support). The calibrated risk scores did not locate the failures. | EXTENSION_FAILURE_ANALYSIS |
| 6. Distinguishes approximate-method error from reference uncertainty? | Formally yes (T3). Empirically, the X2 failures are model errors (24.8 and 35.3 kcal/mol ≫ 1.7 kcal/mol reference disagreement). A calibrated reference bound is infeasible. | EXTENSION_REFERENCE_ANALYSIS |
| 7. Reproducible decision rule? | Yes: byte-identical reruns and a pre-registered mechanical verdict. | EXTENSION_REPRODUCIBILITY |

Practical importance of the extension is **not** claimed.

## BEFORE vs AFTER (Part XXII)

| dimension | existing method | proposed extension (retained part) | evidence | statistical strength | formal strength | practical benefit | remaining limitation |
|---|---|---|---|---|---|---|---|
| mathematical rigor | graph-level guarantee (Lean) | + 16 Lean statements pinning down what extensions can / cannot guarantee | Lean build, standard axioms | — | elementary but machine-checked | clarifies claims | no new theorem |
| statistical validity | marginal graph-level coverage under F1 | + optional size-band-conditional coverage (C_size) | QM9T band coverage 0.964–0.981 | non-confirmatory; bands 53–72 test graphs | frozen theorem per band + `mondrian_marginal` | explicit per-size validity | 34 % fewer certificates; bands ≤ 9 heavy atoms only |
| chemical relevance | isomer order vs G4(MP2), C/H/N/O/F ≤ 9 heavy atoms (+ small external sets) | unchanged; calibrated risk flags shown to be misleading | X2ALL 4 vs 2 wrong | post hoc | — | a warning, not a capability | failure chemistry absent from calibration |
| external validity | 15 external certificates, 0 wrong; coverage 0.875 on X3 | none gained; shift-aware variants vacuous | B_w: 0 % finite thresholds on X1/X3 | — | impossibility (T1a) | none | G1, G8 open |
| computational utility | 432 more molecules avoided than 2B on QM9T | none gained | DECISION_UTILITY | — | optimal within valid class (T5a) | none | no gain over Bonferroni established |
| interpretability | one bound per edge | shift and reference allowances expressed as explicit, assumption-labelled terms | THEORY T1b, T3 | — | Lean | modest | parameters not estimable |
| reproducibility | byte-identical | byte-identical (two runs, fresh clone) | hashes | — | — | — | literature queries are date-dependent |
| novelty | D (integration / application) | E (incremental application) for every extension item | NOVELTY_AUDIT | — | — | — | no A/B/C contribution |

## Answers to the final questions (Part XXVII)

**1. What was genuinely new?** Nothing at the level of mathematical theory or statistical methodology.
* New in this project: machine-checked, pipeline-specific formal statements. These are the arbitrary-shift
  impossibility, the LP-coupling form of the shift allowance, the tight model-plus-reference composition, the
  15-pair infeasibility, Bonferroni tightness, optimality of certify-all-resolvable within the valid class, and the
  invalidity of adaptive risk allocation.
* New empirical findings: support-overlap failure, misleading calibrated risk flags, negligible within-graph
  dependence.
* The application of Mondrian calibration by size band to the graph-max score.

**2. What was already known?** All the underlying mathematics:
* weighted, TV-robust and LP-robust conformal prediction;
* Mondrian / group-conditional validity and the impossibility of pointwise conditional coverage;
* union-bound composition and Bonferroni tightness;
* risk control, selective classification and deferral;
* the pitfalls of post-selection allocation.

**3. Which gaps were closed?**
* **G2** partially: size-band validity within the QM9 size range.
* **G4** closed negatively: the frozen rule is already the valid optimum.
* **G5** closed negatively: no dependence gain.
* **G9** answered: no new conformal theorem.

**4. Which gaps remain?**
* G1 shift: impossible without unverifiable assumptions; vacuous in practice.
* G3 reference uncertainty: no calibration data.
* G6 cost-aware construction: not pursued.
* G7 failure-aware applicability: calibrated scores failed.
* G8 transferability.
* G10 necessity beyond Bonferroni: not established.

**5. What theorem was actually proved?** The 16 statements in `RequestProject/ExtensionTheory.lean` (no `sorry`,
standard axioms). They are elementary; none is a new conformal-prediction theorem. The per-band guarantee of C_size
is the frozen `graph_max_simultaneous_coverage` applied within bands, combined with `mondrian_marginal`.

**6. What experiments support it?** The pre-registered one-component-at-a-time evaluation on QM9T, X1A, X2G and
X3A, with the post-hoc X2ALL, run twice with identical hashes. For C_size: QM9T band coverage 0.925–0.944 → 0.964–0.981
and composition-class minimum 0.857 → 0.929. All of this is non-confirmatory, because every evaluation set had been
seen for the baseline.

**7. What failed?**
* B_w: vacuous under the real shifts.
* B_tv: X3 coverage unchanged.
* C_comp: CHO class coverage 0.833.
* D_ref: infinite bound.
* E_flag: 4 vs 2 wrong on X2ALL.
* E_sigma: no benefit.
* E_support: vacuous externally.
* F_bf: identical to Bonferroni.
* F_adapt: invalid, 5 vs 2 wrong.
* G: not retained.
* The "Risk-Aware Certification Graph" name: discarded.

**8. What assumptions are required?**
* For the frozen method: formula-graph exchangeability (F1), the frozen graph rule, no reference leakage, and G4(MP2)
  as the reference.
* For C_size additionally: i.i.d. / within-band exchangeability of formula graphs, pre-specified bands, and at least
  19 calibration graphs per band (33 / 38 / 72 available).
* No assumption about QM9 → X1/X2/X3 exchangeability is made for any extension claim.

**9. What is the strongest defensible final claim?** "Under formula-graph exchangeability, the calibrated classical
filter certifies isomer energy orderings relative to G4(MP2) with a formal graph-level guarantee. An optional
size-band calibration adds a per-band guarantee for molecules with ≤ 9 heavy atoms, at a cost of about one third of
the certificates. Formal analysis shows that distribution-free shift robustness, calibrated reference-aware
certification with the available data, tighter-than-Bonferroni graph risk from graph structure on these data, and
data-adaptive risk allocation are unattainable or invalid. Consequently, the existing conditional method is
essentially the strongest defensible formulation on the available data."

**10. Is the project now ready for manuscript claim freeze?** **Yes.** This covers the narrow claims of
`../FINAL/FINAL_CLAIM_FREEZE.md` §1, the optional size-band variant (claims 1–2 of `EXTENSION_CLAIM_EVIDENCE.md`)
and the negative / impossibility results (claims 3–11). No further stage is proposed (Part XXIV).
