# Summary of changes for run 4f8d3105-5d59-4aa8-a368-08ea1d4877f8
I fixed the two items the last run left for your decision, plus four smaller gaps it had listed. The traceability status is now **TRACEABILITY COMPLETE WITH DOCUMENTATION GAPS**: no printed number or methods statement disagrees with the code or the stored results any more. Details are in the new §10 of `FINAL_TRACEABILITY_REPAIR_REPORT.md`. I ran no experiments, and nothing under `analysis/` or any `results/` folder changed.

**1. Exchangeability in finite-shot setups B and C (§3.15).** Reading the code, the guarantee's assumption holds in these setups under the same conditions as in the noiseless evaluation:
- The model, the bond correction and the scale model are all fitted on TRAIN data only.
- Each calibration and test molecule gets shot features from its own seeded random stream, keyed by the molecule index, so calibration and test noise come from the same process.
- Calibration and test come from the same formula-level split.

Training on exact features and then using sampled features is a shift between TRAIN and calibration/test. The guarantee holds for any Δ-model, so this shift costs certificates, not validity. The guarantee also limits the chance that a test graph contains any wrong certificate; it does not limit the share of certificates that are wrong. So the 15–30% wrong-certificate rates don't contradict it. The stored coverages match the nominal 0.951: setup B 0.946 (1,000 shots) and 0.967 (10,000 shots), setup C 0.951–0.960.

- The "author decision pending" note in §3.15 is replaced by this reasoning, in the `.md`, its template and the `.docx`.
- Limitation L16, the manuscript README and `docs/REVIEWER_ATTACK.md` say the same.
- The two setup-B coverage values are new to the manuscript. `generate_tables.py` now writes them into the Table 5 notes from `finite_shot_setupB.json`, so they come out of the table pipeline like the other numbers.

**2. X1 size (§7.2).** X1 now reads "10–14 heavy atoms", which matches the stored X1 molecule file (191 molecules, 10–14 heavy atoms). The old "8–14" was the qubit range over X1 and X2 together. Changed in §7.2 and Table 6 (`.md`, template, `.docx`), `generate_tables.py`, the Table 6 files and registry entry E11. No X1 result changed.

**3. Smaller fixes**
- The unparseable status line in `experiment_registry.yaml` is now quoted, and the file parses.
- Every document in `QGD_Delta_Final/`, and `REVIEWER_ATTACK.md`, now starts with a "superseded" notice pointing to `QGD_Delta_Manuscript/`.
- The finite-shot docstrings now cover all three setups and use the exact values 19.15 and 15.1%.

**Checks**, run on a scratch copy so the stored result files weren't rewritten:
- `generate_tables.py` reproduces every stored table exactly. The one exception was spacing in the corrected Table 6 row; I replaced that file with the regenerated one.
- `manuscript_consistency_audit.py` passes 73 of 73 checks, including the checks for untraceable numbers, identical embedded tables and the `.docx` content.

All the traceability files have been updated to match. Counts are now 112 verified, 7 partially traceable, 0 not traceable and 0 conflicts out of 119 claims.

**Still open** (documentation only):
- Four values are read from stored files and not re-checked by any script.
- Gaps G-01, G-04, G-08, G-11, G-13, G-15 and G-17.
- Two narrative mismatches in older notes: rounded setup-B values in a Stage-2 results file, and "Ordering" versus "Ranking" in the title.
- Holm (1979) still can't be checked against a bibliographic record.
- A few frozen run records under `analysis/` still say "8–14 on X1".

No Lean files were involved, so there are no build targets.

# Summary of changes for run 1f8e8449-c1b5-4e42-b317-6e2bb9502fdc
I fixed all seven documented issues, but the final status is **TRACEABILITY INCOMPLETE**: two items, explained below, need your decision. Full details are in `FINAL_TRACEABILITY_REPAIR_REPORT.md`. I ran no experiments, retrained nothing, and changed no scientific code, seeds, hyperparameters, result/table/figure files or reported numbers. Comparing the manuscript before and after shows no number removed or changed.

**1. C-1, isomer definition.** The code compares the RDKit SMILES strings, which by default keep stereo marks, so stereoisomers count as different isomers. §3.1 now says the comparison is stereo-aware and nothing broader. Fixed in the manuscript `.md`, its template, the `.docx` and `docs/CODE_AUDIT.md`.

**2. C-2, finite-shot calibration.** §3.15 now says that in setups B and C only model training uses exact features; the cross-fitted scale model, calibration and deployment all use shot-sampled features from the same draw. Setups A, B and C stay separate.

**3. Registries.** Setup C and the three Stage-2 analyses (instability diagnostics, low-data, strata) are now entries E14–E17 in `config/experiment_registry.yaml` and `docs/EXPERIMENT_REGISTRY.md`. Setup C also has its own section in `docs/FINITE_SHOT_REGISTRY.md`. Their existing seeds are listed in `config/seeds.yaml`. Every entry points to existing protocols, scripts and stored results only.

**4. X1/X2.** Both trace to stored evidence, labelled "stored-result provenance" in `DATA_PROVENANCE.md` §6:
- They were written by `analysis/QML/scripts/qml_external.py` into `qml_external.json`.
- The same run's log (`rest_run.log`) shows identical counts.
- The B0 counts also match a separate record from an earlier analysis stage.
- No reproduction procedure was invented.

**5. README.** Section numbers now match the final manuscript, the Figure 5 entry names `generate_manuscript_supplement.py` as the generator, and the abstract link points to the current manuscript folder.

**6. "Regenerates every number".** Replaced in §10, contribution 4, the README, `05_FINAL_REPRODUCIBILITY_SUMMARY.md` and `CODE_AUDIT.md`. The new wording says the package "reproduces or verifies the reported numerical results from the provided scripts and stored result artifacts" and names the four values that are read from stored files rather than regenerated. One prose string in `build_manuscript_package.py` was updated so a rebuild keeps the new wording; no logic changed.

**7. Traceability files.** All seven named files were updated, plus `REPRODUCTION_MAP.md`, `TABLE_TRACEABILITY.md` and `CLAIM_STRENGTH_AUDIT.md` so the counts agree. Claims now stand at 112 verified, 6 partially traceable, 0 not traceable and 1 conflict, out of 119.

**Two issues I stopped on instead of resolving:**
- **S-1, setups B and C:** the old §3.15 conclusion that "the exchangeability assumption does not hold" depended on the wrong description of calibration. I did not replace it with a new claim. The manuscript and limitation L16 now carry an explicit "author decision pending" note.
- **C-3, X1 size:** §7.2, Table 6 and registry entry E11 say X1 has "8–14 heavy atoms", but the stored X1 molecules have 10–14. The 8–14 range covers X1 and X2 together (X2 is C8H8, which has 8 heavy atoms). I left it unchanged because it is a reported number and is also typed into `generate_tables.py`. No certificate count, interval or p-value depends on it.

**Remaining gaps** are listed in the report. They include two new minor findings:
- an older line in the experiment registry that a strict YAML parser rejects (no code reads that file);
- superseded documents (`QGD_Delta_Final/`, `docs/REVIEWER_ATTACK.md`) that still carry the old wording.

I edited the manuscript files directly and did not re-run the build or consistency-audit scripts, because those would rewrite result files. No Lean files were involved, so there are no build targets.

## Suggested follow-up

Two items need your decision before the traceability chain is complete. (1) X1's heavy-atom range is printed as "8–14" in §7.2, Table 6 (typed into `generate_tables.py`) and registry E11, but the stored X1 molecules have 10–14; 8–14 is the range across X1 and X2 combined. (2) In §3.15, should the manuscript say anything about whether exchangeability holds in finite-shot setups B and C? The old reason for saying it does not hold was wrong. If you tell me the intended wording, I can apply both changes consistently across the manuscript, the table generator text and the registries.

# Summary of changes for run d111bcf3-e906-49c2-86c2-a61af425c2b4
I've finished the traceability package: all 16 requested files are in `QGD_Delta_Traceability/`. The chain is **not complete**. Every reported number traces cleanly to its result file, but two methods sentences in the manuscript don't describe what the code does. I ran no experiments, retrained nothing, and left the manuscript, scientific code, configs, seeds, results and Lean files untouched. The only computations were checks against stored files: counting stored per-item records, recomputing the exact sign-flip p-values from the stored certificate table, and recomputing the SHA-256 checksums of the 26 data files listed in the data manifest (all match).

**1. Files created**
`PAPER_TO_CODE_TRACEABILITY.md`, `ABSTRACT_TRACEABILITY.md`, `METHOD_TO_CODE_MAP.md`, `MAIN_RESULT_PROVENANCE.md`, `CLASSICAL_CONTROL_TRACEABILITY.md`, `STAGE2_TRACEABILITY.md`, `FINITE_SHOT_TRACEABILITY.md`, `STATISTICS_TRACEABILITY.md`, `FIGURE_TRACEABILITY.md`, `TABLE_TRACEABILITY.md`, `REFERENCE_TRACEABILITY.md`, `CLAIM_STRENGTH_AUDIT.md`, `REPRODUCTION_MAP.md`, `DATA_PROVENANCE.md`, `TRACEABILITY_CONFLICTS.md`, `TRACEABILITY_SUMMARY.md`.

An earlier unfinished run had already written 10 of these files, plus a generator `tools/` folder and a `.gitignore`. I refreshed those 10 files, wrote the other 6, and deleted `tools/` and `.gitignore`, so the folder now holds only the 16 requested files.

**2–5. Counts (119 claims traced)**

| Claim type | Claims | Fully traceable | Partially traceable | Not traceable | Conflict |
|---|---|---|---|---|---|
| Numbers and results | 81 | 75 | 6 | 0 | 0 |
| Methods statements | 26 | 24 | 0 | 0 | 2 |
| Interpretive claims | 12 | 10 | 2 | 0 | 0 |
| **Total** | **119** | **109** | **8** | **0** | **2** |

Other items checked, not counted as claims:
- **Evidence registry:** 134 rows; 105 fully traceable, 29 partially.
- **Tables:** 11; 3 fully, 8 partially, because some values are typed by hand in the table generator (all of them match the evidence).
- **Figures:** 5; 3 fully, 2 partially.
- **References:** 30; 18 fully, 11 checked from metadata only, 1 not traceable (Holm 1979, which has no DOI).
- **Experiments:** 17; 9 fully, 8 partially.

**6. Conflicts**
- **Numbers: none.** All 81 numbers and all 134 registry rows match their result files.
- **C-1, isomer definition:** §3.1 calls the isomer comparison "stereo-agnostic", but the code compares SMILES strings that include stereo marks, so it is stereo-aware.
- **C-2, finite-shot setups B and C:** §3.15 says calibration uses exact features. In the code, calibration uses the sampled-shot features; only model training uses exact features.

I didn't resolve either one. Each needs you to decide which description is intended.

There are also two discrepancies in older narrative files:
- `STAGE2_RESULTS.md` rounds setup B to 19.1 and 15.2%; the raw records give 19.15 and 15.1%.
- The title says "Ordering", but the stored historical draft says "Ranking".

`TRACEABILITY_CONFLICTS.md` also lists 18 weaker links (G-01 to G-18). The main ones:
- Finite-shot setup C and three Stage-2 analyses are missing from the package registries.
- The external-set values (X1, X2) aren't recomputed or checked by any package script.
- The package README cites section numbers from an earlier draft and names the wrong script for Figure 5.
- §10 says the package "regenerates every number", but four values are read from stored files rather than regenerated.

**7. Is the chain complete?** No. For numbers it is: nothing is untraceable or contradicted. It breaks at C-1 and C-2, Holm (1979) can't be verified, and four reported analyses are missing from the experiment registry.

No Lean files were involved, so there are no build targets.

# Summary of changes for run d30f61b6-f286-41b7-b4f1-d8f082519637
I formalised in Lean the parts of the method that were still hand arguments, so the main guarantees now go from the shot-level noise assumptions all the way to the final certificates and costs. The project builds with `lake build` with no `sorry`; I checked the key theorems with `#print axioms` and they use only Lean's standard axioms. The new work is in three files, `RequestProject/Stage5.lean`, `Stage5Algorithm.lean` and `Stage5Cost.lean`, and `THEOREM_MAP.md` has a new Stage 5 section linking each paper statement to its Lean name.

**1. Each quantum refinement's confidence interval is valid** (`shot_interval_coverage`)
- The shot noise is assumed independent and sub-Gaussian with variance proxy \(c\), and the systematic bias of the fidelity level is assumed bounded by \(b\).
- Then the interval \(\bar y \pm (b + \sqrt{2c\log(2/\delta)/N})\) contains the true score with probability at least \(1-\delta\). The proof uses Mathlib's Hoeffding inequality.
- Taking a union bound over molecules gives `box_valid_prob`.
- `anytime_soundness_runningBox`: intervals are intersected round by round, with risk \(d/(n(s+1)(s+2))\) in round \(s\). With probability at least \(1-d\), no molecule ever carries a wrong "selected" or "rejected" certificate, at any round, including when you stop early.

**2. The algorithm as written matches the model the cost proofs use** (`drqrsBox`, `drqrsBox_frozen`, `drqrs_run_whp`)
- I wrote the allocation algorithm (DRQR-S) as an explicit Lean definition. Earlier, its match with the cost-proof model was only checked by inspection.
- A molecule that is already certified gets no further quantum shots, so quantum computation stops on it.
- With probability at least \(1-d\), the algorithm driven by actual shot means satisfies the conditions the earlier cost proofs assume.

**3. The algorithm's cost bound** (`drqrs_cost_whp`)
- This is Theorem 5.1 in `STAGE2.md`, on a ladder of fidelity levels. With probability at least \(1-d\), each selected molecule costs at most \(B_0 + 4\cdot\) (cost of resolving it at any fidelity level whose bias is small enough for its gap). The same holds for each rejected molecule.
- The conditions are explicit in the statement:
  - all molecules use the same fidelity level in a given round, and each round picks the level with the narrowest interval among those it can afford;
  - the confidence parameter is taken at the stopping round;
  - on the rejected side, an exact tie between interval endpoints is excluded.
- `drqrs_cost_whp_single` is the one-level special case. It discharges all the scheduling conditions, which shows the theorem's assumptions can actually be met.

**4. Comparison with an all-knowing allocator, single fidelity level** (`single_level_total_cost`)
- I proved \(C_{\text{DRQR}} \le 64\,R^*_{wc} + n(B_0+4c)\). Here \(R^*_{wc}\) is the cost of an allocator that knows the true scores, and \(c\) is the cost per shot. The factor is \(64 = 4\) from budget doubling \(\times\, 16\) from shots scaling as \(1/\rho^2\).
- The rounding to whole numbers of shots is included.
- One common confidence parameter is used on both sides, so the separate correction for differing confidence levels noted in `STAGE3.md` B.8 is not part of this statement.

**5. The negative result for multiple fidelity levels is now proved** (`b7_far_candidate_stays_ambiguous`, `b7_instance_not_certified`, `b7_ratio_unbounded`)
- Biases within the allowed bounds can be chosen so that a molecule far from the selection boundary stays undecided, and keeps paying, in every round run at a biased level.
- The cost-ratio arithmetic shows the gap to the all-knowing allocator can be made arbitrarily large.
- So no constant-factor guarantee holds across several fidelity levels for this algorithm. That limitation should stay in the paper.

