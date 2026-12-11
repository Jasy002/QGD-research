# QGD-Δ — Final traceability repair report

Scope: documentation and manuscript consistency only. No experiment was run. No model was retrained. No seed,
hyper-parameter, scientific code, result file, table file, figure file or reported number was changed. No literature was
searched and no Lean file was created or changed. The only computations were read-backs of stored files: string and
field look-ups in the stored JSON/CSV/log files, and a token comparison of the manuscript before and after the edits.

Correction log entries are numbered R-1 … R-7. Paths are relative to the project root.

---

## 1. C-1 correction — isomer definition (R-1)

**What the code does.**
* `analysis/E0/scripts/prep_qm9.py:54` stores `can = Chem.MolToSmiles(m)`, where `m = Chem.MolFromSmiles(smiles)` is
  parsed from the input `smiles` column. `MolToSmiles` runs with RDKit's default settings, so the output is an
  isomeric canonical SMILES string that keeps stereochemical marks.
* `analysis/S1/scripts/s1_qm9.py:79` selects the isomer candidates of an anchor `a` within its formula group `S` as
  `iso = S[can[S] != can[a]]`. This is exact string inequality of those SMILES.
* Recorded in the earlier audit: 103,696 of the 133,055 `can` strings contain stereo marks.

**Supported description.** Isomers are molecules with the same formula and different RDKit canonical isomeric SMILES
strings. The comparison is stereo-aware: two molecules whose strings differ only in stereochemical marks count as
different isomers. Nothing broader is supported, for example any statement about how many stereoisomer pairs occur in
the test set.

| Item | Before | After |
|---|---|---|
| Manuscript §3.1 | "Isomers are molecules with the same formula and different RDKit canonical SMILES (stereo-agnostic)." | "Isomers are molecules with the same formula and different RDKit canonical SMILES strings. These strings are written by RDKit with its default settings (isomeric SMILES), which keep the stereochemical marks of the input SMILES, so the comparison is stereo-aware: two molecules whose SMILES differ only in stereochemical marks are treated as different isomers." |

Files: `QGD_Delta_Manuscript/01_FINAL_MANUSCRIPT.md`, `QGD_Delta_Manuscript/source/manuscript_template.md`,
`QGD_Delta_Manuscript/02_FINAL_MANUSCRIPT.docx` (same text replaced in `word/document.xml`; the XML was checked to be
well-formed), and `QGD_Delta_Reproducibility/docs/CODE_AUDIT.md` (items B and B-detail, which repeated
"stereo-agnostic"). The code was not changed.

## 2. C-2 correction — finite-shot calibration features (R-2)

**What the code does.** The relevant code is `analysis/STAGE2/scripts/s2_common.py::needed_sets`,
`s2_run.py::blocks_for` / `run_one`, and `s2_shots_fs1.py`.
* The KRR model is fitted on `rows = POS2[sub]`, which are the exact-feature rows of the 8,000-molecule training
  subsample.
* `blocks_for` appends deployment copies of every edge molecule (TRAIN-edge ∪ CAL-edge ∪ TEST-edge), with the QGD block
  replaced by the shot features of one realisation.
* The cross-fitted TRAIN-edge residuals (scale model) and the CAL-edge and TEST-edge predictions all use these
  deployment rows.
* So only model training uses exact features, and calibration and deployment both use sampled features. Stage-2
  protocol §10 says the same.

| Item | Before | After |
|---|---|---|
| Manuscript §3.15 (after the setup list) | "In setups B and C calibration uses exact features while deployment uses sampled ones, so the exchangeability assumption behind the guarantee does not hold." | "In setups B and C only model training uses exact features: the kernel model is fitted on exact features of the 8,000 training molecules. Every certification-edge molecule receives shot-estimated features of the same realisation — TRAIN-edge molecules for the cross-fitted scale model, CAL-edge molecules for calibration and TEST-edge molecules for deployment — so calibration and deployment both use sampled features." Followed by a bracketed author-decision note (see S-1 below). |

The definitions of setups A, B and C (bullets in §3.15), all finite-shot experiments and all finite-shot numbers are
unchanged. The three setups are still reported separately.

**STOP item S-1 (reported, not resolved).** The old sentence ended "…, so the exchangeability assumption behind the
guarantee does not hold". The reason it gave (calibration on exact features) does not describe the code. Correcting the
description therefore removes the stated basis of a scientific conclusion. Deciding whether exchangeability holds in
setups B and C is a scientific judgement, not a wording fix, so I did not replace the conclusion with a new claim.
Instead:
* the manuscript carries an explicit note at that place: "[Author decision pending (correction C-2): … whether the
  assumption holds in setups B and C has not been re-assessed …]";
