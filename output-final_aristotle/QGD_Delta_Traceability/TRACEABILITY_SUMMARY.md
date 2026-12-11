# QGD-Δ — Traceability summary

> Documentation / provenance audit only. Every value in this file was read from committed evidence files;
> no experiment, model fit, feature computation or statistical test was run, and no manuscript, code,
> configuration or result file was modified.

Scope: paper-to-code traceability of the final QGD-Δ manuscript (`QGD_Delta_Manuscript/01_FINAL_MANUSCRIPT.md`)
against the reproducibility package (`QGD_Delta_Reproducibility/`), its evidence, experiment, statistics and
finite-shot registries, and the original run records under `analysis/`. Documentation only: no experiment, model fit,
feature computation, statistical test or figure/table regeneration was run; no manuscript, code, configuration, result
or Lean file was modified. The only computations were read-backs (counting committed per-item records, re-enumerating
the exact sign-flip null distribution from the committed certificate table, and SHA-256 hashing of the data files).

> **Updated after the documentation-only traceability repair** (`../FINAL_TRACEABILITY_REPAIR_REPORT.md`). The repair
> corrected manuscript wording (C-1, C-2, regeneration claim), registries (setup C, three Stage-2 analyses), the package
> README and the traceability files. No scientific code, seed, hyper-parameter, result file or reported number was
> changed, and no experiment was run. The two items it left open (C-3, S-1) were resolved in a second repair (report §10).

Chain traced for each claim: MANUSCRIPT CLAIM → SECTION → TABLE/FIGURE → RESULT FILE → SCRIPT → FUNCTION → INPUT →
CONFIGURATION → EXPERIMENT.

## 1. Files

| # | File | Content |
|---|---|---|
| 1 | `PAPER_TO_CODE_TRACEABILITY.md` | master map: 81 manuscript statements (Part A) with full chains; 134 evidence-registry rows re-checked (Part B) |
| 2 | `ABSTRACT_TRACEABILITY.md` | every abstract sentence and number traced |
| 3 | `METHOD_TO_CODE_MAP.md` | methods statements → file → function → input → output; configuration mirrors vs code constants |
| 4 | `MAIN_RESULT_PROVENANCE.md` | primary frozen evaluation (287/2 vs 352/0, +65 [39, 92], exact Holm p) |
| 5 | `CLASSICAL_CONTROL_TRACEABILITY.md` | mean-field, WL, fingerprint, gradient boosting and other controls |
| 6 | `STAGE2_TRACEABILITY.md` | 20 training draws, two selection criteria, contrasts, instability, low-data, strata |
| 7 | `FINITE_SHOT_TRACEABILITY.md` | setups A, B, C (kept separate) and the historical value 246 |
| 8 | `STATISTICS_TRACEABILITY.md` | CIs, Monte-Carlo and exact sign-flip tests, Holm adjustment, read-back of all five exact tests |
| 9 | `FIGURE_TRACEABILITY.md` | Figures 1–5: generator, inputs, outputs, hand-typed values |
| 10 | `TABLE_TRACEABILITY.md` | Tables 1–7, 4b, 5c, 6c, 6d: generator, inputs, verbatim injection, hand-typed values |
| 11 | `REFERENCE_TRACEABILITY.md` | 30 references: citation locations, verification record, implementation link |
| 12 | `CLAIM_STRENGTH_AUDIT.md` | interpretive claims vs traced evidence; strong-wording scan |
| 13 | `REPRODUCTION_MAP.md` | experiment → original script → recorded output → package command → output → manuscript |
| 14 | `DATA_PROVENANCE.md` | public sources, join record, SHA-256 of every data file, consuming claims |
| 15 | `TRACEABILITY_CONFLICTS.md` | conflicts (C-1, C-2, C-3 resolved), interpretation S-1 (resolved), 2 narrative discrepancies, documentation gaps G-01…G-20 with status after the repair, supporting checks |
| 16 | `TRACEABILITY_SUMMARY.md` | this file |

## 2. Counts (after the traceability repair)

Traced claims = numeric/result statements + methods statements + interpretive claims = **119**.

| Layer | Items | VERIFIED | PARTIALLY TRACEABLE | NOT TRACEABLE | CONFLICT | Change from the original audit |
|---|---|---|---|---|---|---|
| Numeric / result statements (Part A) | 81 | 75 | 6 | 0 | 0 | R08: CONFLICT (C-3, found in the first repair) → PARTIALLY TRACEABLE after the second repair (heavy-atom range corrected; stored-result provenance only) |
| Methods statements | 26 | 26 | 0 | 0 | 0 | 2b (C-1) and 22b (C-2) CONFLICT → VERIFIED (manuscript wording corrected) |
| Interpretive claims (claim strength) | 12 | 11 | 1 | 0 | 0 | CS-12 PARTIALLY → VERIFIED (regeneration wording corrected) |
| **Total claims** | 119 | **112** | **7** | **0** | **0** | was 109 / 8 / 0 / 2 (original audit), 112 / 6 / 0 / 1 (first repair) |