**Still not formalised:**
- The argument that adaptive sampling has the same probability law as reading from a table of pre-drawn shot batches. The proofs above assume that table model directly.
- The polynomial size of the construction in the earlier NP-hardness proof.
- The claim that switching to the unbiased level only happens once the round budget reaches a cost of order \(A_2\) is still a modelling step.

The properties table is updated: the cost-bound entry and the new Stage 5 results are marked proved, each with its assumptions spelled out.

# Summary of changes for run 9caf0f10-39f4-424f-a3da-c374ba6b7359


## Suggested follow-up

I reached this run’s time limit. Send “continue” to pick up where I left off.

# Summary of changes for run 47199557-6edc-4c91-85ab-7a1887a21844
The final manuscript package is in `QGD_Delta_Manuscript/`. **FINAL STATUS: READY WITH QUALIFICATIONS.** I added no experiments, results or citations, and changed no hyperparameters, seeds or results.

**Evidence check.** Before writing, I re-ran every reproduction script and the deeper re-executions: model refit, finite-shot realisations, and one repeated training draw. All reproduced the recorded outputs. The evidence registry (`QGD_Delta_Reproducibility/results/provenance/evidence_registry.md`) lists claim, value, source and status for 134 values. Each value is read from the package result file and, where one exists, from the original run record. The two sources never disagree (0 discrepancies). The manuscript build stops automatically if any disagreement appears.

**Two small differences in a historical narrative file, flagged rather than silently resolved.** `analysis/STAGE2/STAGE2_RESULTS.md` says "19.1 ± 7.8" and "15.2 %". The raw records give 383/20 = 19.15 and 58/383 = 15.1%. The manuscript uses the raw-count values. This is documented in `04 §3` and `06 L22`; it is not a disagreement between result files.

**The seven requested files**
- `01_FINAL_MANUSCRIPT.md` and `02_FINAL_MANUSCRIPT.docx`:
  - Abstract; Introduction with the falsifiable research question; Related work; Methods 3.1–3.15; Results; training-draw analysis; finite-shot analysis; robustness; Discussion answering the eight questions; Limitations.
  - Tables 1–7 plus 4b, 5c, 6c and 6d; Figures 1–5. Every table and figure is generated by a script and inserted unchanged.
  - Terminology follows the brief: each molecule gets its own representation, and pair corrections are differences of per-molecule predictions. The mean-field control is described as an approximation of the same Hamiltonian, as the code implements it. The reference is the electronic G4(MP2) reference.
- `03_FINAL_ABSTRACT.md`: the final abstract, the historical draft quoted verbatim, and a table of every difference between them.
- `04_FINAL_CLAIM_EVIDENCE_MAP.md`: claims grouped A–G with status, a source → script → result file → table/figure trace, the full evidence registry, and the claim-discipline word scan.
- `05_FINAL_REPRODUCIBILITY_SUMMARY.md`: 370 value checks (all pass), deeper re-executions, seeds and commands. All 26 data-file checksums match and all 42 tests pass.
- `06_FINAL_LIMITATIONS.md`: 23 limitations, each with its evidence and where it is disclosed.
- `07_FINAL_REFERENCE_AUDIT.md`: 30 references with what each is cited for and where.
  - 18 were checked automatically against an open full text, usually the arXiv version.
  - 11 were checked from metadata only.
  - Holm (1979) could not be verified.

**What the manuscript reports**
- **Against the original certification framework (frozen evaluation):** the original framework certified 287 pairs (2 incorrect) and QGD-Δ certified 352 (0 incorrect). The difference is +65, 95% CI [39, 92]. The exact Holm-adjusted p = 4.39 × 10⁻⁶. The historical p = 0.0005 is kept and explained as the resolution floor of the 10⁴-permutation test.
- **Mean-field control:** 358 pairs (difference −6, 95% CI [−26, 14], p = 0.622). The two models' per-molecule predictions correlate at r = 0.85.
- **Classical baselines certified more pairs:** Weisfeiler–Lehman kernel 523, fingerprint kernel 505, gradient boosting 615. The manuscript discloses the asymmetries: the fingerprint kernel under-covers on this split, gradient boosting used about 4.3 times more training data and was not tuned, and the hyperparameter grids are small with selections at their edges.
- **Training-draw variability:** over 20 draws QGD-Δ certified 257.5 ± 40.3 with validation-loss selection (above the original framework in 5 of 20). With decision-aligned selection it certified 382.9 ± 25.8, but that rule raised the controls similarly, and the manuscript states it is not evidence of a quantum-specific gain.
- **Finite shots (1,000 per time point), three setups reported separately:**
  - A, trained and deployed on sampled features: 242.9 ± 26.0.
  - B, exactly trained model deployed on sampled features: 19.15 ± 7.8, with 15.1% incorrect certificates.
  - C, each repeated draw's exactly trained model deployed on sampled features: 11.6 ± 5.0 and 19.6 ± 9.7. This pre-specified analysis was missing from the earlier draft and is now included.
  - The historical value of 246 is labelled historical and cannot be regenerated.
- **Other findings included even though they cut against the method:** the result reverses with B3LYP/TZP as the low-cost method (−24). The interaction-off control fails the coverage requirement. The low-data and molecular-class analyses show no supported quantum-specific difference.

**Final consistency audit:** 73/73 checks pass. It confirms there are no untraceable numbers, no value 392, no six-draw list, setups never pooled, p-values labelled by origin, no preregistration claim, and no quantum-advantage or classical-superiority claim. The word scan found 26 occurrences, each negated, qualified or individually justified. The earlier `QGD_Delta_Final/` package was rebuilt for consistency (65/65) and now points to the new folder.

**Remaining blockers (none changes a scientific result):**
1. The submitted title and abstract are not in the project. The working title says "Ordering" and the stored draft says "Ranking"; the authors need to choose.
2. Author, affiliation, e-mail and repository URL are still placeholders.
3. No software licence has been chosen.
4. Holm (1979) and the 11 metadata-only references need an author check.
5. The historical finite-shot value of 246 cannot be regenerated.

No Lean build applies to this task.

# Summary of changes for run 65eceb6b-87b9-4078-8a1d-acb4c1529dac
The QGD-Δ closeout package is complete and committed. Final status: **PAPER READY WITH QUALIFICATIONS**. The code audit found no CRITICAL issue, and no code discrepancy changes a reported result, so manuscript finalisation was not stopped. The original analysis code was not modified.

**Deliverables** (in `QGD_Delta_Final/`, with an index in its `README.md`):
- **Manuscript:** `01_FINAL_MANUSCRIPT.md` and `02_FINAL_MANUSCRIPT.docx`. They contain sections 1–14, Tables 1–7, Figures 1–5 and 30 numbered references.
- **Supporting documents:** `03_FINAL_ABSTRACT.md` through `11_FINAL_REVIEWER_ATTACK.md`.
- **Code package:** `QGD_Delta_Reproducibility/`.

**Corrections and checks:**
- The frozen record is unchanged: 287/2 vs 352/0, +65 [39, 92], mean-field 358, WL 523, fingerprint 505, gradient boosting 615, correlations 0.85 and 0.73.
- **p-value:** the manuscript uses the exact recomputed p (raw 2.2×10⁻⁶, Holm 4.39×10⁻⁶). It explains that the abstract's 0.0005 is the floor of the 10⁴-permutation test, i.e. an upper bound.
- **Finite-shot:** setups A (242.9 ± 26.0) and B (19.15 ± 7.8, 15.1% wrong certificates) are reported separately everywhere. The frozen record's 19.1 is 383/20 = 19.15 exactly; the manuscript writes 19.15.
- **Wording:**
  - "pre-registered" now appears only in the sentence "not described as formally preregistered".
  - Representations are described as per-molecule, with pairs formed by differencing.
  - The control is called a mean-field approximation of the same Hamiltonian, and the reference an electronic G4(MP2) reference.
- **Untraceable values removed:** the 392 no-dynamics value and the old six-draw list are gone. The 0.0016 kcal/mol check is traced to the classical S2 analysis and described as a within-formula-centred per-molecule statistic.
- **Disclosed limitations:** fingerprint under-coverage (0.906), the roughly 4.3× training-data advantage of gradient boosting, the B3LYP/TZP reversal (−24), and that the decision-aligned selection result is not quantum-specific.
- **References:** 18 were checked against an open full text, 11 by metadata only, and Holm 1979 could not be checked (it has no DOI). Shervashidze 2011 is now checked against its journal PDF, after the registry title search had returned a different paper.
- **Code audit:** items A–V are classified in `06`; the MAJOR findings concern provenance and disclosure only.
- **Reviewer #2:** all 18 objections are answered in `11`, with the ones that cannot be answered stated as limitations.
- **Automated checks:** a consistency audit passes 65/65 (numbers built from the result files, abstract numbers found in the body, tables copied verbatim, forbidden wording, removed values, A/B separation, docx content). The 42 tests pass, all 294 re-derivation checks pass, and the data checksums match.

**B. Remaining blockers (none affect the science):**
1. The exact submitted conference title and abstract are not in the project. My question about them was not answered. `03` keeps the closest stored draft verbatim, labelled as not verified. That draft says "Ranking"; the working title uses "Ordering".
2. Author names, affiliations and the repository URL are placeholders.
3. No software licence has been chosen.
4. The authors should check Holm 1979 and the 11 metadata-only references against their full texts.
5. The historical finite-shot value 246 cannot be regenerated, because its random seed came from Python's salted hash. The seeded setup-A runs are reported instead.

**C. Main result** (run from `QGD_Delta_Reproducibility/`):
`export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1; pip install -r requirements.txt; python scripts/reproduce_main_result.py`
- Add `--refit` for a full refit (about 4 min).
- The exact p-value comes from `python scripts/exact_signflip_check.py`.

**D. Tables and figures** (same directory, after C):
- Results inputs: `python scripts/reproduce_controls.py`, `python scripts/reproduce_stage2.py`, `python scripts/reproduce_finite_shot.py`, `python scripts/trace_xtb_level_check.py`.
- Tables 1–7: `python scripts/generate_tables.py`.
- Figures 1–5: `python scripts/generate_figures.py`.
- Final documents: `python scripts/build_final_documents.py`, then `python scripts/consistency_audit.py`.
- Tests: `python -m pytest -p no:cacheprovider tests`.
- Data checksums: `python scripts/make_data_manifest.py --verify`.

**E. Files to download for independent OpenCode validation:**
- `QGD_Delta_Final/` (everything)
- `QGD_Delta_Reproducibility/` (everything)
- From the original repository: the files listed in `QGD_Delta_Reproducibility/data/data_manifest.csv` (the QM9 table and feature/prediction caches), plus `analysis/S1`, `analysis/QML`, `analysis/STAGE1_AUDIT`, `analysis/STAGE2` and `analysis/E0`–`E1`, which hold the code the package wrappers call.

No Lean build targets apply to this documentation and code closeout.

# Summary of changes for run c5482bd6-493a-4e6f-afa6-a6d155b48571
**Decision: PROCEED AFTER TARGETED CORRECTIONS.** The existing QGD-Δ evidence is consistent enough to write the full manuscript, and no new experiment is needed. Nine documentation and provenance fixes come first; they are listed at the end.

The blueprint is in the new folder `analysis/QGD_FINAL_PAPER_BLUEPRINT/`, and `README.md` maps each file to your 38 sections. No existing file was modified: not the QGD-Δ code or results, the Stage 1/2 material, the abstract, the Lean files, the existing manuscript, `PILOT_QPE_FLOOR` or `FINAL_BOTTLENECK_DISCOVERY`. No Lean was involved, so there are no build targets. The work is committed.

**The paper's core verdicts (your A/B/C)**
- **A (QGD-Δ beats the original certifier):** supported in the frozen evaluation only. QGD-Δ certified 352 pairs (0 wrong) vs 287 (2 wrong): +65, 95 % CI [39, 92].
  - Over 20 training draws with the original selection rule it averaged 257.5 ± 40.3, above 287 in only 5 of 20.
  - With decision-aligned selection it averaged 382.9 ± 25.8, above 287 in all 20, but that is a non-quantum change.
  - At B3LYP/TZP, one of the secondary energy levels, the result reverses.
- **B (beats classical controls):** no. Mean field gives 358; WL, fingerprint and gradient boosting give 523, 505 and 615.
- **C (gain caused by the quantum part):** not established. No quantum-specific gain was detected, but equivalence with the mean-field control within ±15 certificates was not shown either.

**One computation I ran.** No project file recorded the "≈ 4.4e-6" p-value in your brief. I recomputed the pre-specified graph-level sign-flip test exactly, read-only, from the committed certificate files (`scripts/exact_signflip_check.py`). It gives raw p = 2.2 × 10⁻⁶ and Holm-adjusted p = **4.39 × 10⁻⁶**, which matches your value. The abstract's 0.0005 is the smallest value a 10,000-permutation run can report; the paper should keep it as the historical figure and footnote this.

**Conflicts you should know about** (18 in all, in `01_EVIDENCE_REGISTRY_AND_CONFLICTS.md`)
- **Two finite-shot setups that must never be pooled.**
  - Trained and deployed on shot features: 242.9 ± 26.0 over 10 seeded runs. This is the same setup as the abstract's 246, which falls inside its range.
  - Trained on exact features, deployed on shots: 19.1 ± 7.8, with 15 % of certificates wrong.
- **Values removed as untraceable:** "392 no-dynamics" and the six-draw list (352, 291, 277, 232, 347, 253). The seven-draw list in the repository is verified and used instead.
- **"0.002 kcal/mol" pair-gap check:** it traces to the classical S2 stage, not Stage 1, and measures something else: median 0.0016 kcal/mol for per-molecule values centred within each formula.
- **"Pre-registered" can't be verified:** the repository history is one squashed commit.
- **Title and abstract text:** the submitted abstract is not stored in the project, and the closest draft says "Ranking", not "Ordering".
- **Abstract wording errors:** "molecular-pair representations" (the representation is per molecule) and mean-field "same dynamics" (it is a mean-field approximation of the same Hamiltonian).

**What the other files contain**
- `02`: positioning, the contribution audit, RQ1–RQ4, and hypotheses, each labelled as protocol-specified or post-hoc.
- `03`: the 16-section paper plan, the 10-paragraph introduction, Methods items A–V, and the certification equations checked against the code.
- `04`: results and attribution tables, robustness labelled pre-specified, exploratory or post-hoc, 5 figures, 7 tables, discussion, 15 limitations and future work.
- `05`: the 30-claim ledger and the claim stress test.
- `06`: the statistics audit.
- `07`: 18 reviewer objections and the novelty audit, with one narrow "within the literature searched" statement.
- `08`: the reproducibility checklist.
- `09`: the abstract alignment table. No conclusion of the frozen abstract is contradicted.
- `10`: thesis items A–I and the decision.

**Recommended title:** the submitted one, unchanged: "Quantum Graph-Dynamics Δ-Learning for Certified Isomer Energy Ordering: A Matched-Control Empirical Evaluation". Check it against the submission record first.