* the consequence column of `06_FINAL_LIMITATIONS.md` L16 (and `source/limitations_template.md`) now says the question
  is open, instead of asserting that exchangeability does not hold.

For the authors, these stored values were read back but not interpreted: setup C mean graph coverage is 0.951 / 0.954
(QGD-Δ, validation-loss / decision-aligned) and 0.960 / 0.951 (C11 ⊕ Q), from
`QGD_Delta_Reproducibility/results/stage2/stage2_supplementary.json → FS2.*.coverage_mean`.
`QGD_Delta_Reproducibility/docs/REVIEWER_ATTACK.md` row 7 still says "setup B's broken exchangeability explained"; it
was left unedited pending the same decision.

## 3. Experiment-registry updates (R-3)

These entries register analyses that were already run and recorded. Each cites only an existing protocol section,
original script, recorded output and package output.

| File | Change |
|---|---|
| `QGD_Delta_Reproducibility/config/experiment_registry.yaml` | New entries **E14_finite_shot_setup_C** (Stage-2 FS2, protocol §10), **E15_stage2_instability_diagnostics** (protocol §8; D1–D3, H6), **E16_stage2_low_data** (protocol §7.7), **E17_stage2_molecular_strata** (protocol §7.8). E9 (setup B) gained a note on which features are exact. The `do_not_pool_with` fields of E8/E9 now include E14. The new entries were checked to parse with a YAML parser. |
| `QGD_Delta_Reproducibility/config/seeds.yaml` | Added `finite_shot.setup_C_stage2_draw_models_deployed_on_shots` (`default_rng([20261001, 3, 1000, 1000 + j, molecule_index])`), `stage2_lowdata_subsets` (`default_rng([20261001, 2, j])`, `s2_common.lowdata_subset`) and `stage2_calibration_bootstrap` (`default_rng([20261001, 4, j])`, 500 resamples, `s2_analysis.py`). These seeds were already used by the original code; none was changed. The file still parses (it is loaded by `src/utilities.py`; the loaded dictionary is not otherwise used). |
| `QGD_Delta_Reproducibility/docs/EXPERIMENT_REGISTRY.md` | Rows E14–E17, with key numbers copied from the stored records, plus a note on exact vs sampled features in setups B and C. |
| `QGD_Delta_Reproducibility/docs/FINITE_SHOT_REGISTRY.md` | The rule now covers setups A, B and C. Setup B gained a "Features used where" row. New "Setup C" section: question, script, recorded output, package output, seeds, 11.6 ± 5.0 / 19.6 ± 9.7 and the C11 ⊕ Q values, all copied from `stage2_supplementary.json → FS2`. |

## 4. X1/X2 provenance status (R-4)

**X1 and X2 can be traced to existing stored evidence. Status: STORED-RESULT PROVENANCE**, documented in
`QGD_Delta_Traceability/DATA_PROVENANCE.md` §6. No reproduction procedure was invented and no package script was added.

* Producing script: `analysis/QML/scripts/qml_external.py`. Its docstring reads
  `python3 scripts/qml_external.py -> results/qml_external.json`, and line 191 calls `json.dump`.
* Stored result: `analysis/QML/results/qml_external.json → sets.{X1A,X2ALL}.<model>.GM`.
* The same run's log, `analysis/QML/results/rest_run.log` lines 40–41, prints identical (certified, wrong, coverage)
  tuples for all six models on X1 and X2.
* B0 is also recorded independently by the classical S2 stage:
  * `analysis/S2/results/s2_final.json → external_methods`: X1 4/0 with coverage 38/40, 40 graphs, 79 pairs; X2 180/2,
    946 pairs, 1 graph;
  * per-edge files `s2_x1_edges.csv` and `s2_x2_edges.csv`: same counts.
* `qml_external.json` itself also stores X1's 40 graphs / 79 pairs (`n_test_graphs`, `n_test_edges`).

All certificate counts, incorrect counts and coverages for X1 and X2 agree across these stored records. No package
script regenerates or re-checks them, and this is now stated in the manuscript (§10), the package README (§6) and
`05_FINAL_REPRODUCIBILITY_SUMMARY.md`.