Other traced artefacts (not added to the claim total):

| Layer | Items | VERIFIED | PARTIALLY TRACEABLE | NOT TRACEABLE | CONFLICT | Change |
|---|---|---|---|---|---|---|
| Abstract statements (subset of Part A) | 13 | 13 | 0 | 0 | 0 | — |
| Evidence-registry rows (Part B) | 134 | 105 | 29 | 0 | 0 | — (no registry value changed) |
| Tables | 11 | 3 | 8 | 0 | 0 | Table 6: CONFLICT (C-3) → PARTIALLY TRACEABLE (hand-typed values, all now matching) |
| Figures | 5 | 3 | 2 | 0 | 0 | — (README now names the correct Figure 5 generator) |
| References | 30 | 18 | 11 | 1 | 0 | — |
| Experiments | 17 | 13 | 4 | 0 | 0 | E14–E17 registered → VERIFIED |
| Data files | 26 | 20 | 6 | 0 | 0 | `qml_external.json` producer identified → VERIFIED |

## 3. Conflicts and open items

* **C-1 (isomer definition) — RESOLVED.** §3.1 now says isomers have different RDKit canonical SMILES strings written with
  RDKit's default (isomeric) settings, so the comparison is stereo-aware. Code unchanged.
* **C-2 (finite-shot calibration features) — RESOLVED.** §3.15 now says that in setups B and C only model training uses
  exact features and that calibration and deployment both use shot-estimated features of the same realisation. Setups A,
  B and C remain separate; no finite-shot number changed.
* **S-1 (exchangeability interpretation in setups B and C) — RESOLVED (second repair).** Calibration and deployment
  both use shot-estimated features, with per-molecule seeded sampling and TRAIN-only fitted g, ĉ and θ̂, so the
  assumption holds under the same conditions as in the noiseless evaluation. §3.15, L16, the manuscript README and
  `docs/REVIEWER_ATTACK.md` now say so; mean graph coverage (setup B 0.946 / 0.967, setup C 0.951–0.960) is cited.
* **C-3 (X1 heavy-atom range) — RESOLVED (second repair).** §7.2, Table 6 (generator and generated files) and registry
  E11 now print "10–14 heavy atoms", as in the stored X1 molecule file.
* **Value-provenance:** every printed number agrees with its result file and, where one exists, with the
  original run record.
* **Stored-result provenance:** four reported values (F12, K09 WL row, X1 = R08, X2 = R09) are read from stored result
  files. Their provenance is documented in `DATA_PROVENANCE.md` §6; X1/X2 agree with the run log
  `analysis/QML/results/rest_run.log` and (for B0) with the independent classical-stage records. No reproduction
  procedure was invented. The manuscript, README and reproducibility summary now say so.
* **Narrative discrepancies: 2** (N-1, N-2; unchanged).
* **Documentation gaps:** G-03, G-07, G-09, G-14, G-18 resolved; G-02, G-05, G-06 documented as stored-result provenance;
  G-01, G-04, G-08, G-11, G-13, G-15, G-17 open (outside the scope of this repair); G-12, G-16 need no action; G-10,
  G-19 and G-20 resolved in the second repair (finite-shot docstrings, YAML quoting, SUPERSEDED notices).

## 4. Is the traceability chain complete?

**TRACEABILITY COMPLETE WITH DOCUMENTATION GAPS** (after the second repair, `../FINAL_TRACEABILITY_REPAIR_REPORT.md` §10).

* **Methods text:** complete (26/26 methods statements match the code).
* **Values:** every number reaches a result file, a script and an experiment definition, and no printed value is
  contradicted by the stored evidence (C-3 corrected to "10–14 heavy atoms").
* **Interpretation:** the §3.15 exchangeability sentence for setups B and C (S-1) was re-assessed against the code and
  replaced by a statement that follows from it; the setup-B coverages it cites are generated into the Table 5 notes.
* **Experiments and configuration:** all reported analyses are in the package experiment registry (17 entries), and the
  registry now parses as YAML; the configuration files remain descriptive mirrors of code constants (G-11).
* **Remaining gaps (documentation only):** four stored-result values without a package re-check (F12, K09 WL row, X1, X2);
  G-01, G-04, G-08, G-11, G-13, G-15, G-17; N-1, N-2; Holm (1979) bibliographically NOT TRACEABLE; 11 references
  verified by metadata only.