**The nine fixes before writing**
1. Retrieve the exact submitted abstract and title.
2. Reword "pre-registered" to say the protocol was written before the runs but the timestamps can't be verified.
3. Correct the method descriptions (per-molecule representation, mean-field approximation, electronic G4(MP2) reference).
4. Use the exact p-value with a footnote on 0.0005.
5. Label the two finite-shot setups separately.
6. Drop the untraceable values and re-source the 0.0016 check.
7. Disclose that the fingerprint model under-covers on this split, that gradient boosting had 4.3× more training data, and the B3LYP/TZP reversal.
8. Build the reproducibility package: a lock file that includes scikit-learn, archived feature caches with checksums, and figures and tables generated by script (none exist yet).
9. Check every reference against its full text; the earlier literature audits read abstracts only.

# Summary of changes for run 8b5285b9-768a-44cf-8e17-17b0b2274d14
**Verdict: NO-GO — NO NEW QUANTUM PROJECT JUSTIFIED.** The evidence does not currently justify starting another quantum research project. I recommend keeping the existing QGD-Δ work and finishing it as a certified energy-ordering method, without claiming a quantum advantage.

Everything is in the new folder `analysis/FINAL_BOTTLENECK_DISCOVERY/`. Nothing else in the project was changed: not the QGD-Δ code or results, Stage 1/2, the manuscript, the ICSTS abstract, the Lean files, or `PILOT_QPE_FLOOR`. No experiment was run, and no Lean was involved, so there are no build targets. The work is committed.

**Files**
- `FINAL_BOTTLENECK_REPORT.md`: main report.
- `FINAL_DECISION.md`: the decision and the stop rule.
- `CANDIDATE_SCREENING.md`: screen of areas A–Z plus spectroscopy, then a 10-gate audit of four finalists.
- `PRIOR_ART.md`: the closest works and exactly what each already solves.
- `SEARCH_LOG.md`: databases, counts and limits.
- `scripts/` and `results/`: every query and retrieved record, so the search can be rerun.

**Search (2026-10-02):** 116 queries on arXiv, OpenAlex and Crossref returned about 3,000 records (2,114 unique titles). I read 17 full texts in the relevant parts. Semantic Scholar refused 84 of 88 queries because of rate limits. Google Scholar, Scopus, Web of Science, PubMed and patent databases were not searched. Forward citations were not followed systematically.

**Main finding.** The failure in Project 2 turns out to be general. Wherever a quantum computer solves a model exactly (active spaces, embeddings, vibronic models), the decision is limited by errors in the model's classically computed inputs. Only two routes avoid this: dynamics that uses no fitted model, and Hamiltonians fixed by experiment (NMR). The four finalists cover these routes, and each fails at least one gate:
- **Branching outcomes in non-adiabatic (excited-state) dynamics** (vibronic models): fails gates 5, 6 and 9.
  - Classical tensor-network methods converge on a large solar-cell benchmark (arXiv 2509.00456: discrepancies drop from 0.05 to 0.005).
  - The blind cyclobutanone photochemistry prediction challenge found that the electronic-structure method strongly drives the predicted dynamics (2604.12749).
  - The quantum algorithm, its resource counts and a map of where classical methods are weakest are already published (2411.13669, 2506.08609, 2305.03156). What remains would only combine published pieces.
- **Photochemical yields with no fitted model:** already published by Eklund et al. (2603.19007). It needs 3,000–8,000 logical qubits and 10¹³–10¹⁶ Toffoli gates, so it can't be tested now.
- **NMR of strongly coupled spins:** the Hamiltonian is known from experiment, so there is no model-error floor, but the area is already covered (2109.13298, 2406.09340, 2510.19550).
- **Choosing photosensitizers for photodynamic cancer therapy:** already published (2512.15889). It relies on active spaces, so it runs into the same error floor as Project 2.

**Caveats**
- The finalists were rejected on positive evidence (each is either already published or limited by model error), so that does not depend on how complete the search was. The broader claim that *no other* candidate exists is **provisional**, given the search gaps above.
- The report includes a kill test for the strongest finalist, but I wrote it during the audit, not before reading the literature, so it is recorded for transparency and is not a pre-registration. It was never run.
- A few journal versions and one statement about classical NMR simulation come from background knowledge rather than this search, and are labelled as such.

As the stop rule requires, no further discovery work, comparison or list of ideas follows.

# Summary of changes for run dc513450-ad25-48a1-b1c4-f84df486bef1
**Verdict: NO-GO.** Following your stop rule, this direction should not be developed further. In this pilot, QPE never settled a decision that the classical methods couldn't already settle, and its error floor is larger than theirs.

Everything is in a new folder, `analysis/PILOT_QPE_FLOOR/`. The frozen QGD-Δ code, results, abstract, Stage 1/2 material, manuscript and Lean files, and ARISTOTLE_SUMMARY.md, were not changed. The folder contains:
- **`PILOT_PROTOCOL.md`**: the settings and the 7 kill criteria, committed before any result was computed.
- **`PRIOR_ART_AUDIT.md`** (Parts I–II): papers read in full text where possible (all 5 you named, plus related work), answers A–K for each paper, the overlap matrix, and the novelty statement with its search limits.
- **`PILOT_REPORT.md`** (Parts III–XII): the analysis and the 20 numbered final items.
- **`README.md`**, the scripts, and the result files. Published data are transcribed with sources in `results/sse17_published.csv` and `results/trackC_published.csv`.

**Prior art.** Two of the project's earlier assumptions don't hold up against the full texts:
- arXiv:2609.16558 uses a different quantum method (SQD, not QPE). It covers one decision with a margin of about 16.7 kcal/mol and does not show an error floor.
- arXiv:2202.01244 already gives the clearest published case of a decision that no amount of quantum precision can settle: the P450 Compound I doublet–quartet gap of 0.02 kcal/mol, which the authors call unresolvable.

The precision-versus-model-error distinction itself is already established in the literature. The novelty statement (exact wording in the audit) is only a combination of standard elements, and it is **provisional**: patents were not searched, Google Scholar, Scopus and Web of Science were not available, one key 2016 paper could not be accessed, and the generic adaptive-QPE papers were checked by title only.

**Datasets (no values invented):**
- **Track A**: 20 decisions I computed myself on small, strongly correlated main-group molecules. For these, the exact answer in the same basis (frozen-core full CI) can be computed, so the QPE answer's error can be measured directly.
- **Tracks B + C**: 20 published decisions — 17 transition-metal spin states from the SSE17 benchmark (Radoń et al., Chem. Sci. 2024) and 3 case studies.

**Main results (Track A, n = 20, energies in kcal/mol):**
- **Floors** (90% calibration):

  | Method | Floor |
  |---|---|
  | QPE answer (exact active-space energy) | 5.31 |
  | CCSD(T) | 1.45 |
  | NEVPT2 | 1.79 |

- **Decisions settled:** QPE settled 14/20 and the classical ladder 16/20. Neither made a wrong certification.
- **Quantum-only decisions:** 0/20 (one-sided 95% upper bound 13.9%). The count is also 0 in 49 of 54 sensitivity variants. All 4 decisions the classical ladder left open are also stuck at QPE's floor.
- **Precision stops helping** at about 1 kcal/mol. Going further gains one decision. If the floor is ignored, extra precision produces two confident wrong answers (Si₂ and BN).
- **Active-space size:** a larger active space did not lower the typical QPE error (median 1.84 → 2.05 → 2.83 kcal/mol as the space grew).
- **Rule g > b:** it correctly describes which decisions have the right sign, but the decisions it covers are exactly the ones classical methods already settle.
- **Cost:** adaptive QPE cost a median 0.45× uniform QPE on settled decisions, but up to 24× on near-floor decisions. I did not compute logical gate (Toffoli) counts or an absolute quantum-versus-classical cost ratio, so no quantum advantage is claimed.

**Kill criteria:**

| Criterion | Result |
|---|---|
| KC1 | Not testable at n = 20 (declared in advance) |
| KC2 | **Fires** |
| KC3 | **Fires** |
| KC4 | Does not fire |
| KC5 | Does not fire |
| KC6 | **Fires** |
| KC7 | Does not fire |

**Main limitations:**
- Track A uses small molecules in one basis, not transition-metal catalysts; Track B, which does cover them, only tests the classical side.
- The calibration is empirical on a hand-picked set, so it carries no distribution-free guarantee.
- The published transition-metal reference values are themselves uncertain by about 1–3 kcal/mol.

No Lean files were created or changed, so there are no build targets. All work is committed.

# Summary of changes for run f3bddd5f-e6df-4f60-86b0-bfec03a36f68
I finished the discovery audit and the research blueprint. The verdict is **GO, but as a separate project, not as an extension of the QGD-Δ paper**. Nothing was implemented and no experiment was run. The existing paper, the submitted abstract, QGD-Δ, Stage 1/2, and all earlier results, code and manuscript files are unchanged. The QGD-Δ paper stays the fallback.

**Files** (in `analysis/BREAKTHROUGH/`)
- `BREAKTHROUGH_RESEARCH_BLUEPRINT.md`: sections A–W of your brief, the 15-gate checklist, GO/NO-GO and the 12-item blueprint.
- `BREAKTHROUGH_LITERATURE_AUDIT.md`: the prior-art record, the "kill" searches aimed at disproving novelty, and the 16 candidates with verdicts.
- `scripts/` and `results/`: every query and retrieved record.

**Literature search and its limits**
- 112 queries on arXiv and OpenAlex returned 595 unique records. I also retrieved 348 papers citing 5 key works.
- About 30 abstracts were read; no full text. Scholar, Scopus, Web of Science and patent databases weren't reachable.
- So every "not found" statement is weak evidence only.
- Forward-citation coverage for the P450 paper is especially weak: the search found its data record (7 citing works), not the paper itself.

**The surviving question (A)**
- For energy-ordering decisions in strongly correlated molecules (spin-state ordering, competing transition states): what fraction can only be certified by fault-tolerant quantum phase estimation?
  - These are decisions that a budgeted classical method ladder leaves undecided at a calibrated error level.
  - But their margin must exceed the calibrated error floor of the quantum active-space model. That floor comes from what the active space leaves out: dynamic correlation and basis effects.
- And what is the minimal quantum cost, with stopping as soon as the decision is settled, compared with uniform chemical-accuracy phase estimation and with an equally adaptive classical ladder?