**STOP item C-3 (found while tracing X1; reported, not resolved).** The manuscript (§7.2, Table 6 panel B) and registry
E11 describe X1 as having "8–14 heavy atoms". The existing evidence contradicts this:
* the stored X1 molecule file `analysis/S2/data/x1_molecules.csv` (191 molecules, columns `heavy` and `nheavy_pub`)
  has only molecules with 10–14 heavy atoms;
* the X1A edge file gives 10–14;
* the `qml_external.py` docstring says "X1: PDS 10-14 heavy atoms".

The printed 8–14 equals `qml_external.json → qubits_x`, which the script computes over X1 ∪ X2 (lines 102, 107, 167).
The 8 comes from X2 (C8H8). The repair instructions forbid changing reported numbers, and the value is also hand-typed
in `QGD_Delta_Reproducibility/scripts/generate_tables.py:157` (code) and the generated Table 6. So it was not changed and
is reported here for an author decision. It is descriptive only: no certificate count, coverage, confidence interval or
p-value is affected. The earlier traceability files had marked it as matching; that finding was corrected in
`PAPER_TO_CODE_TRACEABILITY.md` (R08), `TABLE_TRACEABILITY.md` (Table 6), `DATA_PROVENANCE.md` §6.1 and
`TRACEABILITY_CONFLICTS.md` (C-3).

## 5. README corrections (R-5)

`QGD_Delta_Reproducibility/README.md`. Every section number was checked against the headings of
`QGD_Delta_Manuscript/01_FINAL_MANUSCRIPT.md`, and every script and figure name against `scripts/` and `figures/`.

| Step | Before | After |
|---|---|---|
| 1 `reproduce_main_result.py` | §7.1, §7.2, §7.6 | §4.1, §4.2, §4.3, §7.1 |
| 2 `reproduce_controls.py` | §7.2, §7.5 | §4.2, §4.3, §4.4, §5 (Stage-1 redraws), §7.2 |
| 3 `reproduce_stage2.py` | §7.3 | §5 |
| 4 `reproduce_finite_shot.py` | Table 5; Fig. 5; §7.4 | Table 5 (setups A and B); §3.15, §6 (Figure 5 of the final manuscript: step 13) |
| 5 `exact_signflip_check.py` | §6.10 | §3.14, §4.1 |
| 6 `trace_xtb_level_check.py` | §6.3 | §3.4 |
| 8 `generate_figures.py` | `fig1…fig5`, "Figures 1–5" | `fig1…fig4`, `fig5_finite_shot`: Figures 1–4. `fig5_finite_shot` (two panels) is not used in the final manuscript, whose Figure 5 comes from step 13 |
| 12 `extract_stage2_supplementary.py` | "final manuscript §5–§7" | §5 and Table 4b; §6 and Table 5c; §7.3 and Tables 6c, 6d |
| 13 `generate_manuscript_supplement.py` | "Figure 5 of the final manuscript" | Figure 5 (`fig5_finite_shot_three_setups`, setups A, B and C) |
| Header | link `../QGD_Delta_Final/03_FINAL_ABSTRACT.md` | `../QGD_Delta_Manuscript/03_FINAL_ABSTRACT.md`. Added a line stating that the numbers refer to `01_FINAL_MANUSCRIPT.md` |
| Layout | "Figures 1–5 … generated" | adds "(Figure 5 = fig5_finite_shot_three_setups, step 13)" |

## 6. Regeneration-language correction (R-6)

The proposed wording does describe the package accurately: most values are re-derived by package scripts, and four
reported values are read from stored result files. It was used together with an explicit list of the four values.

| Location | Before | After |
|---|---|---|
| Manuscript §10 | "The accompanying package … regenerates every number, table and figure from the stored data and the original analysis code, … and checks each value against the frozen record." | "… reproduces or verifies the reported numerical results from the provided scripts and stored result artifacts. Most values are re-derived by package scripts …; four reported values (the descriptive exact binomial p of §3.14, the Weisfeiler–Lehman re-split means of §4.3 and the external-set results X1 and X2 of §7.2) are read from stored result files and are not regenerated by a package script. … checks the re-derived values against the frozen record." |
| Manuscript §1, contribution 4 | "regenerates every reported number, table and figure" | "reproduces or verifies the reported numerical results, tables and figures from the provided scripts and stored result artifacts" |
| Package README, opening paragraphs | "Reproduces every number, table and figure"; "re-derives every reported statistic … checks each value" | "Reproduces or verifies the reported numerical results … from the provided scripts and stored result artifacts"; four stored values named in a new §6 bullet |
| `05_FINAL_REPRODUCIBILITY_SUMMARY.md` §1 and the matching prose string in `scripts/build_manuscript_package.py` | "Every number in the manuscript is recomputed …" | "The reported numbers are recomputed … except four reported values that are read from stored result files …" |
| `docs/CODE_AUDIT.md` V1 | "Every manuscript number is regenerated and checked" | "… re-derived and checked …, except four reported values that are read from stored result files" |

