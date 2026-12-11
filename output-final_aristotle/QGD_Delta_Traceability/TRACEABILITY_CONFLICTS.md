# QGD-Δ — Traceability conflicts and gaps

> Documentation / provenance audit only. Every value in this file was read from committed evidence files;
> no experiment, model fit, feature computation or statistical test was run, and no manuscript, code,
> configuration or result file was modified.

This file lists every conflict and every weaker link found by the traceability audit, and their status after the
documentation-only traceability repair (`../FINAL_TRACEABILITY_REPAIR_REPORT.md`). The repair changed manuscript wording,
registries and documentation only; no scientific code, seed, hyper-parameter, result file or reported number was changed.
The two items that the first repair left open for an author decision (S-1, C-3) were resolved in a second repair (see
`../FINAL_TRACEABILITY_REPAIR_REPORT.md` §10).

Status vocabulary: **CONFLICT** — two committed sources (manuscript text, code, result file) disagree;
**PARTIALLY TRACEABLE** — the value or statement is supported, but one link of the chain is weaker or missing.
**RESOLVED** — repaired in the documentation-only traceability repair or the second repair; **OPEN** — not addressed.
No item is NOT TRACEABLE.

## 1. Value-provenance conflicts

The original audit found none. The traceability repair found one, while tracing the external-set values X1/X2:

### C-3 — reported descriptive value vs stored evidence — RESOLVED (second repair)

* Where: Manuscript §7.2 and Table 6 panel B ("External X1 (40 graphs, 79 pairs, 8–14 heavy atoms)"; the Table 6 text is
  typed in `QGD_Delta_Reproducibility/scripts/generate_tables.py:157`); `config/experiment_registry.yaml` E11
  ("8-14 heavy atoms").
* Finding: The stored X1 molecule file `analysis/S2/data/x1_molecules.csv` (191 molecules; columns `heavy` and
  `nheavy_pub`) contains only molecules with 10–14 heavy atoms (80 / 43 / 31 / 24 / 13 with 10 / 11 / 12 / 13 / 14). The X1A
  edge file `analysis/S2/results/s2_x1_edges.csv` gives 10–14, and the docstring of `analysis/QML/scripts/qml_external.py`
  says "X1: PDS 10-14 heavy atoms". The printed range 8–14 equals `qml_external.json → qubits_x {min 8, max 14}`, which
  `qml_external.py` (lines 102, 107, 167) computes over all external molecules X1 ∪ X2; 8 comes from X2 (C8H8).