**How it grows from your work**
- It is your original question (refine only the molecules that can change the decision, stop when the ranking is settled), with the quantum computer as the refinement step instead of a feature map.
- It merges the two earlier near-misses: C2 (stopping when settled) and C\* (which orderings classical methods can't certify).
- The new ingredient is the floor. Phase estimation solves the active space exactly, so it can only settle a decision whose margin is above that floor. A 2026 paper on a titanium catalyst (arXiv 2609.16558) shows this effect on a single system.

**Closest prior work**
- arXiv 2406.06335 (catalyst discovery with fault-tolerant quantum computers) and 2202.01244 (the "classical–quantum advantage boundary" for P450).
- Both work per energy at a fixed accuracy target on single systems.
- Neither calibrates a floor, sorts decisions into regimes or uses adaptive stopping.

**Narrowest novelty claim (F)**
- Within the searched literature, no study does all of these together:
  - defines quantum necessity per decision, by the margin of an energy difference;
  - calibrates the floor with a distribution-free guarantee;
  - compares adaptive quantum against adaptive classical refinement under one error guarantee;
  - reports the resulting census with confidence intervals.
- The novelty is moderate and lies in how the problem is formulated. The algorithmic novelty is low.

**Hypotheses and kill conditions**
- H1a: the fraction of decisions only quantum can settle is above 10 % (lower 95 % bound).
- H1b: adaptive quantum cost is at most 25 % of uniform chemical-accuracy cost on the classically undecided decisions.
- The idea dies if:
  - that fraction's upper bound is below 5 %;
  - the error rate exceeds the guarantee;
  - or the adaptive classical ladder is cheaper at every active-space size.
- Even failure is informative: it would show that the floor, not exact active-space solution, limits these decisions.

**How the decisive experiment avoids overclaiming**
- Ideal phase-estimation statistics are emulated exactly from active-space spectra and trial-state overlaps (computed with DMRG), and costed in fault-tolerant gate counts.
- So the proof of concept runs on classical hardware. Behaviour beyond what DMRG can reach is only extrapolated, and no quantum advantage is claimed.
- A cheap pilot on about 20 published benchmark decisions comes first and can stop the project early.
- The computing figures (about 10⁵–10⁶ CPU-hours for the full study) are my planning estimates, not measurements. Multireference expertise is the main practical risk.

**Lean check**
- New file: `RequestProject/QDecisionBand.lean`. It builds with no `sorry`; the only axioms are the standard `propext`, `Classical.choice` and `Quot.sound`.
- What it proves:
  - the sign of a decision is determined exactly when the floor is below the margin, so below it no precision helps;
  - the stopping rule is sound and is guaranteed to fire;
  - cost scales as 2κ/(|g|−b) for phase estimation and 4σ²/(|g|−b)² for sampling estimators;
  - chemical accuracy is neither necessary nor sufficient for a decision;
  - every decision falls in exactly one of three regimes;
  - the combined error is at most αC+αB+αQ.
- It does not prove the calibration or interval-coverage assumptions, or the physical cost models; the blueprint states those as assumptions.

Six of these theorems are now in the Properties table as proved. All work is committed.

# Summary of changes for run 7f31e5d5-7fd5-4877-80a0-30f482384ce9
I finished the A vs B vs C decision audit as information only. No experiment was run and nothing was implemented. The existing paper, the submitted abstract, QGD-Δ and the Stage 1/2 files are unchanged, and no result was discarded. The audit does not choose or rank an option. Short answer: **none of the three is strong on every criterion at once; each is strong on a different part of the list.**

**Files** (in `analysis/DECISION_AUDIT/`)
- `ABC_DECISION_AUDIT.md`: the main report, following all 22 parts of your brief. It ends with the three path summaries and "DECISION INFORMATION I NOW HAVE".
- `ABC_LITERATURE_AUDIT.md`: the prior-art record for B and C.
- `scripts/` and `results/`: the search scripts with every query and retrieved record.

**Literature search and its limits**
- 72 new queries returned 1,074 records. I also screened 371 papers citing 7 key works.
- About 35 abstracts were read. No full text was read, and Google Scholar, Scopus, Web of Science and patent databases weren't reachable.
- So every "no study found" statement is weak evidence only.

**A — finish the existing QGD-Δ paper**
- Its quantum hypothesis has already failed: Stage 2 found no quantum-specific contribution.
- The abstract's +65 comes from a favourable training draw. Across 20 draws under the paper's own selection rule, QGD-Δ averages 257.5 ± 40.3 certificates, below the classical framework's 287.
- It beats the framework reliably (382.9 ± 25.8) only with the Stage 2 decision-aligned selection, and that gain isn't attributable to the quantum part. Classical learners reach 505–615.
- No full QGD-Δ manuscript exists yet. Finishing it is writing only (LOW workload), as an honest negative/attribution study.
- The body has to put the abstract's headline in context. Realistic outcome: a conference paper or a solid specialist-journal paper.

**B — adaptive quantum energy certification**
- This is the option closest to your original research question. It is highly falsifiable, and its failures still produce knowledge.
- It largely returns to your own earlier unpublished work on this mechanism (DRQR). That theory is already machine-checked in Lean and was earlier rated a modest methods contribution.
- New prior work covers parts of it:
  - arXiv 2607.02888 shows ranking decisions depend only on energy gaps, but with fixed measurement allocation.
  - arXiv 2509.14917 uses bandit-style stopping to save quantum measurements, but for a different decision.
- What remains distinct is narrow: decision-driven stopping applied to quantum molecular estimators, with a calibrated systematic-error floor and a testable cost law that depends on the estimator type.
- An untested analytical point: adaptive stopping saves relatively more for sampling-type (1/√n) estimators than for phase estimation. That could be B's main insight or its main weakness.
- Workload: MEDIUM for a proof of concept, HIGH for the full paper.
- Its first gate costs nothing: check the energy-gap distribution of the pairs your frozen certifier refers. I did not run it because of the freeze.

**C — new quantum-native problem**
- Three candidates were rejected after the prior-art check:
  - inverted singlet–triplet gaps: classical methods already resolve the sign;
  - detecting conical intersections via the Berry phase: the quantum decision version is already published (arXiv 2304.06070);
  - analog non-adiabatic simulation: needs hardware.
- The surviving representative asks which spin-state orderings of transition-metal complexes the best classical methods cannot certify at a calibrated tolerance.
- It is the only option where quantum computing is motivated by the physics, and it has the highest ceiling.
- But quantum benefit can only be estimated, never demonstrated within reach. Closely related work exists: a 2026 classical FeMoco solution that treats the ground state as a ranking of competing states, and a 2023 review of the evidence for quantum advantage.
- Workload: HIGH for a proof of concept, VERY HIGH for the full paper. It also needs multireference expertise.

**Facts that cut across all three**
- For every molecular option, quantum necessity depends on the system being classically hard, and that boundary moved again in 2026. Proofs of concept on classically simulable systems cannot establish it.
- A's workload is low enough that it could be finished alongside B or C.
- The project also holds a nearly complete classical certification-graph manuscript, which is the baseline QGD-Δ is compared against.

No Lean files were changed and no Lean build was involved. The Properties table needed no change. Everything is committed.

# Summary of changes for run 16c5a0e8-d6f4-4e09-9d10-132669ed9ce0
Stage 3 is done. **Decision: NO EXTENSION — KEEP THE EXISTING PAPER UNCHANGED.** I generated 12 genuinely different candidate research questions and ran each through the novelty, strength, quantum-specific, falsifiability, feasibility and minimal-change tests. None passes all of them. No experiments were run, and nothing in the frozen paper, the abstract or the Stage 1/2 files was changed.

**Where things are** (all in `analysis/STAGE3/`)
- `STAGE3_RESEARCH_QUESTION_DISCOVERY.md` is the main report, with the 16 sections you asked for: candidate table, novelty classes, rejections with reasons, the top two questions with mathematical outlines, controls, falsification designs, hostile-reviewer objections, and the GO/NO-GO decision.
- `STAGE3_LITERATURE_AUDIT.md` has the search record and the coded table of close prior work.
- The search scripts and every query, hit count and retrieved record are in `scripts/` and `results/`.

**Literature search**
- 144 queries covering your areas A–Q, plus targeted searches aimed at disproving the novelty of each leading idea. They returned 2,610 unique records.
- I screened every title and read abstracts for about 60 close papers. I read no full text.
- Google Scholar, Scopus, Web of Science and patent databases weren't reachable. Rate limits left a few queries without arXiv results. So every "no study found" statement is limited to the searched literature.

**New close prior work you should know about**
- **arXiv 2608.17750** builds features from Ising-model quantum dynamics on graphs and feeds them to a model that compares graph pairs. That is very close to the QGD representation. It belongs in the related-work section only; no claim in the paper has to change.
- **arXiv 2605.14672 and 2606.28833** already allocate quantum measurements (shots) according to how much each one affects the downstream decision.
- Quantum conformal prediction under measurement randomness is published (2304.03398, 2511.18225).

**The two best-ranked candidates, and why neither is selected**
- **C1: decision-aware allocation of measurements, with calibration done under the same shot budget.** It targets the finite-shot collapse Stage 2 recorded (19.1 ± 7.8 certificates at 1,000 shots, 15.2 % wrong).
  - **Novelty:** largely covered by the papers above.
  - **Usefulness:** even full success only restores the noiseless QGD-Δ pipeline. Classical controls that need no measurements already match or beat that: mean-field 358, C11⊕MF 418.8, C11⊕U0 457.4, gradient boosting 615.
- **C2: stopping quantum energy-difference calculations for referred pairs as soon as the ordering is settled, with an error guarantee that holds whenever you stop.** This is the strongest problem I found and the closest to your original question. It is quantum-specific and falsifiable.
  - It is not a QML question.
  - Testing it would mean replacing the G4(MP2) reference with quantum-computed energies, which the frozen paper doesn't have. So it would replace part of the paper rather than extend it.
  - I recommend it as a **separate follow-up paper**. Its outline, controls and pre-registrable predictions are in the report.

**The other ten candidates**
- Two repeat questions Stage 2 already answered (low-data advantage; quantum–classical complementarity).
- The formal mean-field equivalence test is Stage 2's own pre-specified follow-up, not a new question. It is still the only thing that would sharpen the paper's current attribution result, but it adds no novelty.
- The rest have no mechanism that makes them quantum-specific, are already largely published, aren't feasible at QM9 scale, or change the task.

**The underlying reason:** Stage 2 found no measurable quantum-specific contribution from the QGD features. Any new question about what those features add builds on a component that has already tested at zero. Questions where quantum does matter need something the paper doesn't contain: a quantum energy calculator, or data that is itself a quantum state.

**Lean check:** `RequestProject/QGDStage3Selection.lean` encodes the selection rule and my recorded judgement for each candidate. It shows that the rule gives "NO EXTENSION", and that GO would require some candidate to pass every test. It builds with no `sorry`; the only axioms are the standard `propext` and `Quot.sound`. It checks that the rule was applied correctly, not the judgements themselves. The Properties table has been updated, and all work is committed.

# Summary of changes for run e073f8de-4278-4a7d-b7b2-3ccb11d4acdf
Stage 2 is finished, and so is the source reconciliation you asked for. The pre-registered rule gives final status **E: the evidence is insufficient and a new experiment is required.** No quantum-specific benefit showed up anywhere.

One thing you need to know first: your instruction not to start Stage 2 before the reconciliation reached me **after** the Stage 2 experiments had already run. They ran under the interim rule I stated when I asked: keep both sets of numbers exactly as recorded, flag the difference, and don't use the 392 as the no-dynamics control. No Stage 2 experiment, gate, contrast or the final status depends on the 392 or on your six-draw list, so the reconciliation changes no Stage 2 number.

**Source reconciliation** (`analysis/STAGE2/STAGE1_SOURCE_RECONCILIATION.md`; file search only, no experiments, no Stage 1 file changed)
- **No-dynamics "24-number" representation = 392: UNVERIFIED, not used as evidence.** No Stage 1 script builds a 24-number descriptor, and no recorded model certifies 392 pairs. Neither phrase appears in the git history before Stage 2. The only 392 in the recorded files is a secondary field of the exploratory Weisfeiler–Lehman kernel model, which itself certifies 434 pairs, so it's a different quantity. The 24 descriptors can't be recovered. The nearest real Stage 1 controls are the 11-descriptor model (353) and interaction-off (418).
- **Training draws: the seven recorded draws are VERIFIED.** They are 352, 335, 272, 233, 136, 257 and 252. Each one traces to a results file, a fixed random seed (20260929 for the frozen draw, 20261030–20261035 for the others) and the selected kernel settings.
- **Your six-draw list is UNRESOLVED**, and it is kept word for word.
  - 352 is the frozen draw.
  - 277 exists only as a 1,000-shot rerun result, not a training draw.
  - 347 exists only as a fingerprint baseline trained on 500 molecules for a different target.
  - 291, 232 and 253 can't be traced to anything.
  - The files are consistent with a transcription error but can't prove one. They show no second batch of experiments.

I relabelled the references to these values in `STAGE2_RESULTS.md`, `STAGE2_DECISION.md` and `README.md` to match. I added a documentation-only note to the protocol's deviations log (§15).

**Stage 2 deliverables** (all in `analysis/STAGE2/`)
- `STAGE2_ENHANCEMENT_PROTOCOL.md`: the 14 required sections, committed before any test-set experiment, plus the deviations log.
- `STAGE2_RESULTS.md`: every experiment with its configuration, seeds, split, model, uncertainty, statistical test and accept/reject decision.
- `STAGE2_DECISION.md`: the final status.
- `STAGE2_LITERATURE_AUDIT.md`: the novelty check.
- Scripts are in `scripts/` and results in `results/`.

**Key results**

*Main test: 20 pre-specified training draws of 8,000 molecules, same test set, same pipeline, same hyperparameter search for every model.*
- With the frozen selection rule (lowest validation error), QGD-Δ gives 257.5 ± 40.3 certificates. It beats the classical baseline (287) in only 5 of 20 draws and never reaches 352. This confirms that the recorded 352 is not typical.
- Choosing hyperparameters by a validation score aligned with the certification decision gives 382.9 ± 25.8 (range 329–423), above the classical baseline in 20 of 20 draws, at coverage 0.946. It is kept as a **pipeline** improvement only. It is not a quantum effect.

*What the quantum parts contribute*
- Removing the interaction (the quantum-interaction contrasts) makes results **worse for QGD-Δ**, not better.
- QGD-Δ vs mean-field is **inconclusive**, and neither better nor shown equivalent within ±15 certificates.
- That inconclusive mean-field contrast is the only thing that blocks status D ("no quantum contribution").
- The next experiment would need about 72 or more draws, plus re-splitting the calibration set.

*Other findings*
- The higher counts of the simpler representations (interaction-off; my own no-dynamics control) come with coverage below the 0.95 target (0.88–0.90), so they aren't like-for-like wins.
- **Finite shots:** with the random-seed handling fixed, the recorded model collapses to 19.1 ± 7.8 certificates at 1,000 shots, with 15 % wrong certificates, and to 39.9 at 10,000 shots.
- The restricted-training-data tests and the per-molecule-class breakdown show no quantum-specific benefit.
- **Literature:** quantum-kernel Δ-learning is already published (J. Chem. Phys. 2026, DOI 10.1063/5.0336022), and arXiv 2509.09421 is very close to the QGD feature map. So novelty cannot rest on the representation itself.

**Lean check:** `RequestProject/QGDStage2Decision.lean` confirms that applying the pre-registered status rule to the recorded summary numbers gives status E. It builds with no `sorry` and no axioms. It checks how the rule is applied, not the experimental numbers themselves.

`ARISTOTLE_SUMMARY.md` was not edited. All work is committed.

# Summary of changes for run 0825c2c8-f94f-442b-b747-e54e934f7cfd
The Stage-1 audit of the frozen QGD-Δ abstract is finished. The verdict is **SCIENTIFIC VALIDITY FAILURE**: every deterministic number in the abstract reproduces exactly, but the headline claim of +65 certificates over the classical framework does not survive a change of training sample, and several statements in the abstract are wrong or overstated. No tuning, test-set changes or baseline changes were made; everything the audit added is labelled as a diagnostic.

**Where the reports are** (all in `analysis/STAGE1_AUDIT/`)
- `STAGE1_QGD_DELTA_VALIDATION_REPORT.md`: the main report, with all 28 required sections.
- `ABSTRACT_VALIDATION_REPORT.md`: the abstract-to-evidence matrix, with a status for each claim.
- `RESEARCH_PACKAGE_INVENTORY.md` and `ACTUAL_QGD_DELTA_PIPELINE.md`.
- Audit scripts are in `scripts/`. Outputs are in `results/`, including `results/rerun1/`, `results/rerun2/` and the comparison files `a7_rerun_compare_run1.json` / `_run2.json`.

**What reproduces**
- I ran the full pipeline twice from a clean copy of the repository, with the recorded package versions. Run 1 took 7,315 s and run 2 took 8,191 s.
- Both runs match all 92 deterministic certificate/wrong/coverage entries and all 20 paired tests exactly. The predictions match to the bit.
- That covers 287/2, 352/0, 358, 523, 505, 615, +65 [39, 92], Holm p = 0.0005, −6, p = 0.62 and r = 0.85.
- An independent rewrite of the certification step and a recount of the dataset (181 groups, 1,534 pairs) give the same numbers.
- The target values were rebuilt from the public raw QM9 files and match.
- A separate implementation of the quantum feature map matches to about 1e-15.
- No train/calibration/test leakage was found.

**What does not reproduce**
- **The 1,000-shot result (246) cannot be regenerated.** The sampler's seed depends on Python's per-process randomised `hash()`, so each run draws differently.
  - The two clean runs gave 265 and 277.
  - Ten properly seeded repeats gave mean 242.9, SD 26.0, range 196–281.
  - Every value is below the classical framework's 287.
  - The other noisy variants (100 shots, 10,000 shots, analog) also change from run to run.

**Why the verdict is a validity failure**
1. **The +65 depends on one arbitrary training sample.** Across seven random 8,000-molecule training samples, QGD-Δ averages 262 ± 71 certificates, below 287. It beats the classical framework in only 2 of 7, and the frozen sample is its best. The mean-field control beats it in 6 of 7. The reported CI and p-value ignore this variation, and p = 0.0005 is simply the smallest value a 10,000-permutation test can give.
2. **The attribution wording is overstated.** Dropping the quantum interaction altogether (U = 0) gives 418 certificates, 66 more than QGD-Δ.
3. **Several statements are factually wrong:**
   - the representation is per molecule, not per pair;
   - the control uses a mean-field approximation, not "the same dynamics";
   - "0 vs 2 incorrect" has no statistical weight.
- The quantum part is an exact classical simulation of quantum dynamics. Qiskit is not used.
- The classical baselines outperform QGD-Δ consistently across resplits.
- The fingerprint kernel falls short of the 95% coverage target (0.906).
- The DFT results reverse the conclusion at B3LYP/TZP: QGD-Δ gives 806 vs 830 for the classical framework, Holm p = 0.036.
- Whether the analysis was pre-registered before the results cannot be checked, because the history is a single commit.

The report lists the required fixes, which claims are currently safe and unsafe, and a next-stage plan. I also corrected the note on the existing QML-verdict entry in the Properties table so it matches these findings. No Lean files were changed.

# Summary of changes for run 073cbef5-66f1-49f0-bf27-fd8dee752e7d
**Quantum Graph-Dynamics Δ-Learning for Certified Isomer Energy Ranking: A Matched-Control Empirical Evaluation**

[Author Name(s)]
[Affiliation(s)]
Corresponding author: [e-mail address]

In hybrid quantum–classical screening, expensive high-accuracy calculations are needed only for molecules whose energies could change a downstream ranking decision. Deciding which of two isomers is lower in energy is one such decision: a low-cost method can settle the order when the uncertainty in its predicted energy difference is small enough, and only unresolved pairs need an expensive reference. Whether quantum machine learning (QML) can make this selective escalation more efficient, and whether any gain comes from the quantum component itself, remains an open empirical question.

We examined whether a QML representation increases the number of isomer orderings that can be certified relative to G4(MP2) without escalation, and whether any increase is attributable specifically to its quantum component. The method, QGD-Δ, derives features from simulated interacting quantum dynamics on the molecular graph, with one qubit per heavy atom, and uses them in a Δ-model that predicts the GFN2-xTB error relative to G4(MP2) for each isomer pair. These predictions enter an unchanged, frozen classical certification-graph procedure (B0), which calibrates simultaneous bounds over formula-level graphs by split conformal calibration and certifies a pair only when its predicted gap exceeds its bound. The protocol and decision rule were pre-registered. QGD-Δ was compared with B0, with a classical mean-field version of the same dynamics, and with established classical learners.

Evaluation used the frozen QM9 test split of 181 formula graphs and 1,534 isomer pairs. Primary results were obtained in noiseless classical simulation, and finite-shot sampling was examined separately. All simulations involved at most 14 qubits; no quantum hardware was used.

B0 certified 287 pairs with 2 wrong certificates, whereas QGD-Δ certified 352 pairs with none, an increase of 65 certificates (95% CI [39, 92]; Holm-adjusted p = 0.0005). This improvement is relative to B0 only. The matched classical mean-field model certified 358 pairs; the difference for QGD-Δ was −6 (p = 0.62), so no gain attributable to the quantum component was detected. A Weisfeiler–Lehman graph kernel, a fingerprint kernel and gradient boosting certified 523, 505 and 615 pairs, respectively. A kernel audit found no evidence that the QGD-Δ kernel was better aligned with the target than its classical controls, and QGD-Δ predictions correlated at 0.85 with those of the mean-field model.

With 1,000 shots per time point, QGD-Δ certified 246 pairs, fewer than B0. On a small external set, QGD-Δ produced 3 certificates against 4 for B0, which is insufficient for a firm statistical conclusion. Correctness is defined relative to G4(MP2), and the findings are confined to the tested QM9 chemistry.

QGD-Δ improved certification relative to B0 under noiseless simulation, but the matched classical control showed no significant disadvantage relative to QGD-Δ, and stronger classical baselines certified substantially more pairs. The study therefore does not establish a quantum-specific performance advantage. It provides a matched-control evaluation that separates gains over a fixed baseline from gains attributable to a quantum component, a distinction relevant to assessing QML proposals for resource allocation in computational chemistry.

**Keywords:** Quantum machine learning; Isomer energy ranking; Conformal certification; Matched classical control; Δ-learning

# Summary of changes for run 8435e82c-4500-415c-a925-d08b84288f0d
**Decision: C — QML is novel but not empirically better.** QML does not earn the primary role on this evidence. Your frozen classical certification-graph study is unchanged.

**Frozen package and the five core files.** Nothing outside the new `analysis/QML/` folder and three new Lean files (`RequestProject/QMLRule.lean`, `QMLData.lean`, `QMLDecision.lean`) was changed. B0 was re-run from your unmodified frozen script and matches the frozen results exactly (`results/frozen_verification.json`). The five core files contain no QML method: they cover quantum *resource allocation*, and every quantum component in them had already been shown to be removable.

**Candidates.** I considered three:
- **C-A, quantum-kernel Δ-learning on 8 features:** rejected. It is a kernel swap, and classical surrogates for this kind of kernel are already published.
- **C-C, quantum uncertainty/scale model:** rejected. It only changes the conformal normaliser, which your frozen EXTENSION stage showed makes no difference, and QML + conformal prediction is already published.
- **C-B, QGD-Δ:** selected. Features come from simulated interacting quantum dynamics on the molecular graph (one qubit per heavy atom). The model predicts the low-cost method's error on each isomer pair relative to G4(MP2), and feeds that into your unchanged certifier.

The highest prior-art overlap I found for C-B was 3 out of 6. The literature screen was at title/abstract level, so "first" cannot be claimed.

**Results** (frozen QM9 test split, 181 formula graphs, 1 534 pairs, GFN2-xTB):

| Model | Certified pairs | Wrong certificates |
|---|---|---|
| B0 (frozen certifier) | 287 | 2 |
| Q1 (QGD-Δ) | 352 | 0 |
| B5-MF (classical mean-field version of the same dynamics) | 358 | — |
| B5-WL (Weisfeiler–Lehman graph kernel) | 523 | — |
| B4 (fingerprint kernel) | 505 | — |
| B3 (gradient boosting) | 615 | — |

- **Q1 vs B0:** +65 certificates (95 % CI [39, 92], Holm p = 0.0005).
- **Q1 vs its matched classical control B5-MF:** −6 (p = 0.62), no difference.
- **Q1 vs B5-WL, B4, B3:** significantly worse (−171, −153, −263).
- **Shot noise:** at 1 000 shots per time point Q1 certifies 246 pairs, fewer than B0.
- **External set X1:** Q1 3 vs B0 4 certificates; the set is too small for a firm conclusion.
- **Kernel audit:** Q1's kernel is no better aligned with the target than its classical controls, and its predictions correlate 0.85 with the mean-field model.
- **No hardware was used.** Everything is a classical simulation of at most 14 qubits, so no quantum advantage is claimed.

Lean checks that the pre-registered decision rule, applied to the recorded numbers, gives verdict C and rules out A and B (`qml_status_observed`, `qml_not_accepted`). The build succeeds with no `sorry` and only standard axioms. This checks how the rule applies to the numbers, not the numbers themselves; a separate script (below) compares those against the result files.

**Answer on a Q1-level paper:** not as a QML-first paper, because the central hypothesis failed against both the matched control and the strong classical baselines. What can be defended is your frozen classical paper, plus at most an honest negative-result benchmark note.

**Correction to the report.** The script that checks the ledger against the result files found one error: the report said all six models' graph coverage was consistent with the 0.95 target. That is wrong for B4: its coverage is 0.906 with a 95 % interval of [0.854, 0.944], so it under-covers. The report and ledger now say so.

**Files in `analysis/QML/`:**
- `QML_REPORT.md`: full report, including answers to your 12 questions.
- `QML_PROTOCOL.md`: the pre-registered protocol.
- `QML_LITERATURE_AUDIT.md`: the prior-art screen.
- `QML_CLAIM_LEDGER.md`: 23 claims, each marked supported, negative or unsupported and linked to its evidence.
- `QML_ABSTRACT.md`: an abstract reporting the negative result, with every sentence tagged to ledger claims.
- `scripts/check_ledger.py`: re-checks every automatically checkable number against the result files; it currently reports 0 failures.
- `results/`: raw outputs.

Everything is committed.

# Summary of changes for run 8012434e-fa60-47a8-85ab-03189b9828f5
TITLE

**Calibrated Certification Graphs for Decision-Relevant Isomer Energy Comparison Relative to a G4(MP2) Reference**

AUTHOR INFORMATION

[Author Name(s)]
[Affiliation(s)]
Corresponding author: [e-mail address]

ABSTRACT

Deciding which of two isomers is lower in energy is a routine step in computational screening, yet the reference-quality calculations needed to settle close cases are expensive and are seldom required for every pair. A low-cost method can often resolve the order on its own, but only if the uncertainty in its predicted energy difference is known. Adding independent per-molecule error bars usually gives bounds too wide to be useful, whereas bounds calibrated for single pairs lose their stated reliability once many pairs from the same molecular formula are judged together. We treat this as a decision problem and develop a classical framework, calibrated certification graphs, that separates orderings which can be accepted from an approximate calculation from those that must be escalated to an expensive reference. Structurally similar isomers sharing a molecular formula are linked into a formula-level graph. Differential errors of the approximate method, after a bond-count correction and scale normalisation, are calibrated over whole graphs by split conformal calibration of the maximum normalised score, so that all bounds within a new graph hold simultaneously. A pair is certified when its predicted gap exceeds its bound; the remaining pairs are passed to the reference. Under exchangeability of formula graphs, we prove, with a machine-checked argument, that the probability of any incorrect certificate within a graph is at most about 0.05, even when pairs are selected in a data-dependent way. Correctness is defined relative to G4(MP2), not to exact physical energies.

On held-out QM9 formula graphs, graph-level coverage ranged from 0.923 to 0.967 across four approximate levels, and at three of these levels 14–23% of isomer pairs were certified beyond the conventional sum of independent bounds. Counting only deployment-time reference evaluations, this meant 16–31% fewer expensive calculations; the saving holds only if the 36,801 existing calibration evaluations are treated as free. An exploratory size-band refinement raised within-band coverage to 0.964–0.981 but reduced the number of certificates from 287 to 190. External evaluation was limited, as the pre-registered target of 180 external formula graphs could not be met. On 16 graphs of polycyclic aromatic hydrocarbons and perfluorinated analogues, far from the calibration chemistry, graph coverage fell to 0.875, although none of the 11 certificates contradicted G4(MP2). Against a W1-F12 reference for C8H8 isomers, strained cages and benzocyclopropenes produced 2 incorrect certificates out of 180. Simultaneous Bonferroni calibration proved a competitive alternative, and coverage was not uniform across chemical families.

The work establishes a conditional, reference-relative procedure for selective escalation in isomer energy comparison, together with a formal statement of its guarantees and an empirical account of the statistical and chemical conditions under which those guarantees weaken. The expensive step could in principle be any costly method, but only G4(MP2) was examined.

KEYWORDS

Isomer energy comparison; Certification graphs; Conformal calibration; Uncertainty quantification; Computational chemistry

FINAL COMPLIANCE CHECK
- Word count: 451 (abstract body only; title, author information and keywords not counted)
- British English: PASS
- ICSTS format: PASS (fill in the author placeholders; the Times New Roman 12 pt, justified, A4, 2.5 cm margin, bold 14 pt centred title and .docx layout still has to be applied in Word)
- Keywords: PASS (5)
- Evidence consistency: PASS (every figure checked against the frozen claim ledger in `analysis/MANUSCRIPT/FINAL_CLAIM_LEDGER.md`: items C1, C2, C4, C5, C6, C8, C9, C10, C11 and C12)
- Overclaiming check: PASS

The same text is saved in `analysis/MANUSCRIPT/ICSTS2026_ABSTRACT.md` and committed.

# Summary of changes for run dc9ccd6f-d143-4228-907c-3fbbed54b649
**Final decision: B, minor documentation or presentation fixes.** The audit found no fatal problem, and no major experimental blocker remains for the narrowed claim set. It is not A because submission still needs:
- the abstract, which you asked me not to write yet;
- author, funding and competing-interest statements;
- journal-style reference formatting;
- a full-text check of the seven closest papers, since my literature screen only covered titles and abstracts.

I did not modify any frozen stage (E0, E1, S1, S2, FINAL, EXTENSION). All 20 deliverables are in `analysis/MANUSCRIPT/`, indexed in `README.md`.

**What the audit found (`FINAL_AUDIT_REPORT.md`)**
- 0 fatal and 4 major findings. None of the major ones can be fixed without new data, so each is handled by weakening the claim and disclosing it:
  - External validation is underpowered: power is 0.371 on X1 and 0.211 on PAF64, and the target of 180 external graphs was not met.
  - There is no advantage over Bonferroni. On the C8H8 set, the simple independent (2B) bound beat the method (384 certificates, 0 wrong, versus 180 with 2 wrong).
  - QM9 validity holds by design (random formula split), and QM9 had already been examined in earlier stages.
  - Correctness is relative to G4(MP2), not exact energies.
- Other findings the manuscript now states openly:
  - Bonferroni matches size-band calibration per band.
  - Calibrating on random groups that ignore the molecular formula also gives valid coverage, so the formula grouping is not what makes the method valid.
  - PAF64 graphs are smaller than the QM9 calibration graphs (4.50 vs 8.37 edges), so their coverage is not directly comparable.
- **Phase 4:** "NO MAJOR EXPERIMENTAL BLOCKER REMAINS" for the narrow claim. The research-development cycle is stopped.

**Claim ledger (`FINAL_CLAIM_LEDGER.md`)**
- 15 claims, now frozen. After the freeze I made three changes, each only adding a limitation or clarifying a count:
  - PAF64 graph size;
  - naming the polyyne failure class;
  - C8H8 has 44 distinct isomers in the data release. Your summary said 45; that is the source paper's figure.

**Novelty and literature**
- Novelty is category C (methodological integration/application); the size-band extension is D (incremental). `NOVELTY_STATEMENT.md` gives a safe and a forbidden wording.
- `LITERATURE_POSITIONING.md` covers 17 groups of close papers with threat levels. The closest statistical precedents are max-score simultaneous conformal bands and max-rank multiple testing. No "first" claim is made.
- All 50 cited references were checked against Crossref or arXiv records.

**Reproducibility (`REPRODUCIBILITY_CHECKLIST.md`)**
- In a fresh clone, the S1, S2 and FINAL result files reproduce byte-for-byte. The EXTENSION file matches up to floating-point round-off (at most 1.1e-13 relative); all counts and verdicts are identical.
- Dataset hashes match, figures and tables regenerate identically, and the Lean development builds with no `sorry` and standard axioms only.
- I added `requirements.txt`, which was missing.
- Three items are partial:
  - The package versions listed in the frozen S2 report do not reproduce S2 exactly; the versions in `requirements.txt` do.
  - Lean checks the abstract statements, not the Python code.
  - X1 energies were not recomputed from scratch.

**Manuscript (`MANUSCRIPT.md`)**
- Sections 1–15, Table 6 of formal guarantees, figure captions and a checked reference list; the abstract is left as `[ABSTRACT TO BE GENERATED FROM USER-PROVIDED FORMAT]`.
- Tables 1–5 and six figures are generated from the frozen results. A script confirms every number in the manuscript traces to a frozen source (0 untraced) and scans for overclaim words; every remaining hit is negated or limiting.

**Other deliverables**
- `FINAL_STATUS.md`: the statistical-validity, external-validation and limitations statements, plus the decision.
- `REVIEWER_ATTACKS.md`: the four reviewers and the editor.
- `REVISION_LOG.md`: 14 manuscript revisions made after the reviewer and consistency passes.
- `PRESUBMISSION_CHECKLIST.md`, `MANUSCRIPT_ARCHITECTURE.md`, `FIGURE_TABLE_PLAN.md`, `SUPPLEMENTARY_PLAN.md`.

All work is committed.

# Summary of changes for run 62d956cb-e102-40cb-9783-3fbe7a445746
**Final decision: B, the extension survives as a refined conditional method.** Only one extension component passed the pre-registered rules: grouping molecules by size band when calibrating ("size-band calibration"). It is an incremental extension, not a new method, and the core method keeps its earlier classification as a new application. All extension evidence is exploratory, not confirmatory. None of the frozen E0/E1/Stage 1/Stage 2/final results were changed.

**What survived.** On the QM9 test graphs, size-band calibration raised coverage within each size band from 0.925–0.944 to 0.964–0.981. The cost was fewer certificates (287 → 190). It issues no certificates on X1 or on the strong-shift PAF64 set (X3), so it does not solve the shift problem.

**What was rejected (negative results):**
- **Density-ratio shift weighting:** no guarantee at all, because the calibration and deployment chemistry do not overlap.
- **Shift bound:** leaves X3 coverage at 0.875.
- **Composition-based groups:** drop coverage on CHO molecules to 0.833.
- **Reference-uncertainty bound:** infinite, because only 15 G4(MP2)/W1-F12 pairs exist. `fifteen_pairs_insufficient` proves no finite bound is possible below level 1/16.
- **Failure flags:** made things worse (4 wrong certificates vs 2).
- **Other risk scores:** gave no benefit.
- **Cost-aware budget split:** identical to Bonferroni.
- **Adaptive budget split:** invalid (5 wrong certificates vs 2).
- **Graph-wide risk:** correlation between edges in the same graph is about 0.06, so there is no gain over Bonferroni.
- **Combined framework:** not retained.

**Impossibility results.** No distribution-free guarantee can hold under arbitrary shift (`arbitrary_shift_impossible`). Marginal coverage does not imply coverage within each chemical group. Correctness relative to G4(MP2), relative to a higher-level reference, and relative to the true physical value are kept separate throughout.

**Lean.** `RequestProject/ExtensionTheory.lean` contains 16 theorems. It builds with no `sorry` and uses only the standard axioms (`propext`, `Classical.choice`, `Quot.sound`). Key theorems:
- a shift bound derived from a coupling rather than assumed;
- group-wise validity implies marginal validity, but not the reverse (with a counterexample);
- a reference-composition bound valid under any dependence, and the sum of failure probabilities can actually be reached;
- a proof that splitting the error budget after seeing the data breaks the guarantee (worked example: 76/400 wrong certificates against a 40/400 level).

These are elementary results, not new conformal theorems. The main ones are registered in the Properties table as proved.

**Deliverables.** All 18 required documents and `THEOREM_MAP.md` are in `analysis/EXTENSION/`, along with scripts, results, tables and figures. The pipeline was run twice (the project and a fresh clone) with identical output hashes. The protocol was committed before the final results were computed, and deviations are logged in `EXTENSION_PROTOCOL.md` §7. Answers to the 10 final questions are in `EXTENSION_FINAL_VERDICT.md`, and the manuscript-level statement is in `FINAL_RESEARCH_CONTRIBUTION.md`.

# Summary of changes for run 4f37b052-06f0-4a72-839a-4eb34fa84bbf
I finished the final validation stage. The main result is that the required 180-graph external validation could not be carried out. **Final status: B — RESEARCH ESTABLISHED ONLY AS A NARROW CONDITIONAL METHOD.** E0, E1, Stage 1 and Stage 2 were not modified.

**External benchmark.** No accessible dataset has 180 or more qualifying formula graphs; the search is recorded in `analysis/FINAL/FINAL_PROTOCOL.md` §0.2. The only new independent set was PAF64 (figshare 10.6084/m9.figshare.28147052; G4(MP2) reference; polycyclic aromatic hydrocarbons and their perfluorinated analogues, 16–35 heavy atoms). After removing 4 molecules already used in Stage 2, it gives 124 molecules in 16 formula graphs with 72 edges. The power criterion is therefore marked **FAILED**.

**How it was run.** The protocol was written and committed before any result was computed. The calibration, graph rule, threshold and decision rule are unchanged from Stage 2. GFN2-xTB energies were recomputed with the same software (tblite 0.7.0); a check reproduced the Stage-2 X1 energies to 5·10⁻¹¹ Eh. The full experiment ran twice from clean clones and produced a byte-identical `results/final.json`. The Lean files build with no `sorry` and only the standard axioms; the frozen decision rule gives status B when evaluated in `RequestProject/FinalDecision.lean` on the recorded numbers.

**Results on PAF64 (max-score method):**
* **Coverage:** graph coverage 14/16 = 0.875 (95% CI 0.617–0.984); edge coverage 0.958.
* **Certificates:** 11 certified edges, 10 of them beyond the independent 2B bound, 0 wrong. Median d/(2B) is 0.328.
* **Power:** 0.211 to tell 0.95 from 0.90 coverage (p = 0.189).
* **Distribution shift:** strong (class C).
* **Failures:** the 3 uncovered edges are high-energy non-benzenoid C22 isomers; the predicted order was still correct on all of them.
* **Bonferroni:** it gives the same 11 certificates with essentially the same bound width, so max-score shows no advantage here (on the Stage-2 set Bonferroni certified more). The superiority claim has been removed.
* **Computational saving:** 12.3% fewer expensive evaluations than 2B. The net saving is positive only if the existing QM9 calibration data (36,801 reference evaluations) count as free; if they are charged, break-even takes about 2,831 batches of this size.

**Not executed:** a higher-level reference for PAF64 (no data), external DFT levels (cannot be recomputed here), and Google Scholar/Scopus/Web of Science searches (no access).

**Answers to the final questions**
1. **Established:** a classical filter that certifies isomer energy orderings relative to G4(MP2). It has a formally proved guarantee: if calibration and test formula graphs are exchangeable, every certificate in a new graph is correct with probability ≥ 0.95. On QM9, graph coverage was 0.923–0.967. On two small external sets (40 and 16 graphs), none of the 15 certificates contradicted G4(MP2).
2. **Not established:** validation at the pre-registered power (16 of 180 graphs); coverage under strong shift; validity against higher-level references or exact energies; elements beyond C/H/N/O/F; any advantage over Bonferroni; savings that don't depend on free calibration data; any quantum role.
3. **Assumptions:**
   * formula graphs are exchangeable between calibration and deployment;
   * the frozen graph rule is used;
   * edge selection never uses test reference values;
   * G4(MP2) is the reference that defines correctness;
   * the PAF64 source values are vibrationless isomerization energies;
   * the calibration data are free (needed only for the net-saving claim).
4. **Strongest contribution:** novelty class D, an adaptation of an existing method. Established max-score split-conformal calibration is applied to differences in isomer energy errors over formula graphs. The result is order certificates relative to the reference, with a formal guarantee and a pre-registered, reproducible audit.
5. **Strongest supported claim:** under exchangeability, the filter certified 14–23% of QM9 isomer pairs beyond the independent bound at three approximate levels, with graph coverage 0.923–0.967. On two small, underpowered external sets of larger polycyclic molecules, none of its 15 certificates contradicted G4(MP2).
6. **Must not appear:** universally valid, broadly generalizable, general chemical-space validity, exact energy certification, reference-independent certification, quantum advantage or quantum-enhanced, "first", guaranteed savings, superior to Bonferroni, new conformal theorem, "externally validated" without qualification, best/optimal/outperforms — and euphemisms implying any of these.
7. **Final status:** B, narrow conditional method.
8. **Sufficient to freeze claims?** Yes, but only the narrow conditional claims in `FINAL_CLAIM_FREEZE.md` §1. The missing 180-graph validation must be stated as a limitation. No further stage is proposed.

**Files.** All 17 required documents are in `analysis/FINAL/`, plus the copies `data_audit.md` and `REPRODUCIBILITY.md` and the machine-readable results in `analysis/FINAL/results/`. The final research paragraph is in `FINAL_VERDICT.md`. Every number in `FINAL_ABSTRACT_FACT_SHEET.md` names its source file, and `scripts/check_fact_sheet.py` confirms all 48 against those files. Everything is committed.

# Summary of changes for run 5524fad7-7783-4e3b-a558-5224b221f99d
**Verdict: B — research established only as a narrow conditional method. Answer to the central question: PARTIALLY — only a narrower claim is established.** The complete methodology is not frozen; only the narrow claim is. The full audit, with sections A–AI exactly as you listed them, is in `analysis/S2/S2_REPORT.md`, and the numerical tables are in `analysis/S2/S2_TABLES.md`.

**How the audit was run**
- I committed a written protocol with a fixed decision rule (`analysis/S2/S2_PROTOCOL.md`) before looking at any external result.
- E0, E1 and Stage 1 were not changed. The Stage-1 code was re-run and reproduced the frozen Stage-1 numbers before it was used.
- Two full runs produced identical output files; the hashes are logged in `analysis/S2/results/`.

**External data.** Neither set was inspected in earlier stages.
- **X1 (PDS 10–14 set):** 191 named organic molecules with 10–14 heavy atoms and G4(MP2) reference energies. This is outside the QM9 size range.
- **X2 (45 C8H8 isomers):** reference energies at W1-F12, a higher level than G4(MP2).
- GFN2-xTB energies were computed for all of QM9 and both external sets with the same software.

**Key results**
- **X1, safety:** with the QM9 calibration unchanged, 38 of 40 graphs were fully covered (0.95, 95% interval [0.831, 0.994]). Edge coverage was 0.975 and no certificate was wrong. The same held when graphs were chosen at deployment using approximate energies only.
- **X1, usefulness:** only 4 of 79 edges were certified, 3 of them newly relative to 2B (3.8%, below the 5% threshold set in advance). That saves 3.2% of expensive calculations vs 2B. The median bound was 0.30 × 2B.
- **X2 (higher-level reference, hard cases):** edge coverage was 0.866 and 2 of 180 certificates were wrong. Both involve strained cages or benzocyclopropenes, where the GFN2-xTB error (25–35 kcal/mol) exceeds the bound. The wrong orders come from the approximate method's error, not from G4(MP2).
- **Reference uncertainty:** the 95th-percentile disagreement between G4(MP2) and W1-F12 on differences was 1.686 kcal/mol (15 pairs). Certification is therefore relative to G4(MP2), not to exact energies.
- **Max-score vs Bonferroni:** Bonferroni certified more on the external set (7 vs 4, both with no wrong certificates). On QM9, max-score is better at 3 of 4 levels, but only moderately. Calibrating on random pseudo-graphs that ignore formulas works about as well, so formula clustering is not shown to cause the gain.
- **Computational utility:** on QM9, 16–31% fewer expensive calculations than 2B. The one-time calibration needs 36,801 reference energies, which pays back only because that data set already exists publicly.
- **Statistical power:** 40 external graphs give only 0.37 power to tell 0.95 from 0.90 coverage, so subgroup results are underpowered.
- **Novelty:** after a literature search (1,144 unique records screened; logs in `literature/`), the contribution is an application of established statistical tools to a new scientific problem. No new theorem or calibration mechanism is claimed. No quantum component is needed: the method works entirely with classical methods.

**Failed criteria:** power, the higher-level reference test, certification gain, and the requirement for two external datasets.

**Lean results.** All build with no `sorry` and only standard axioms.
- `RequestProject/S2Theory.lean`:
  - `pipeline_correct_prob`: if graphs are exchangeable, the full pipeline, including expensive evaluation of uncertified edges, gives the reference order on every edge of the test graph with probability at least k/N.
  - Monotonicity of unresolved pairs and expensive evaluations as bounds loosen, with a counterexample showing evaluations are not monotone without that condition.
  - `coverage_transfer`: how coverage changes under a shift in distribution.
- `RequestProject/S2Rule.lean`, `S2Data.lean`, `S2Decision.lean`: the fixed decision rule, applied to the recorded numbers, gives status B and the answer PARTIALLY (`s2_status_observed`, `s2_central_answer`). Lean checks what the rule concludes from those numbers; it does not re-check the Python statistics.

**Frozen narrow claim:** a safe, conservative, classical filter for comparing molecules against G4(MP2). It is proved under formula-level exchangeability within the QM9 population, and was not violated on one independent population of 10–14 heavy-atom molecules at one approximate level (GFN2-xTB). Strained or unusual π-systems are a known domain limitation.

**Single next action:** run the frozen Stage-2 protocol unchanged on an independent external isomer benchmark large enough for the test:
- at least 180 formula graphs, giving power of at least 0.8 for 0.90 vs 0.95;
- a reference at G4(MP2) level or better, and molecules outside QM9;
- the approximate levels recomputed with the same software on both QM9 and the external set;
- strained and polycyclic families included.

# Summary of changes for run 407638b8-a91b-4daf-8265-f19fe87b4862
**Stage-1 status: SURVIVES under the pre-registered rule, with a narrower claim than "safe certification of molecular energy comparisons".** Answer to the final question: **YES — ESTABLISHED UNDER CLEARLY STATED ASSUMPTIONS**:
- bounds hold relative to the G4(MP2) reference, not exact energies;
- deployment formulas behave like QM9 formulas (C/H/N/O/F, ≤ 9 heavy atoms);
- graphs have ≤ 10 edges and are built by the same fixed rule used in calibration.

Without these assumptions the answer would be PARTIALLY. The full audit, sections A–AD, is in `analysis/S1/S1_REPORT.md`; the tables are generated into `S1_TABLES.md`.

**How it was run.** I committed `analysis/S1/S1_PROTOCOL.md` before computing any Stage-1 number. It fixes the unit, splits, graph rule, methods, criteria and decision mapping. E0 and E1 were not changed or rerun.
- **Unit:** the molecular formula. A fixed hash assigns formulas to fitting, calibration (143 graphs) and test (181 graphs), so all three are formula-disjoint.
- **Method:** each formula graph's maximum normalized edge score is calibrated, giving `d = σ̂·q_GM`. It was compared with 2B, per-edge conformal, one-edge-per-graph conformal and Bonferroni.
- **Checks:** all leakage checks pass, including one showing certification decisions don't change when reference gaps are shuffled. Two final runs gave identical output.

**What holds on the test formulas:**
- **Validity and safety:** all edges of a graph hold together in 0.923–0.967 of graphs across the four levels; per-edge calibration manages only 0.65–0.75. At most 2 of 181 graphs contain a wrong certificate.
- **Tightness:** the median of `d/2B` is 0.31–0.54.
- **New decisions:** 14–23 % of pairs are newly certified at GFN2-xTB, PBE/DZP and B3LYP/TZP, with 0–2 wrong.
- **Artifact and adaptive checks:** the gain survives composition controls. Edges chosen by approximate energy stay valid when the multiplier is calibrated with the same rule.

**What the audit found against it:**
- **Validity is guaranteed by the design.** With a random formula split, the theorem makes coverage nominal on average by construction, so that number is not new evidence. Across 200 re-splits, 5 % of splits fall below about 0.91.
- **The max-score step isn't what fixed E1.** Bonferroni is also valid on this split and nearly as tight. Calibrating on formula units is what repaired E1's graph failure.
- **Exact-energy validity is not established.** Requiring a 1 kcal/mol reference margin drops graph coverage to 0.85–0.94. Certifications that survive the margin (2–17 % of pairs) are sound only if G4(MP2) isomer-difference errors stay within 1 kcal/mol, which is unverified.
- **Weak cases:** at PBE/SZ only 2.3 % of pairs gain a certification, and the aromatic holdout gives 0.667. The 14 hydrocarbon graphs undercover (0.71–0.86). Isomers of conjugated triple-bond chains are an adversarial failure class.
- **Limited power:** 181 graphs can distinguish 0.95 from 0.90 coverage, but not from 0.93. Subgroup tests are underpowered.
- **GMTKN55:** its leave-one-subset-out coverage is fixed at about 53/55 by the ranking arithmetic, so it carries no evidence.

**Formal results.** `RequestProject/S1Theory.lean` builds with no `sorry` and only the standard axioms:
- `graph_max_simultaneous_coverage`: every edge of a new graph is covered at once, assuming the graphs are exchangeable.
- `graph_max_selection_safe`: the guarantee survives any choice of edges within the graph, such as the certified ones.
- `graph_false_certification_le`: bounds the chance of any wrong certificate in a graph.
- `certify_sound_with_reference_margin`: a margin makes certificates sound against exact energies; `reference_margin_needed` shows it is required.

`S1Rule`, `S1Data` (generated) and `S1Decision` check that the rule gives SURVIVES from the recorded numbers (`s1_status_observed`). They do not re-verify the Python statistics. All earlier theorems are audited in section T; the conformal ones are conditional on exchangeability.

**Novelty.** I ran 56 queries across arXiv, Crossref, Europe PMC, OpenAlex and Semantic Scholar, plus 10 targeted queries. About 1,050 titles were screened and about 25 abstracts read, with no full texts; Google Scholar and Scopus were not searched. The statistical mechanism is established: maximum-score simultaneous conformal prediction and conformal prediction for new groups (Diquigiovanni et al.; Dunn, Wasserman and Ramdas; Lee, Barber and Willett). The remaining contribution is the application. No retrieved work combines calibrated differential-error bounds, formula-level calibration and graph-level order certification, but "first" claims are not supported.

**Quantum role:** optional, not essential; no quantum advantage is claimed.

**Next action:** a pre-registered final research stage covering the complete algorithm, baselines, ablations, computational utility, reproducibility and final novelty and claim audits. It must run on a molecular dataset not yet inspected, beyond QM9's size range, with a higher-level reference for some isomer pairs.

The README, THEOREM_MAP and Properties table are updated, and all work is committed. Re-running the analysis needs the existing `analysis/E0/data/qm9_molecules.csv`; the per-edge records are regenerated by the scripts.

# Summary of changes for run 19bbe08c-c7ea-4632-b8e0-1f01071ac93a
**E1 decision: REFORMULATE.** To the central question, the answer is **PARTIALLY — ONLY A NARROWER CLAIM IS ESTABLISHED.** The pre-registered rule, applied to the recorded statistics, gives this verdict and Lean confirms it (`e1_decision_observed`). The full report, sections A–AF, is in `analysis/E1/E1_REPORT.md`.

**How E1 was run.** I committed the protocol (`analysis/E1/E1_PROTOCOL.md`) before computing any E1 number. It fixes the splits, pair types, features, methods, α = 0.05, the pass criteria E1-A to E1-I and the decision mapping. E0 was not changed.
- **Pipeline:** developed on calibration data only. The final test was run once, plus one identical rerun as the reproducibility check.
- **Data:** the E0 QM9 test half was the final test. E0 had already looked at it for other statistics, so it is not pristine. A subset of molecules never used in any E0 pair gives the same coverage.
- **Leakage fixed:** E0's decision-impact table certified pairs using the reference gap, which isn't available at deployment. E1 certifies with the approximate gap only.
- **Proposed bound:** a normalized split-conformal bound `d = σ̂(structure)·q̂`, applied after the pre-specified composition/bond correction. It was compared with `2B` and with a plain q95 percentile. All tables are generated from the results files in `analysis/E1/E1_TABLES.md`.

**What survives**, on QM9 pairs of a molecule and its most fingerprint-similar isomer:
- **Coverage** is 0.959, 0.944 and 0.953 at GFN2-xTB, PBE/SZ and B3LYP/TZP.
- **Tightness:** the median of `d/2B` is 0.11–0.18. Against random isomer pairs calibrated the same way, `d` is 3.5–4.3× smaller.
- **Gain:** 20–41 % of pairs are newly certified, with 0.2–1.2 % wrong certificates.

**What fails:**
- **Coverage at PBE/DZP:** 0.918, with the whole 95 % CI [0.905, 0.930] below 0.95.
- **Formulas absent from calibration:** coverage is 0.83–0.92. Leaving one chemical family out drops it to 0.82 for aromatic molecules. The theorem's exchangeability assumption fails for this split, and random unrelated-pair controls also undercover (0.888 at PBE/SZ).
- **Selection:** among certified pairs, 5.7–17.8 % of bounds are violated, above the nominal 5 %.
- **Whole graph:** with per-edge α, 49–65 % of formula graphs contain a violated edge. Bonferroni brings this to 7.5–14.5 %, still above 5 %, and cuts the new certifications to 1–9 %.
- **Reference resolution:** the DFT-level bounds (about 1.5 kcal/mol) are the size of the G4(MP2) reference uncertainty.
- **GMTKN55 (secondary):** passes its thresholds, but with effective sample sizes of only about 65–180. Leave-one-subset-out coverage falls to 0.33–0.70 for ISOL24 and MB16-43.

**Three layers:** statistical validity, certification safety and scientific utility are each CONDITIONAL. The Certification Graph as a complete framework is NOT ESTABLISHED.

**Novelty:** the calibration step is standard normalized split-conformal prediction, so the statistical mechanism is not new. I found no substantially equivalent prior work for the full combination. The search was limited to 18 arXiv and Crossref queries, and I read abstracts only. No quantum advantage is claimed.

**Next action:** pre-register a formula-cluster simultaneous calibration, which calibrates the maximum normalized edge score of each formula graph, and test it on the formula-disjoint split.

**Lean.** The whole project builds with no `sorry` and only the standard axioms.
- `E1Rule.lean`, `E1Data.lean` (generated from the results) and `E1Decision.lean` apply the pre-registered rule to the recorded numbers. They also confirm the rule can return every decision. They do not re-verify the Python statistics.
- `E1Theory.lean` adds, among other results:
  - `split_conformal_edge_coverage`: coverage in the form the code implements;
  - `coverage_fails_without_exchangeability`: exchangeability cannot be dropped;
  - `wrong_cert_prob_le`, `conditional_fcr_le`: bounds on wrong certificates;
  - `selection_breaks_coverage`: marginal coverage does not survive selection;
  - `bonferroni_graph`: the graph-wide union bound;
  - `gap_certified_acyclic`: direct gap certificates can never form a cycle; the data had 0 cycles in 255 graphs.

The code states exactly what these theorems assume. The mismatch is that the exchangeability hypothesis does not hold for the chemical splits.

README, THEOREM_MAP and the Properties table are updated, and everything is committed. Per-pair records (`results/e1_qm9_final_pairs.csv.gz`) are regenerated by the scripts rather than committed. A clean rerun needs the E0 data files.

# Summary of changes for run 3e3e10ac-faec-4508-b3e1-1d7fcfeaba19
I formalized the E0 analysis in Lean as four new files. Everything builds with no `sorry` and only Lean's standard axioms (propext, Classical.choice, Quot.sound). Lean can't check the chemistry or re-run the statistics, so two things are formalized:
1. The pre-registered decision rule, applied to the recorded numbers, which reproduces the verdict: **CONDITIONAL PASS**.
2. The mathematical facts the audit's interpretation relies on.

**1. The decision, checked from the recorded numbers**
- `RequestProject/E0Rule.lean` writes out the rule fixed in `analysis/E0/E0_PROTOCOL.md`:
  - criteria S1–S8 with the thresholds 0.5, 0.7, 0.85 and 0.9;
  - majority rules of 3 of 4 levels (QM9) and 4 of 5 (GMTKN55);
  - fail conditions (a), (b), (c);
  - the PASS / CONDITIONAL PASS / FAIL mapping.
- `RequestProject/E0Data.lean` holds the statistics the decision depends on. It is generated by `analysis/E0/scripts/export_lean.py` directly from the JSON results. Each number is written as the shortest decimal that reads back as exactly the stored value, so nothing is rounded.
- `RequestProject/E0Decision.lean` proves the verdict and the per-criterion outcomes by evaluating the rule on those numbers:
  - `e0_verdict_observed`: the verdict is CONDITIONAL PASS.
  - MultiXC-QM9 supports all eight criteria and triggers no fail condition.
  - GMTKN55 fails through condition (c). S1, S3, S5 and S8 hold; S2, S4, S6 and S7 do not. S2 and S7 fail at every one of its five levels.
  - The exploratory bond-corrected QM9 numbers give the same verdict.
  - `e0Verdict_nontrivial` confirms the rule can also return PASS and FAIL, so the result isn't built in.
- **Limit:** this checks only what the rule concludes from the stored numbers. It does not verify the Python statistics themselves (bootstrap intervals, quantiles, medians).

**2. The mathematics behind the interpretation** (`RequestProject/E0Theory.lean`)
- **Independent bound:** absolute bounds |b_i|, |b_k| ≤ B give |b_i − b_k| ≤ 2B, and that bound is attained (`indep_diff_le`, `indep_diff_sharp`).
- **Composition artifact:**
  - A per-atom additive bias cancels exactly between isomers, whatever its size (`isomer_diff_eq`, `isomer_diff_le`).
  - Isomer differences don't change under any linear atom-count correction (`linear_correction_isomer_invariant`).
  - `raw_ratio_artifact`: the differential bias can be below any fraction of the raw 2B even when the residual errors don't cancel at all. This is why the audit rejected the raw MultiXC-QM9 ratios as evidence.
- **What a tighter edge buys:**
  - `certify_sound`: the gap rule is correct whenever the pairwise bound holds.
  - `indep_cannot_certify`: absolute bounds alone can't certify a gap of 2B or less.
  - `edge_certifies_beyond_indep`: when d < gap ≤ 2B (the "newly certifiable" pairs in the audit), the edge bound certifies the pair and absolute bounds cannot.
  - `violated_edge_misleads`: if the edge bound is violated, the same rule can certify the wrong order. This is why quantile-based edges had a nonzero wrong-certificate rate in the audit.
- **Guarantee for calibrated edges** (the form proposed for the next stage):
  - `conformal_coverage`: if the N differential-bias scores are exchangeable, a test score is covered by the rank-k calibrated edge with probability at least k/N.
  - `card_covered_ge` is the counting argument underneath.
  - `covered_le_threshold` shows a covered score lies at or below the k-th calibration quantile.
  - `all_edges_hold_prob` is a union bound over the edges of the graph.
  - The edges actually used in the audit were plain 95th-percentile values and do not carry this guarantee.

`README.md` and `analysis/E0/E0_REPORT.md` now point to the Lean files. I added five entries to the Properties table: the decision-rule definition, plus four properties marked proved (the verdict, the raw-bound artifact, the edge-versus-2B comparison, and the calibrated-edge coverage guarantee). Everything is committed.

# Summary of changes for run 6582b87a-6fa4-4f7d-9197-df9f0e2cbcc4
**Stage 4 did not establish a strong new research direction.** I picked one candidate conditionally: certifying a top-k decision when systematic errors are *partly shared* between similar molecules evaluated at the same fidelity level. It is the only candidate whose novelty comes from a new mathematical formulation rather than a renaming. It still has to pass one empirical test and one open theorem, both below. The full answer is in `STAGE4.md`, sections A–AJ exactly as requested. Nothing was run experimentally and no numbers are claimed. There is no abstract, introduction or title.

**Diagnosis of DRQR.** Its mechanism is standard adaptive top-k selection. Two things weaken its framing further:
- **Decision-relevance is now published.** A 2026 preprint (*Decision Kernels for QEM*, 2607.02888) makes the "decisions depend on gaps, not accuracy" point for quantum error mitigation, including top-k filtering.
- **Shared error cannot be identified from the data alone.** Two 2026 preprints show this, one on free-energy perturbation networks and one on LLM judge ensembles.
- **DRQR's bias model is the weak point.** It bounds each molecule's error on its own, which ignores the well-known error cancellation between similar molecules (congeneric ligands, isodesmic schemes, small-active-space VQE). That makes its bias floor overly pessimistic exactly near the selection cut-off.

**Selected direction: certification graphs.**
- **Model.** At level m every molecule's bias is at most B_m, and two molecules' biases differ by at most d_m(i,k). Levels are unrelated to each other. DRQR is the special case d = 2B.
- **Certificate.** Molecule i is certified above j exactly when a chain of evidence from i to j has negative total weight. This is a shortest-path condition on a "certification graph".
- **Cost to certify.** The minimum computation needed is defined on that graph (section W).

**Proved in Lean** (`RequestProject/Stage4.lean`; the whole project builds, with no `sorry` and only standard axioms):
- **Exact identifiability:** an order is certifiable if and only if a negative chain exists. This assumes symmetric d and data consistent with the model. The proof includes the underlying linear-programming duality and needs no finiteness assumption.
- **Soundness, a model-violation alarm and finite shots:** a model-violation alarm fires when the data contradict the bias bounds (a negative cycle). A widening rule makes the certificates valid with finite shots.
- **Pair converse:** at one level, a gap of at most min(d, 2B) cannot be certified with any number of shots.
- **Beats DRQR's bias floor:** an explicit instance is certified through cancellation, while DRQR's model admits a reversal.
- **Bridges:** two molecules that never share a level can be certified through a third molecule evaluated at both levels, and removing that evaluation breaks the certificate. So the most useful next computation can be on a molecule that is not itself ambiguous.
- **Pairwise, not per-molecule:** the level a molecule needs depends on its competitor, so no per-molecule fidelity rule is optimal.
- **NP-hardness:** choosing the cheapest set of evaluations that certifies the decision is NP-hard, by reduction from hitting set. The exact cost correspondence is proved in Lean; that the reduction is polynomial is argued by hand.

**Still open:**
- the matching cost lower bound (T6), which is the central open theorem;
- any approximation guarantee for the planner;
- the assembled anytime-correctness proof (its ingredients are proved).

**Quantum role.** It is low (1/5) and I say so. Every theorem survives replacing the quantum estimator with a classical one. The quantum part is the application: an expensive level, error shared within a calibration epoch, and matched active spaces. No quantum advantage is claimed.

**Novelty claim.** It is hedged and applies only to the records retrieved (section AH, claim–evidence matrix in AE). None combines: no exact level + partly shared error + multiple levels + decision certification + choosing which evaluations to run. The individual ingredients all exist.

**DRQR's fate.** Option C: its mathematics becomes the foundation of the new problem, since DRQR is exactly the no-cancellation special case. If the premise test fails, fall back to Option A.

**Literature search.** It went beyond arXiv this time:
- **Crossref and Europe PMC:** 77 queries, 836 records.
- **OpenAlex:** 192 records; cut short by the service's rate limit.
- **arXiv:** about 237 new records from 50 targeted "kill" queries.

Scripts, logs and raw results are in `literature/`. About 30 abstracts were read and no full texts. Google Scholar, Scopus and patents could not be searched.

`THEOREM_MAP.md`, `README.md` and the Properties table are updated.

## EXACT NEXT ACTION
Run the E0 premise test: on GMTKN55 and MultiXC-QM9, measure for every cheap level how the empirical differential bias |bᵢ − bₖ| between similar molecules compares with twice the absolute bias bound, and abandon the certification-graph direction if near-neighbour cancellation is weak (ratio ≳ 0.7).

# Summary of changes for run 31b4a49a-bd11-4c3f-b0b8-0d7c98d0a0de
I finished the Stage-3 audit. The main deliverable is `STAGE3.md`, which has sections A–O exactly as the brief asks. No experiments were run, no simulation or benchmark results are reported, and I did not write an abstract, title or introduction.

**New Lean results.** Everything in the two new files builds, contains no `sorry`, and uses only the standard axioms (`propext`, `Classical.choice`, `Quot.sound`).
- **`RequestProject/Stage3.lean`:**
  - **Bias-limited impossibility:** a multi-level version, a joint-pair version, and bounds on the probability of certifying.
  - **Midpoint radius vs threshold:** under equal biases the threshold is gap > 4b. With favourable biases, certification can happen below that threshold, so gap > 4b is a worst-case guarantee, not an exact boundary.
  - **Certification over score boxes:** rules for certifying selected and rejected candidates. The rejected-side rule needs an extra hypothesis that no score sits exactly on the cutoff.
  - **Earlier certifications stay valid:** a certification made in an earlier round remains correct.
  - **Protein term drops out:** if every ligand is ranked against the same protein, the protein energy has no effect on the top-k decision.
- **`RequestProject/Stage3Assembly.lean`:**
  - **Whole-run cost bound:** a model of a full DRQR run, round by round, and the Stage-2 per-candidate cost bound B₀ + 4Φᵢ proved over the whole run.
  - **At a fidelity level:** the same bound stated for a concrete fidelity level, for both selected and rejected candidates. The rejected side again assumes no score exactly at the cutoff.
- `THEOREM_MAP.md` lists every theorem name, and each was checked to exist.

**Corrections the audit makes to earlier claims:**
- The claim "first framework for top-k certification when every fidelity level is biased" is **rejected**. Close prior work includes Mukherjee et al. 2021 (PIBAI) and a 2026 two-point impossibility result (Ao et al.).
- A constant-factor oracle guarantee for the multi-fidelity algorithm is **false** for the current algorithm. `STAGE3.md` reports this as a negative result.
- For ranking against one protein, the error bound that matters is b_complex + b_ligand, not 3ε. The 3ε bound applies only to absolute binding energies.
- The recommended framing is a general framework for certifying decisions from noisy estimates, with quantum estimation as one application. None of the theorems depend on the estimator being quantum.

**Readiness gates:** A (theory) and B (formal verification) PASS. C (literature novelty), D (implementation), E (experiments), F (statistics), G (reproducibility) and H (manuscript) FAIL.

**Literature search limits:** it covered arXiv only (66 queries, 432 unique records, logged in `literature/`), and I read four papers in full. IEEE, ACM, APS, AIP, Springer, Nature and Google Scholar were not searched, so the novelty verdict is provisional.

**Next action:** task T1, the literature search outside arXiv, before any implementation or writing.

I also updated `README.md` and the Properties table: the six new results are marked proved, and the 3ε binding-energy entry now carries the ranking caveat. All work is committed.

# Summary of changes for run 1d2d8144-0112-425c-91a3-eca4794b6075
**The strongest defensible version of DRQR is a certification theory for top-k screening in which *every* fidelity level is biased. It is not a new sampling method, and it is not quantum-specific.** Its core results are now proved in Lean. The cost bound for the actual algorithm is only partly proved. The multi-level oracle comparison is false for the algorithm as designed. There are still no experiments. The full Stage-2 answer to all 45 tasks is in `STAGE2.md`.

**New results proved in Lean** (`RequestProject/CertificationComplexity.lean` and `RequestProject/AdaptiveDRQR.lean`; both build, no `sorry`, standard axioms only):

1. **Exact certification condition.** Your "U < Δ/2" test is exactly right once Δᵢ = |μᵢ − t| for a freely chosen threshold t. It is equivalent to 2(Uᵢ + Uⱼ) < μᵢ − μⱼ for every pair of one selected and one rejected candidate. It is sufficient for any estimates, but necessary only for guaranteed (worst-case) certification.
2. **Bias-floor theorem, both directions.**
   - If μᵢ − μⱼ ≤ 2(bᵢ + bⱼ), a shifted instance with identical biased means reverses the decision. Any procedure, however adaptive and with any number of shots, then errs with probability at least ½ on one of the two.
   - Above that threshold, finite shots suffice.
   - With the same bias bound for every molecule, the threshold is gap > 4·b_min, and the algorithm reaches exactly this region.
3. **Adaptive overhead.** A budget growing by a factor γ per round costs at most B₀ + γ²/(γ−1)·Φ, where Φ is what the candidate actually needs. The factor is at least 4 and equals 4 at γ = 2 (budget doubling).
   - The audit's 16/3 is the γ = 4 case (halving the error bar). It holds only at a fixed level with the halving applied to the shot-noise part.
   - Halving the *total* error bar under bias can ask for a target below the bias floor, which is unreachable (proved).
4. **Three-state output.** Each molecule is labelled CERTIFIED-IN, CERTIFIED-OUT or UNRESOLVED. With probability ≥ 1−δ, no certified label is wrong at any round, for any stopping time or budget cap, and nested intervals are not required. Exact ties stay UNRESOLVED.
5. **Algorithm ingredients.** A per-round certification lemma, a lemma that settled-out molecules never block later certification, running intersection of intervals, and choosing the fidelity level by budget.
6. **Fidelity versus shots.** An exact crossover rule for when more shots beat higher fidelity (continuous shot counts).
7. **Binding energy.** The worst-case error of E_bind = E₁ − E₂ − E₃ is 3ε, and this is attained.

**Partly proved (Lean steps plus a hand argument).**
- *Cost of the actual algorithm with unknown gaps.* Assuming the same fidelity levels for every molecule, each molecule costs at most B₀ + 4Φᵢ with probability ≥ 1−δ. The rejected-candidate side of the per-round lemma and the final assembly are by hand.
- *Oracle comparison.*
  - With one fidelity level, the algorithm costs at most 64 × the oracle plus an initial cost, up to a logarithmic confidence factor.
  - With several levels there is **no** constant-factor bound. I give a counterexample (by hand) where the ratio grows with the number of candidates far from the cut-off.

**NOT ESTABLISHED:**
- a statistical lower bound when every level is biased;
- a multi-level oracle bound;
- molecules with different noise levels;
- correlated evidence (classed as a strong extension, kept out of the main method).

**Literature (retrieved from arXiv and read).** The closest multi-fidelity best-arm papers treat the top fidelity as exact; I checked this in the papers themselves:
- Poiani et al. 2024 (2406.03033);
- Wang et al. 2023 (2306.07761);
- Kandasamy et al. 2016 (1610.09726).

Two further papers are close precedents (read from their abstracts):
- Huang & Izmaylov 2025 applies best-arm elimination to quantum measurement.
- Scavino 2026 (2607.02888) studies decision-aware error mitigation for top-k filtering.

The selection mechanism itself is LUCB / successive elimination. Replacing the quantum estimator with a classical noisy one leaves every result unchanged. A systematic literature search remains P0.

**Designed but not run** (`STAGE2.md`): the final algorithm DRQR-S in pseudocode, baselines B0–B6 including single-fidelity LUCB, regimes A–K, the paired experiment, the signature, gap-sweep, phase-diagram, false-certification, anytime and failure-regime experiments, ablations, statistics, repository layout, claim–evidence matrix, readiness gate, P0/P1/P2, execution order T1–T15, and the five final answers. No numbers were produced; sample sizes are left as formulas for a pilot.

**Strongest honest claim after P0:** an exact feasibility threshold and exact worst-case certification condition for top-k when all levels are biased, plus a δ-correct three-state algorithm that reaches exactly the certifiable instances at most 4× above its own per-molecule requirement. Savings over uniform refinement and single-fidelity LUCB would have to be shown in simulation, with none expected for equal gaps or ties. No quantum advantage can be claimed.

`README.md` and the Properties table are updated.

# Summary of changes for run 05c429a7-d950-4c06-903d-4096fa885793
DRQR is not ready for Q1 submission. It is a correct, machine-checked but mostly elementary mathematical model, with no experiments and no guarantee about the algorithm itself. The full audit is in `Q1_AUDIT.md`, in the 19 sections you asked for, followed by the shortest path to submission.

**What the material contains**
- **No DRQR manuscript.** None of the ten PDFs mentions DRQR or decision relevance. DRQR exists only as `REPORT.md` plus the Lean files, so the abstract and introduction audits apply to the old drafts and to `REPORT.md`.
- **No simulation work of any kind.** There is no code, data, configuration, output or figure script. Simulation work completed: none.
- **The drafts' benchmark numbers** (Spearman 0.72→0.89, "+23.6%") have nothing behind them and cannot be claimed.

**Strongest defensible claim today (theory only).** For top-k selection with independent per-molecule confidence intervals and ties counted as "in":
- you can compute exactly which molecules can still change the decision;
- stopping when none can is wrong with probability at most δ, at any data-dependent stopping time, provided every interval is valid;
- the bias-floored fidelity model gives exact minimal shot counts and the cheapest sufficient level;
- in a model where the true gaps are known, gap-matched allocation costs no more than uniform allocation.

**Most likely rejection reasons**
- **"This is standard adaptive top-k selection with fidelity levels, relabelled as quantum."** The selection step is essentially LUCB, a known top-k method from the bandit literature, and the quantum part is interchangeable with any biased, noisy estimator.
- **No evidence plus elementary theory.** Either alone is survivable; together they are not.

**New results proved in Lean** (`RequestProject/AuditFindings.lean`, 13 results, no `sorry`, standard axioms only). These qualify earlier claims:
1. **Exact ties are never certified.** Two molecules tied exactly at the cutoff stay ambiguous forever with finite-shot intervals, so the exact stopping rule never fires. A tolerance ε > 0 or a budget cap is mandatory.
2. **`canFlip_iff_ambiguous` needs independent intervals.** With joint evidence (e.g. a paired difference where shared bias cancels), a molecule can be ambiguous yet unable to flip the decision, so DRQR over-refines.
3. **Empty interval intersections give contradictory certificates** (a molecule certified both in and out). This must trigger an alarm.
4. **"Settled stays settled" requires intersecting intervals.** Narrower but non-nested intervals can reopen a settled molecule.
5. **Uncertainty is monotone in shots at a fixed level, not in fidelity.** A lower-bias level can give a wider interval at equal shots.
6. **Near-ties have unbounded cost**, and equal gaps give zero saving.
7. **The anytime guarantee was previously proved only for finitely many evaluations.** It is now proved for an unbounded sequence.
8. **ε-stopping's output lies between the exact top-k and the ε-top-k, but its size is uncontrolled.** It can contain all n molecules.
9. **QUBO→Ising coefficients** are now proved correct for the upper-triangular convention too.

**By hand (not machine-checked)**
- A realistic halving schedule costs up to about 16/3 times the known-gap cost. This gives an explicit condition for when DRQR beats uniform allocation.
- Top-k with a cardinality penalty is still just a sort, so QAOA, CVaR, QMA and Grover wording should all be removed.

**What the audit also contains:** the reconstruction table, a result-by-result theory audit, the certification and monotonicity analyses, the resource model, a quantum-necessity verdict (the method is fully classical; only the estimator's error constants are quantum), a two-tier simulation design with regimes A–H including the failure cases, baselines, ablations, statistics plan, figures, tables, a hedged novelty table and reviewer stress test, three-reviewer attack, claim–evidence matrix, formal-verification and reproducibility audits, scorecard, P0–P3 plan, experiment order EXP-00…EXP-13, and the submission checklist.

**Caveats**
- All environment details are marked TBD, sample sizes are left to a pilot power analysis, and no results are filled in.
- The literature entries are well-known works, but their overlap with DRQR is marked NOT VERIFIED and needs a systematic search.
- The two assumptions the guarantee rests on are not formally proved: that each interval stays valid when the next evaluation is chosen from past results, and that the bias bounds are correct.

**Most important missing theorem:** a cost bound for the actual algorithm, with a matching lower bound. **Most important missing experiment:** a paired comparison of DRQR against round-robin uniform refinement and single-fidelity LUCB across controlled gap heterogeneity, including the equal-gap and tie cases.

**Other changes:** I added `module` headers to `DecisionRelevance.lean`, `FidelityLadder.lean` and `Guarantee.lean` (no content changes), linked the new files from `README.md`, and updated the Properties table.

# Summary of changes for run 4a315044-2d4b-4f47-9b60-b7f8dba6af66
I reviewed your drafts, found that their core allocation rule doesn't do what your research question needs, and built a revised model with its key theorems proved in Lean. The full write-up is in `REPORT.md`.

**What the ten PDFs are.** They are four distinct manuscripts: the long Task-Aware Architecture paper, its journal-format and short versions, a "Quantum Machine Intelligence" version, and a separate GAT-PQC property-prediction paper.

**Strengths.** Your framing is right: what matters is a reliable decision and a stable ranking, not exact energies, and quantum resources should be used selectively. The margin theorem (if every error is at most ε and two molecules differ by more than 2ε, their order is kept) is correct, and I proved it is tight.

**Main mathematical problems:**
1. **The escalation rule "σ(x) > τ" can't identify the molecules that matter.** In a three-molecule example, no threshold τ picks out exactly the molecules that can change the decision. The widest-interval molecule is certainly rejected, while two narrow ones decide the outcome.
2. **The "optimal threshold" proposition is not a theorem.** It restates a definition, and it would only reduce to a σ threshold if the benefit depended on σ alone, which item 1 rules out.
3. **"Bayesian updating always reduces uncertainty" is false.** In an example, one observation raises the variance from 0.09 to 0.25. Only the *expected* posterior variance is guaranteed not to increase.
4. **The rank-inversion bound exp(−Δ²/4σ²) needs a stronger assumption.** It fails under your stated "zero mean, variance σ²" assumption (counterexample: 0.009925 > e^{−20.25}). It needs sub-Gaussian errors.
5. **Figure 4 contradicts the theorem it illustrates.** The gap there is exactly 2ε, so a tie is possible.
6. **The QUBO→Ising map reuses the wrong coefficients** and can reverse the optimum. I derived and proved the correct coefficients.
7. **Other issues, argued in prose (not formalized):**
   - Bias floors are ignored: more shots cannot remove systematic error.
   - The binding-energy error should be 3ε, not ε, because three energies are combined.
   - Plain top-k selection is a sort and doesn't need QAOA.
   - CVaR-QAOA is misread as detecting tail risk.
   - The QMA argument is reversed: hardness applies to quantum computers too, and the correct condition is QMA ⊆ BPP, not BPP = BQP.
   - Assorted Hilbert-space, qubit-count and notation slips, and several errors in the GAT-PQC paper.
8. **Presentation and integrity.** The benchmark numbers have no experiment behind them and disagree between drafts (0.89 vs 0.86 vs 0.88). There are duplicated and empty sections, placeholders, and references that need checking. Remove any number you cannot reproduce.

**Novelty.** As written, it is weak: standard components assembled into a system diagram. The research question itself is good.

**Revised method: Decision-Relevant Quantum Refinement (DRQR).** Your research question is unchanged; quantum effort is allocated to the *decision*, not to molecules or to uncertainty. Each result below is proved in Lean:
- **Which molecules to refine (`canFlip_iff_ambiguous`).** A molecule can flip the top-k decision exactly when it is "ambiguous" given current evidence. Computing this set is cheap.
- **When to stop (`decision_certified`).** Once nothing is ambiguous, the decision is certified, so quantum work can stop.
- **Settled stays settled (`ambiguous_mono`).** A molecule taken off the queue never needs revisiting.
- **Precision is per molecule (`no_ambiguous_of_gap`).** Each molecule only needs precision matching its own distance to the selection boundary.
- **Fidelity levels with bias floors:**
  - `level_cannot_resolve`: a level with bias b can never resolve a gap of 2b or less, however many shots it gets.
  - `resolves_iff_minShots`: the exact minimal shot count.
  - `cheapest_level_optimal`: the cheapest sufficient level is optimal, which formalises "only the necessary level".
  - `adaptive_le_uniform`: gap-matched allocation never costs more than uniform allocation.
- **Error guarantee (`false_certification_le`, `anytime_budget_le`).** The chance of stopping with a wrong certified selection is at most δ, even when the number of quantum calls isn't fixed in advance.

`REPORT.md` also gives the algorithm, a novelty statement, the modelling assumptions you must state, and an evaluation protocol to replace the unsupported table. Three caveats:
- The theorems assume each confidence interval is valid, meaning calibrated bias bounds and sub-Gaussian shot noise. That assumption is not itself formally proved.
- Novelty relative to the bandit and multi-fidelity literature should be confirmed by a literature search.
- The algorithm's termination and the cost overhead of its gap-estimation step are not analysed.

**Lean files** (all build with no `sorry` and only standard axioms), in `RequestProject/`:
- `DecisionRelevance.lean`
- `FidelityLadder.lean`
- `Guarantee.lean`
- `DraftCorrections.lean`: items 1 and 3–6 above