Applied to the manuscript `.md`, its template and the `.docx`. The edit in `build_manuscript_package.py` changes only a
prose string inside the document template; the script was checked to parse. This keeps a future rebuild of
`05_FINAL_REPRODUCIBILITY_SUMMARY.md` consistent with the corrected text.

## 7. Files changed (R-7)

Manuscript package:
* `QGD_Delta_Manuscript/01_FINAL_MANUSCRIPT.md`: §1 contribution 4, §3.1, §3.15, §10.
* `QGD_Delta_Manuscript/02_FINAL_MANUSCRIPT.docx`: same four text replacements.
* `QGD_Delta_Manuscript/source/manuscript_template.md`: same four text replacements.
* `QGD_Delta_Manuscript/06_FINAL_LIMITATIONS.md` and `source/limitations_template.md`: L16 consequence (S-1).
* `QGD_Delta_Manuscript/05_FINAL_REPRODUCIBILITY_SUMMARY.md`: §1 sentence.
* `QGD_Delta_Manuscript/README.md`: blocker 6 (S-1, C-3).

Reproducibility package (documentation and registries only):
* `QGD_Delta_Reproducibility/README.md`
* `QGD_Delta_Reproducibility/config/experiment_registry.yaml`
* `QGD_Delta_Reproducibility/config/seeds.yaml`
* `QGD_Delta_Reproducibility/docs/EXPERIMENT_REGISTRY.md`
* `QGD_Delta_Reproducibility/docs/FINITE_SHOT_REGISTRY.md`
* `QGD_Delta_Reproducibility/docs/CODE_AUDIT.md`
* `QGD_Delta_Reproducibility/scripts/build_manuscript_package.py`: one prose string of the generated document; no
  logic changed.

Traceability package:
* `QGD_Delta_Traceability/PAPER_TO_CODE_TRACEABILITY.md`
* `QGD_Delta_Traceability/METHOD_TO_CODE_MAP.md`
* `QGD_Delta_Traceability/FINITE_SHOT_TRACEABILITY.md`
* `QGD_Delta_Traceability/STAGE2_TRACEABILITY.md`
* `QGD_Delta_Traceability/DATA_PROVENANCE.md`
* `QGD_Delta_Traceability/TRACEABILITY_CONFLICTS.md`
* `QGD_Delta_Traceability/TRACEABILITY_SUMMARY.md`
* For consistent status counts: `QGD_Delta_Traceability/REPRODUCTION_MAP.md`, `TABLE_TRACEABILITY.md` and
  `CLAIM_STRENGTH_AUDIT.md`.

New: `FINAL_TRACEABILITY_REPAIR_REPORT.md` (this file).

## 8. Confirmation that no scientific code or results changed

* `git diff` against the starting commit shows **no change** under `analysis/`, `QGD_Delta_Reproducibility/src/`,
  `QGD_Delta_Reproducibility/results/`, `QGD_Delta_Reproducibility/tables/`, `QGD_Delta_Reproducibility/figures/`,
  `QGD_Delta_Reproducibility/data/` or the Lean project.
* The only script touched is `build_manuscript_package.py`, and only in one prose string.
* No seed value or hyper-parameter was changed. Three seed descriptions already used by the original code were added
  to the descriptive `seeds.yaml`.
* Number-token comparison of the manuscript before and after the edits: **no number was removed or changed**. The
  added tokens are section references (3.14, 4.3, 7.2), the labels X1/X2 and C-2, and the existing value 8,000.
* The following are untouched: 287/2, 352/0, +65 [39, 92], all confidence intervals and p-values, the mean-field, WL,
  fingerprint and gradient-boosting results, the Stage-2 results, the finite-shot results of setups A, B and C, and the
  B3LYP/TZP result.
* The X1 range "8–14" was deliberately left as printed (C-3).

## 9. Remaining documentation gaps