* Effect: descriptive only. No certificate count, coverage, CI or p-value changes; §3.5 ("up to 14 for the external set
  X1") is supported.
* Resolution (second repair): X1 is now described as "10–14 heavy atoms", matching the stored X1 molecule file, in §7.2
  and Table 6 panel B of the manuscript (`.md`, template, `.docx`), in `generate_tables.py:157`, in the generated
  `tables/table6_robustness_secondary.md` / `table6b_robustness.csv` (the Table 6 Markdown file was regenerated with
  `generate_tables.py`; every other table file came out byte-identical) and in registry E11. 40 graphs / 79 pairs and
  all X1 results are unchanged.

## 2. Text-versus-code conflicts (RESOLVED in the repair)

### C-1 — methods text vs code — RESOLVED

* Where: Manuscript §3.1 (isomer definition) vs `analysis/E0/scripts/prep_qm9.py:54` / `analysis/S1/scripts/s1_qm9.py:79`.
* Former finding: the manuscript said 'different RDKit canonical SMILES (stereo-agnostic)'; the code compares the `can`
  strings written by `Chem.MolToSmiles(m)` with RDKit defaults (isomeric SMILES; 103,696 of 133,055 strings carry stereo
  marks), so the comparison is stereo-aware.
* Repair: §3.1 (and `source/manuscript_template.md`, `02_FINAL_MANUSCRIPT.docx`, `QGD_Delta_Reproducibility/docs/CODE_AUDIT.md`)
  now reads: "Isomers are molecules with the same formula and different RDKit canonical SMILES strings. These strings are
  written by RDKit with its default settings (isomeric SMILES), which keep the stereochemical marks of the input SMILES,
  so the comparison is stereo-aware: two molecules whose SMILES differ only in stereochemical marks are treated as
  different isomers." This is exactly what `S[can[S] != can[a]]` does; nothing broader is claimed. Code unchanged.
* Effect on reported values: none (no number depends on the wording).

### C-2 — methods text vs code — RESOLVED (description); interpretation escalated as S-1

* Where: Manuscript §3.15 (finite-shot setups B and C) vs `analysis/STAGE2/scripts/s2_common.py` (`needed_sets`),
  `s2_run.py` (`blocks_for`, `run_one`), `s2_shots_fs1.py`.
* Former finding: the manuscript said 'In setups B and C calibration uses exact features while deployment uses sampled
  ones'; in the code every edge molecule (TRAIN-edge cross-fits, CAL edges, TEST edges) receives shot features of the
  same realisation, and only KRR training on the 8,000-molecule subsample uses exact features.
* Repair: §3.15 now reads: "In setups B and C only model training uses exact features: the kernel model is fitted on
  exact features of the 8,000 training molecules. Every certification-edge molecule receives shot-estimated features of
  the same realisation — TRAIN-edge molecules for the cross-fitted scale model, CAL-edge molecules for calibration and
  TEST-edge molecules for deployment — so calibration and deployment both use sampled features." Setups A, B and C
  remain separately defined. Code and finite-shot results unchanged.

### S-1 — interpretation that depended on the incorrect C-2 description — RESOLVED (second repair)

* The former §3.15 sentence continued "…, so the exchangeability assumption behind the guarantee does not hold." The
  stated reason (calibration on exact features) does not describe the code. Whether the exchangeability assumption holds
  in setups B and C is a scientific judgement, so the repair did **not** replace the sentence with a new claim. The
  manuscript now carries an explicit bracketed author-decision note at that place, and `06_FINAL_LIMITATIONS.md` L16
  (and its template) states that the question is open.
* Stored evidence relevant to the decision (read back, not interpreted): mean graph coverage of setup C is 0.951 / 0.954
  (QGD-Δ, validation-loss / decision-aligned) and 0.960 / 0.951 (C11 ⊕ Q) (`stage2_supplementary.json → FS2.*.coverage_mean`).
* Resolution (second repair): re-assessed against the code. The kernel model, ĉ and θ̂ depend only on TRAIN data (θ̂ on
  the shot features of TRAIN-edge molecules); every CAL and TEST edge molecule gets shot features from its own seeded
  stream `default_rng([20261001, 3, S, r, molecule_index])` (`s2_run._shot_feat`, `s2_common.shot_rng`), so the sampling
  noise is generated identically and independently in CAL and TEST; and CAL/TEST come from the same formula-level split.
  Calibration and deployment are therefore treated identically, and the exchangeability assumption holds under the same
  conditions as in the noiseless evaluation. The exact-vs-sampled mismatch is a TRAIN vs CAL ∪ TEST shift, which the
  guarantee allows (it holds for any Δ-model g). The guarantee bounds the probability that a TEST graph contains an
  incorrect certificate, not the fraction of incorrect certificates, so the 15.1% / 12.2–30.2% incorrect-certificate rates
  do not contradict it. Stored coverages agree: setup B 0.946 (1,000 shots) and 0.967 (10,000 shots)
  (`results/finite_shot/finite_shot_setupB.json → by_shots.*.mean_graph_coverage`), setup C 0.951–0.960, nominal
  137/144 ≈ 0.951. The pending note in §3.15 was replaced by this assessment; L16, the manuscript README and
  `docs/REVIEWER_ATTACK.md` row 7 were updated; the two setup-B coverages were added to the Table 5 notes, generated from
  `finite_shot_setupB.json` by `generate_tables.py` (regeneration checked byte-identical).

## 3. Narrative-file discrepancies

### N-1 — PARTIALLY TRACEABLE

* Where: `analysis/STAGE2/STAGE2_RESULTS.md` (historical narrative file)
* Finding: States setup B (1,000 shots) as '19.1 ± 7.8' and '15.2 %' incorrect. The raw record gives 383/20 = 19.15 and 58/383 = 15.1 %. The manuscript prints the raw-count values. Disclosed in `04_FINAL_CLAIM_EVIDENCE_MAP.md` §3.
* Needed: None for the manuscript; the narrative file is historical and was not edited.

### N-2 — PARTIALLY TRACEABLE

* Where: Title wording: manuscript vs stored historical abstract draft
* Finding: The manuscript title says 'Ordering'; the closest stored historical abstract draft (`QGD_Delta_Manuscript/03_FINAL_ABSTRACT.md`) says 'Ranking'. The submitted title/abstract is not stored in the project, so which wording was submitted cannot be traced.
* Needed: Authors to supply the submitted title/abstract.

## 4. Documentation gaps (weaker links)

| ID | Status (original audit) | Severity | Location | Finding | Affected items | Needed | Status after repair |
|---|---|---|---|---|---|---|---|
| G-01 | PARTIALLY TRACEABLE | MINOR | §3.4; `scripts/trace_xtb_level_check.py` | the original computation was never recorded by a script (only a narrative statement in the S2 stage); the value is a post-hoc read-only re-derivation by the package script (registry status RECOMPUTED) | D08; REG-007 | Nothing further is possible: the original computation was not scripted; disclosed as a post-hoc re-derivation. | OPEN (unchanged; outside the scope of this repair) |
| G-02 | PARTIALLY TRACEABLE | MINOR | §3.14; `analysis/STAGE1_AUDIT/results/a3_statistics.json` | single recorded source (Stage-1 audit record); no package script re-derives it (registry lists no script) | F12; REG-031 | A package script that re-derives the descriptive binomial p (single recorded source). | **PARTIALLY TRACEABLE — stored-result provenance documented.** Documented in `DATA_PROVENANCE.md` §6.3; no package script added (none invented). |
| G-03 | PARTIALLY TRACEABLE | MAJOR | `config/experiment_registry.yaml`, `config/seeds.yaml`, `docs/FINITE_SHOT_REGISTRY.md` | Finite-shot setup C (Stage-2 FS2, reported in §3.15, §6, Table 5c, Figure 5c and the abstract) is not listed in the package experiment registry, the seed registry or the finite-shot registry. Its definition traces only to the Stage-2 protocol §10 and `analysis/STAGE2/scripts/s2_main.py` (seed recorded per draw as `shot_seed`). | FS-C1…FS-C4, FS-ALL (values VERIFIED from the recorded runs) | An entry for setup C in the three package registries. | **RESOLVED.** Setup C now listed in `config/experiment_registry.yaml` (E14), `config/seeds.yaml` (finite_shot.setup_C_stage2_draw_models_deployed_on_shots), `docs/EXPERIMENT_REGISTRY.md` (E14) and `docs/FINITE_SHOT_REGISTRY.md` (section Setup C). |
| G-04 | PARTIALLY TRACEABLE | MINOR | §4.4 cross-reference | the manuscript cites 'Table 6, panel B and Supplementary S3' but Table 6 panel B does not contain the block-ablation numbers and Supplementary S3 is an outline only; the values are traceable to controls.json / a5_failure_first.json | M10 | A cross-reference that points to where the block-ablation numbers actually are. | OPEN (unchanged; outside the scope of this repair) |
| G-05 | PARTIALLY TRACEABLE | MINOR | §4.3; `analysis/STAGE1_AUDIT/results/a3b_resplit.json` | single recorded source (Stage-1 audit a3b_resplit.json; registry status RECORDED for the WL row); the WL wrong_mean is not copied into controls.json | K09; REG-051, REG-129 | A package re-derivation or copy of the WL re-split values. | **PARTIALLY TRACEABLE — stored-result provenance documented.** Documented in `DATA_PROVENANCE.md` §6.3; no package script added (none invented). |
| G-06 | PARTIALLY TRACEABLE | MAJOR | §7.2; `analysis/QML/results/qml_external.json`; `scripts/generate_tables.py` | no package script produces or checks these values (registry lists generate_tables.py, which only reads qml_external.json); the X1 graph/pair counts (40/79) are typed in generate_tables.py and the prose and are found only in analysis/S2/results/s2_final.json, which no package script reads / single recorded source (qml_external.json); no package script re-derives or checks it (registry row compares the file with itself) | R08, R09; REG-100, REG-101 | A package script that regenerates or at least checks the external-set values (X1, X2). | **PARTIALLY TRACEABLE — stored-result provenance documented.** Provenance traced to `analysis/QML/scripts/qml_external.py`, `qml_external.json`, `rest_run.log` lines 40–41 and the S2 B0 records (`DATA_PROVENANCE.md` §6); still no package script re-checks the values (not invented). Heavy-atom range: C-3. |
| G-07 | PARTIALLY TRACEABLE | MINOR | `QGD_Delta_Reproducibility/README.md` step 8 | README step 8 says `generate_figures.py` produces 'Figures 1–5', but manuscript Figure 5 is `fig5_finite_shot_three_setups.png` from `generate_manuscript_supplement.py` (step 13). `generate_figures.py` writes a two-panel `fig5_finite_shot.png` that the manuscript does not use. | Figure 5 | README wording that names the correct generator for Figure 5. | **RESOLVED.** README steps 8 and 13 now state that Figure 5 is `fig5_finite_shot_three_setups` from `generate_manuscript_supplement.py` and that `fig5_finite_shot` is not used. |
| G-08 | PARTIALLY TRACEABLE | MINOR | `scripts/generate_tables.py`, `scripts/generate_figures.py`, `scripts/generate_manuscript_supplement.py` | Scientific values are typed by hand in the generators (Tables 1, 2, 3, 4, 5, 5c, 6, 7; Figures 1, 3), although their docstrings say no number is typed by hand. Every typed value matches its evidence source. | Tables 1–7 and 5c; Figures 1 and 3 (see TABLE_TRACEABILITY.md, FIGURE_TRACEABILITY.md) | Either read the values from result files or correct the docstrings. | OPEN (unchanged; outside the scope of this repair) |
| G-09 | PARTIALLY TRACEABLE | MINOR | `QGD_Delta_Reproducibility/README.md` §3 step table | The 'Manuscript items' column cites section numbers of an earlier manuscript draft. Of 11 section references, 4 do not exist in the final manuscript; the others resolve to existing headings whose content does not always match the README row (e.g. step 4, finite shots, cites §7.4, which is 'Dataset and feature-map scope' in the final manuscript; finite shots are §6). All are listed in §5.1. README also points to `../QGD_Delta_Final/03_FINAL_ABSTRACT.md` rather than `QGD_Delta_Manuscript/`. | README → manuscript navigation only | README section numbers aligned with the final manuscript. | **RESOLVED.** README section numbers aligned with the final manuscript (see §5.1); abstract link now points to `../QGD_Delta_Manuscript/03_FINAL_ABSTRACT.md`. |
| G-10 | PARTIALLY TRACEABLE | MINOR | `src/finite_shot.py`, `scripts/reproduce_finite_shot.py` docstrings; Table 5 title | Docstrings describe 'two' setups and quote the rounded values '19.1 ± 7.8 … 15 %'; setup C is produced by `extract_stage2_supplementary.py` and is not mentioned. The Table 5 title 'two separate experimental setups' is correct for Table 5 alone (setup C is Table 5c). | finite-shot narrative only | Docstrings updated to three setups and raw-count values. | **RESOLVED (second repair).** Docstrings of `src/finite_shot.py` and `scripts/reproduce_finite_shot.py` now say they cover setups A and B, point to `extract_stage2_supplementary.py` for setup C, and give the raw-count values 19.15 ± 7.8 and 58/383 (15.1%). |
| G-11 | PARTIALLY TRACEABLE | MINOR | `config/main_config.yaml`, `config/seeds.yaml`, `config/experiment_registry.yaml` | The configuration files are descriptive mirrors: the code reads only `repo_root` and `paths`. Scientific settings are constants in the original scripts, so the CONFIGURATION link of every chain resolves to code constants (the mirrors were compared and agree). Wording error: `main_config.yaml` → models.B3 says '1,241 RDKit descriptors + Morgan counts'; the matrix is 217 descriptors + 1,024 Morgan count bits (the manuscript §3.10 is correct). | configuration link of all chains | Optional: make the code read the YAML, or label the YAML as documentation. | OPEN (unchanged; outside the scope of this repair) |
| G-12 | PARTIALLY TRACEABLE | MINOR | `results/provenance/evidence_registry.json` | 29 of 134 registry rows have a weaker link: package source and original source are the same file (self-comparison), there is no original record (post-hoc RECOMPUTED values), the row is RECORDED only, or the value is HISTORICAL. No row disagrees with its source. | Part B of PAPER_TO_CODE_TRACEABILITY.md | None required; disclosed as is. | UNCHANGED (no action required or possible) |
| G-13 | PARTIALLY TRACEABLE | MINOR | Manuscript 'Supplementary Information (outline)' | S1–S10 are an outline with pointers. S2 (certification-layer derivation), S3 (feature definitions), S4 (grids) and S8 (external sets) have no dedicated document in the package; manuscript statements that cite them trace to code and result files instead. | M10 and Supplementary cross-references | Supplementary documents, if they are to be cited. | OPEN (unchanged; outside the scope of this repair) |
| G-14 | PARTIALLY TRACEABLE | MINOR | Manuscript §10 ('regenerates every number, table and figure') | Some reported values are read from recorded files without package regeneration or re-check (F12, K09 WL row, R08, R09); the audit did not re-render figures or regenerate tables (matplotlib/pandas not available in the audit environment). | §10 statement | Wording that distinguishes regenerated values from recorded values, or package checks for the four items. | **RESOLVED.** Manuscript §10 and contribution 4, README, `05_FINAL_REPRODUCIBILITY_SUMMARY.md` (+ its builder string) and `docs/CODE_AUDIT.md` V1 now say the package reproduces or verifies the reported results from scripts and stored result artifacts, and name the four stored values. |
| G-15 | PARTIALLY TRACEABLE | MINOR | Experiment definitions marked PRE-SPECIFIED | The Stage-2 and QML protocols state that they were written before the runs, but the repository history is a single squashed commit, so the timing cannot be verified. The manuscript discloses this (§3.14). | EXPERIMENT link of Stage-2 / finite-shot B and C / low-data / strata chains | External time-stamping in future work. | OPEN (unchanged; outside the scope of this repair) |
| G-16 | PARTIALLY TRACEABLE | MINOR | Historical finite-shot value 246 | The sampler seed used Python's salted `hash()`; the realisation cannot be regenerated. The stored features reproduce 246. | FS-H; REG-084 | None possible; labelled HISTORICAL in the manuscript. | UNCHANGED (no action required or possible) |
| G-17 | PARTIALLY TRACEABLE | MINOR | Raw public data (MultiXC-QM9, QM9-G4(MP2), C8H8) | The raw downloads are not stored in the project. Their identity rests on the recorded check `analysis/STAGE1_AUDIT/results/a0_data_provenance.json` (MultiXC md5 matches figshare; join 133,055 rows, 0 dropped). The audit could not re-download them (offline). | DATA_PROVENANCE.md | Re-run `a0_data_provenance.py` with network access. | OPEN (unchanged; outside the scope of this repair) |
| G-18 | PARTIALLY TRACEABLE | MINOR | `config/experiment_registry.yaml` | Besides setup C (G-03), three pre-specified Stage-2 analyses reported in the manuscript are not in the package experiment registry: instability diagnostics (Table 4b), low-data regime (Table 6c), molecular strata (Table 6d). Their definitions trace to Stage-2 protocol §8, §7.7 and §7.8. | S13, R10–R13 | Registry entries for these analyses. | **RESOLVED.** Instability diagnostics, low-data regime and molecular strata now listed as E15, E16, E17 in `config/experiment_registry.yaml` and `docs/EXPERIMENT_REGISTRY.md`; their seeds in `config/seeds.yaml`. |
| G-19 | PARTIALLY TRACEABLE | MINOR | `config/experiment_registry.yaml` line 75 (E10 `status:`) | Found in the repair: the pre-existing line `status: HISTORICAL (not regenerable: salted Python hash in the sampler seed)` contains an unquoted ': ', so the file is not parseable by a strict YAML parser. No code reads this file (G-11), so no result is affected. The entries added in the repair (E14–E17) parse correctly. | registry readability | Quote the E10 status value (not done: pre-existing line outside the documented repair items). | **RESOLVED (second repair).** The E10 status value is now quoted; the whole file parses with a YAML parser (17 experiments). |
| G-20 | PARTIALLY TRACEABLE | MINOR | `QGD_Delta_Final/` (earlier assembly), `docs/REVIEWER_ATTACK.md` | Superseded documents still contain the pre-repair wording ('stereo-agnostic', 'calibration uses exact features', 'regenerates every number') or older section numbers. They are not the final manuscript and were not edited. | historical documents only | None required; treat `QGD_Delta_Manuscript/` as authoritative. | **RESOLVED (second repair).** Every Markdown file in `QGD_Delta_Final/` and `docs/REVIEWER_ATTACK.md` now opens with a SUPERSEDED notice pointing to `QGD_Delta_Manuscript/`; their old text is otherwise kept as a historical record. |

## 5. Supporting checks

### 5.1 README section references (G-09, resolved)

| README step | Command | Section cited before the repair | Section cited after the repair (final manuscript) |
|---|---|---|---|
| 1 | python scripts/reproduce_main_result.py | §7.1, §7.2, §7.6 | §4.1, §4.2, §4.3, §7.1 |
| 2 | python scripts/reproduce_controls.py | §7.2, §7.5 | §4.2, §4.3, §4.4, §5 (Stage-1 redraws), §7.2 |
| 3 | python scripts/reproduce_stage2.py | §7.3 | §5 |
| 4 | python scripts/reproduce_finite_shot.py | Table 5; Fig. 5; §7.4 | Table 5 (setups A and B); §3.15, §6 (Figure 5: step 13) |
| 5 | python scripts/exact_signflip_check.py | §6.10 | §3.14, §4.1 |
| 6 | python scripts/trace_xtb_level_check.py | §6.3 | §3.4 |
| 8 | python scripts/generate_figures.py | Figures 1–5 | Figures 1–4; `fig5_finite_shot` not used by the final manuscript |
| 12 | python scripts/extract_stage2_supplementary.py | §5–§7 | §5 and Table 4b; §6 and Table 5c; §7.3 and Tables 6c, 6d |
| 13 | python scripts/generate_manuscript_supplement.py | Figure 5 of the final manuscript | Figure 5 (`fig5_finite_shot_three_setups`, setups A, B and C) |

Every cited section was checked against the headings of `QGD_Delta_Manuscript/01_FINAL_MANUSCRIPT.md`.

### 5.2 Statistics registry document vs result file

`docs/STATISTICS_REGISTRY.md` §1 compared with `results/statistics/main_tests.json` (GFN2-xTB):

| Comparison | Registry document | main_tests.json | Result |
|---|---|---|---|
| QGD-Δ − B0 | +65 [39, 92]; exact 2.20 × 10⁻⁶ / 4.39 × 10⁻⁶ | +65 [39, 92]; exact 2.2e-06 / 4.39e-06 | agree (printed precision) |
| QGD-Δ − mean-field (B5-MF) | −6 [−26, 14]; exact 0.622 / 0.622 | -6 [-26, 14]; exact 0.622 / 0.622 | agree (printed precision) |
| QGD-Δ − WL (B5-WL) | −171 [−201, −141]; exact 3.1 × 10⁻²⁴ / 1.3 × 10⁻²³ | -171 [-201, -141]; exact 3.15e-24 / 1.26e-23 | agree (printed precision) |
| QGD-Δ − fingerprint (B4) | −153 [−181, −124]; exact 6.9 × 10⁻²¹ / 2.1 × 10⁻²⁰ | -153 [-181, -124]; exact 6.92e-21 / 2.07e-20 | agree (printed precision) |
| QGD-Δ − gradient boosting (B3) | −263 [−298, −229]; exact 6.1 × 10⁻³⁶ / 3.0 × 10⁻³⁵ | -263 [-298, -229]; exact 6.1e-36 / 3.05e-35 | agree (printed precision) |

### 5.3 Finite-shot registry document vs result files

| Item | Registry document | Result file | Result |
|---|---|---|---|
| Per-realisation certificates | [252, 248, 224, 196, 220, 281, 225, 257, 256, 270] | finite_shot_setupA.json → per_run_cert | agree |
| Per-realisation wrong | [1, 0, 0, 1, 0, 1, 0, 1, 0, 2] | finite_shot_setupA.json → per_run_wrong | agree |
| 1,000 shots, 20 realisations | [32, 26, 12, 18, 18, 16, 24, 29, 34, 3, 27, 16, 24, 13, 17, 18, 17, 11, 17, 11] | finite_shot_setupB.json → by_shots.1000.per_run_cert | agree |
| setup C section | present since the repair (copied from the recorded values) | stage2_supplementary.json → FS2 | agree (11.6 ± 5.0, 19.6 ± 9.7; 70 and 48 incorrect) |

### 5.4 Values removed from the record

The excluded values listed in `config/experiment_registry.yaml` (392 'no-dynamics'; the six-draw list; 228/321/307
single runs; the 0.002 kcal/mol 'pair-gap' label) were searched for in the final manuscript. None re-appears as the
removed value (registry group H, Part B of `PAPER_TO_CODE_TRACEABILITY.md`).