Two STOP items need an author decision:
1. **S-1:** whether the exchangeability assumption holds in finite-shot setups B and C. The manuscript marks the
   sentence as pending.
2. **C-3:** X1 is described as "8–14 heavy atoms", but the stored X1 molecules have 10–14 heavy atoms. This appears in
   §7.2, Table 6 (typed in `generate_tables.py:157`) and registry E11.

Documentation gaps not addressed by this repair (outside the listed items):
* **G-01:** the GFN2-xTB level check is a post-hoc re-derivation.
* **G-04:** the §4.4 cross-reference to Table 6 panel B / S3.
* **G-08:** hand-typed values in the table and figure generators, whose docstrings claim otherwise.
* **G-10:** the `src/finite_shot.py` and `reproduce_finite_shot.py` docstrings still describe two setups and rounded
  values (code docstrings, not edited).
* **G-11:** the configuration files are descriptive mirrors of code constants.
* **G-13:** the Supplementary Information is only an outline.
* **G-15:** protocol timestamps cannot be verified.
* **G-17:** the raw downloads are not stored.
* **Stored-result provenance, no package re-check:** F12, the K09 WL row, X1 and X2 (G-02, G-05, G-06). They are now
  documented and disclosed.
* **New G-19:** the pre-existing E10 `status:` line in `experiment_registry.yaml` contains an unquoted ': ', so a strict
  YAML parser rejects the file. No code reads it, and it was not changed.
* **New G-20:** superseded documents (`QGD_Delta_Final/`, `docs/REVIEWER_ATTACK.md`) keep the pre-repair wording and old
  section numbers.
* **Narrative discrepancies:** N-1 (rounded values in `analysis/STAGE2/STAGE2_RESULTS.md`) and N-2 (title "Ordering"
  vs "Ranking").
* **References:** Holm (1979) is not bibliographically verifiable.
* **Rebuild not run:** the manuscript package was edited in place (the `.md`, its templates and the `.docx`). The
  build and consistency-audit scripts were not re-run because that would rewrite result/provenance files. The
  corrected sentences add no new numbers.

---

## 10. Second repair — the two STOP items and four small gaps

Sections 1–9 describe the first repair as it was delivered. This section records the follow-up that resolved what the
first repair left open. Again no experiment was run, no model was retrained, and no seed, hyper-parameter, analysis
code or stored result file under `results/` or `analysis/` was changed.

### 10.1 S-1 — exchangeability in finite-shot setups B and C (RESOLVED)

**Assessment from the code.** The split-conformal guarantee of §3.11 needs (i) g, ĉ and θ̂ to depend only on TRAIN
data and (ii) the CAL graphs and a new TEST graph to be exchangeable. In setups B and C:

* g is fitted on exact features of the 8,000 TRAIN molecules; ĉ comes from TRAIN; θ̂ is fitted on cross-fitted TRAIN-edge
  residuals computed from the TRAIN-edge molecules' shot features (`s2_shots_fs1.py`, `s2_run.run_one`). Condition (i)
  holds.
* Every edge molecule's shot features are drawn from its own stream `default_rng([20261001, 3, S, r, molecule_index])`
  (`s2_common.shot_rng`, called by `s2_run._shot_feat`), with the same S and the same sampler for every partition. The
  sampling noise is therefore generated identically and independently for CAL and TEST molecules, and since the split
  is at formula level no molecule's noise is shared across partitions.
* CAL and TEST graphs come from the same seeded formula-level split as in the noiseless evaluation.

So calibration and deployment are treated identically, and condition (ii) holds under the same conditions as in the
noiseless evaluation. The mismatch between exact training features and sampled features is a shift between TRAIN and
CAL ∪ TEST. The guarantee allows such a shift because it holds for any Δ-model g. The shift costs certificates, not
validity. The guarantee bounds the probability that a TEST graph contains an incorrect certificate (≤ 7/144). It does
not bound the fraction of certificates that are incorrect, so the 15.1% (setup B) and 12.2–30.2% (setup C)
incorrect-certificate rates do not contradict it. The stored coverages agree with the nominal 137/144 ≈ 0.951:
setup B 0.946 at 1,000 shots and 0.967 at 10,000 shots (`results/finite_shot/finite_shot_setupB.json →
by_shots.*.mean_graph_coverage`); setup C 0.951 / 0.954 (QGD-Δ) and 0.960 / 0.951 (C11 ⊕ Q) (Table 5c).

**Changes.**
* Manuscript §3.15 (`.md`, template, `.docx`): the bracketed "Author decision pending" note was replaced by the
  assessment above, in five sentences.
* Table 5 notes: one sentence giving the setup-B mean graph coverage. It is generated from `finite_shot_setupB.json` by
  `generate_tables.py` (new f-string), so the two new numbers are traceable through the table pipeline. Changed in the
  generator, `tables/table5_finite_shot.md`, the manuscript `.md` and the `.docx`.
* `06_FINAL_LIMITATIONS.md` L16 and its template: the "open author decision" consequence was replaced by the assessment.
* `QGD_Delta_Manuscript/README.md` item 6 and `docs/REVIEWER_ATTACK.md` row 7 were updated.

### 10.2 C-3 — X1 heavy-atom range (RESOLVED)

The printed "8–14 heavy atoms" for X1 is now "10–14 heavy atoms", as in the stored X1 molecule file (191 molecules,
10–14 heavy atoms; re-read in this repair), the X1A edge file and the `qml_external.py` docstring. Changed in §7.2 and the
Table 6 panel-B row of the manuscript (`.md`, template, `.docx`), in `generate_tables.py:157`, in
`tables/table6_robustness_secondary.md` and `tables/table6b_robustness.csv`, and in registry E11. The 40 graphs, 79 pairs
and every X1 result are unchanged.

### 10.3 Small gaps closed

* **G-19:** the E10 `status:` value in `config/experiment_registry.yaml` is now quoted. The file parses with PyYAML
  (17 experiments), and so does `config/seeds.yaml`.
* **G-20:** every Markdown file in `QGD_Delta_Final/` and `docs/REVIEWER_ATTACK.md` now begins with a SUPERSEDED notice
  pointing to `QGD_Delta_Manuscript/`. The old text itself is kept as a historical record.
* **G-10:** the docstrings of `src/finite_shot.py` and `scripts/reproduce_finite_shot.py` now say that they cover setups
  A and B, point to `extract_stage2_supplementary.py` for setup C, and give the raw-count values 19.15 ± 7.8 and 58/383
  (15.1%). Only docstrings changed.

### 10.4 Checks run

* `scripts/generate_tables.py` was run on a copy of the package in a scratch directory, not in the project tree. Every
  generated table file is byte-identical to the stored file, except `table6_robustness_secondary.md`, where the only
  difference was column padding on the corrected X1 row. The stored file was replaced by the generated one, and the
  manuscript's embedded Table 6 row was updated to match it byte for byte.
* `scripts/manuscript_consistency_audit.py` was run on a scratch copy: **73 / 73 checks pass**. These include "no
  untraceable number in the manuscript text", byte-identity of the embedded tables, setup separation and the
  docx-content checks. The unmodified package gives the same 73 / 73. The audit was not run in the project tree because
  it rewrites `results/provenance/manuscript_consistency_audit.*`, and those stored files were left unchanged.
* Numbers added to the manuscript: 10 (the X1 range, replacing 8), and 0.946, 0.967, 0.951–0.960 and 137/144 ≈ 0.951,
  all already present in the stored results or in §3.11. No number was removed except the incorrect 8 of "8–14".

### 10.5 Not changed

Historical analysis-stage records under `analysis/` still say "8–14 on X1" in a few places: `QML_REPORT.md`,
`QML_CLAIM_LEDGER.md` L20, the label of `check_ledger.py`'s qubit check, and the Stage-1 audit notes. In those places
8–14 is the stored qubit range `qubits_x` over X1 ∪ X2. They are frozen run records and were left as they are. N-1 and
N-2 are also unchanged.

---

## TRACEABILITY STATUS

**TRACEABILITY COMPLETE WITH DOCUMENTATION GAPS** (after the second repair, §10)

* C-1, C-2 and C-3 are corrected, so no printed value or methods statement disagrees with the code or the stored
  evidence.
* S-1 is resolved by a statement that follows from the code and the stored coverages.
* All reported analyses are registered, and the registry parses.
* Remaining items are documentation gaps only:
  * stored-result provenance without a package re-check (F12, K09 WL row, X1, X2);
  * G-01, G-04, G-08, G-11, G-13, G-15, G-17;
  * N-1 and N-2;
  * Holm (1979) is not bibliographically verifiable.

*Status after the first repair (superseded): TRACEABILITY INCOMPLETE, pending S-1 and C-3.*
