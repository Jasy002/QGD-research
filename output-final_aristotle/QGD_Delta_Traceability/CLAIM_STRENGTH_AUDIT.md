# QGD-Δ — Claim-strength audit

> Documentation / provenance audit only. Every value in this file was read from committed evidence files;
> no experiment, model fit, feature computation or statistical test was run, and no manuscript, code,
> configuration or result file was modified.

This file checks that the strength of each interpretive claim of the manuscript matches its traced evidence.
The claims are the A–G claims of `QGD_Delta_Manuscript/04_FINAL_CLAIM_EVIDENCE_MAP.md` §1 plus one statement about the
reproducibility package (§10). For each claim the audit lists the traced Part-A statements that carry it
(`PAPER_TO_CODE_TRACEABILITY.md`), checks that the quoted manuscript wording is present, and derives a traceability
status from the statuses of the supporting statements. The 'Evidence verdict' column is copied from file 04; it is not
re-judged here.

Status counts over 12 claims (after the traceability repair): VERIFIED: 11, PARTIALLY TRACEABLE: 1, NOT TRACEABLE: 0,
CONFLICT: 0.

> **Traceability repair (documentation only; see `../FINAL_TRACEABILITY_REPAIR_REPORT.md`).** CS-12 was restated in the
> manuscript (§10 and contribution 4) to match the package and is now VERIFIED. The former §3.15 exchangeability sentence
> (wording-scan row 'guarantee') was replaced by a corrected description plus an explicit author-decision note; in the
> second repair the note was replaced by a code-based assessment: calibration and deployment both use shot features, so
> the exchangeability assumption holds under the same conditions as in the noiseless evaluation, and the guarantee bounds
> graph-level miscoverage, not the incorrect-certificate rate (S-1 in `TRACEABILITY_CONFLICTS.md`, RESOLVED). The claim
> totals are unchanged: this sentence qualifies the scope of the guarantee and was not added as a new counted claim.

| ID | Group | Claim | Evidence verdict (04) | Supporting traced statements | Manuscript wording | Status |
|---|---|---|---|---|---|---|
| CS-1 | A | QGD-Δ certified more pairs than the original certifier B0 in the frozen evaluation | SUPPORTED (frozen draw only) | F01 (VERIFIED), F02 (VERIFIED), F03 (VERIFIED), F04 (VERIFIED), F05 (VERIFIED), F07 (VERIFIED), F08 (VERIFIED), F09 (VERIFIED) | "QGD-Δ improved the original certification pipeline in the frozen evaluation" — found | VERIFIED |
| CS-2 | A | The improvement holds across training draws | NOT SUPPORTED (validation-loss selection) | S01 (VERIFIED), S02 (VERIFIED), S03 (VERIFIED), S05 (VERIFIED), S14 (VERIFIED), S15 (VERIFIED) | "under validation-loss model selection (above B0 in 5 of 20)" — found | VERIFIED |
| CS-3 | A | The improvement holds at other low-cost levels | QUALIFIED (level dependent) | R01 (VERIFIED), R02 (VERIFIED), R03 (VERIFIED), R04 (VERIFIED), R05 (VERIFIED) | "with B3LYP/TZP as the low-cost level the gain over B0 reversed (−24)" — found | VERIFIED |
| CS-4 | B | QGD-Δ certifies more pairs than classical baselines | NOT SUPPORTED (opposite observed) | K01 (VERIFIED), K02 (VERIFIED), K03 (VERIFIED), K04 (VERIFIED), K05 (VERIFIED), K06 (VERIFIED), K07 (VERIFIED), K08 (VERIFIED), K09 (PARTIALLY) | "classical baselines certified more pairs on this task" — found | PARTIALLY TRACEABLE |
| CS-5 | C | The gain is attributable to the quantum (interacting) component | NOT SUPPORTED | M01 (VERIFIED), M02 (VERIFIED), M03 (VERIFIED), M04 (VERIFIED), M05 (VERIFIED), S08 (VERIFIED), S11 (VERIFIED), R05 (VERIFIED), R10 (VERIFIED), R11 (VERIFIED), R13 (VERIFIED) | "The gain was not attributable to the quantum component" — found | VERIFIED |
| CS-6 | C | Removing the interaction (or the dynamics) reduces certification | NOT SUPPORTED | M06 (VERIFIED), S09 (VERIFIED) | "Removing the interaction term or the dynamics did not reduce the certificate count either" — found | VERIFIED |
| CS-7 | D | Certification varies strongly with the training draw and the selection rule | SUPPORTED | S03 (VERIFIED), S05 (VERIFIED), S13 (VERIFIED), S14 (VERIFIED) | "The frozen count of 352 was favourable" — found | VERIFIED |
| CS-8 | E | QGD-Δ remains useful with 1,000 shots per evolution time | NOT SUPPORTED | FS-A1 (VERIFIED), FS-B1 (VERIFIED), FS-B2 (VERIFIED), FS-C1 (VERIFIED), FS-C2 (VERIFIED), FS-C3 (VERIFIED), FS-C4 (VERIFIED), FS-ALL (VERIFIED), FS-H (VERIFIED) | "certification fell below B0 in all three finite-shot setups" — found | VERIFIED |
| CS-9 | F | Results are defined relative to the electronic G4(MP2) reference and depend on the low-cost level | SUPPORTED (as a disclosure) | R03 (VERIFIED), R04 (VERIFIED), D01 (VERIFIED) | "electronic G4(MP2) reference" — found | VERIFIED |
| CS-10 | G | Advantage over classical computation, or on quantum hardware | NOT CLAIMED | — (scope statement) | "any statement about quantum hardware or quantum computational advantage" — found | VERIFIED |
| CS-11 | G | Preregistration | NOT CLAIMED | — (scope statement) | "not described as formally preregistered" — found | VERIFIED |
| CS-12 | — | The package reproduces or verifies the reported numerical results from the provided scripts and stored result artifacts; four values are read from stored result files (§10, corrected in the traceability repair) | QUALIFIED by this audit; wording corrected | F12 (PARTIALLY, stored-result provenance), K09 (PARTIALLY, stored-result provenance), R08 (stored-result provenance; heavy-atom range CONFLICT C-3, not part of this claim), R09 (PARTIALLY, stored-result provenance) | "reproduces or verifies the reported numerical results from the provided scripts and stored result artifacts" — found (former wording "regenerates every number, table and figure" removed) | VERIFIED (claim now matches the package) |

## Notes

* **CS-1.** Stated with the qualifier 'in the frozen evaluation'; §8 item 1 adds 'on one training subsample and one split, at GFN2-xTB'.
* **CS-2.** The decision-aligned value is reported together with 'raised the matched controls similarly' (S06, S07).
* **CS-3.** Reversal stated in the abstract.
* **CS-4.** Asymmetries (fingerprint under-coverage, 4.3× data for gradient boosting) are stated next to the counts.
* **CS-5.** §8 item 3: 'equivalence was not established, a small effect in either direction cannot be excluded'.
* **CS-6.** 'the dynamics' refers to the Stage-2 ND24 representation (no dynamics), traced directly below; §8 adds 'although those models did not all meet the validity gate'.
* **CS-8.** Three setups reported separately, never pooled.
* **CS-9.** Dependence on the reference method itself is not assessed (stated as a limitation).
* **CS-10.** Exact classical simulation; no hardware call exists in the code (`analysis/QML/scripts/qgd.py::probs_exact`).
* **CS-11.** Protocols state pre-run writing; timestamps unverifiable (G-15).
* **CS-12.** Four values are read from recorded files without package regeneration or check (G-14).
* **CS-6 direct trace (ND24).** `results/stage2/stage2_summary.json` → representations.ND24: validation-loss 494.65, decision-aligned 480.35 vs QGD-Δ 257.50 / 382.90 (20 draws each; script `scripts/reproduce_stage2.py`; experiment E7_stage2_20_draws). Mean graph coverage of ND24: 0.882 / 0.907.

## Strong-wording scan

The package's own claim-discipline scan (`results/provenance/manuscript_consistency_audit.json` → claim_scan_counts)
reports {'qualified': 18, 'reviewed': 8, 'UNREVIEWED': 0}. As an independent read-back, this audit lists every sentence of the manuscript body
(before the reference list) containing one of: `advantage`, `outperform`, `superior`, `significant`, `demonstrate`, `prove`, `guarantee`, `preregistered`, `quantum-specific`, `breakthrough`, `novel`, `for the first time`. A sentence
without a negation word is not necessarily an over-claim (for example, the conformal 'guarantee' is a stated property of
the method); such sentences are listed for author review, not judged.

| Term | Sentence | Observation |
|---|---|---|
| advantage | The study makes no claim of quantum computational advantage, no claim about quantum hardware, and no claim of superiority over classical methods. ## 2. | negation/qualifier in the same sentence |
| advantage | What does it not establish?** It does not establish a quantum-specific contribution, an improvement that holds across training draws under the pre-specified selection rule, an improvement at every low-cost level, usefulness under finite-shot measurement, or an… | negation/qualifier in the same sentence |
| outperform | Classical learners given data can emulate certain quantum models [9], quantum kernel values can concentrate [10], and a systematic benchmark reports that tuned classical baselines were generally not outperformed by the QML models studied [11]. | negation/qualifier in the same sentence |
| outperform | Projected quantum kernels can be matched by classical learners given data [9], quantum kernel values can concentrate [10], and a systematic benchmark found that tuned classical baselines were generally not outperformed [11]. | negation/qualifier in the same sentence |
| superior | The study makes no claim of quantum computational advantage, no claim about quantum hardware, and no claim of superiority over classical methods. ## 2. | negation/qualifier in the same sentence |
| significant | The non-significant difference from MF is not evidence of equivalence. ### 4.3 Classical controls and methodological asymmetries The classical baselines certified more pairs than QGD-Δ: WL 523 (0 incorrect), fingerprint kernel 505 (1 incorrect) and gradient bo… | negation/qualifier in the same sentence |
| significant | Because the frozen difference is not significant and equivalence was not established, a small effect in either direction cannot be excluded; the post-hoc CAL/TEST re-splits of the frozen models, for example, gave a positive mean QGD-Δ - MF difference whose ran… | negation/qualifier in the same sentence |
| guarantee | Split conformal prediction [2, 3, 4, 5] provides such bounds with a finite-sample guarantee under exchangeability. | no negation in the sentence — see note |
| guarantee | The guarantee is marginal over the calibration draw and holds for any Δ-model g. | no negation in the sentence — see note |
| guarantee | (former wording, replaced in the repair) In setups B and C calibration uses exact features while deployment uses sampled ones, so the exchangeability assumption behind the guarantee does not hold. Current text: corrected description of the features, followed by the statement that exchangeability holds in setups B and C under the same conditions as the noiseless evaluation, with stored coverages 0.946 / 0.967 (B) and 0.951–0.960 (C). | qualified, supported by code and stored coverages — S-1 resolved |
| preregistered | The repository history available to us is a single squashed commit, so the order of writing cannot be independently verified, and the study is not described as formally preregistered. | negation/qualifier in the same sentence |
| preregistered | **Protocol verification.** The protocols state that they were written before the runs, but this cannot be verified from the repository history; the study is not described as formally preregistered. 12. | negation/qualifier in the same sentence |
| quantum-specific | QGD-Δ improved the original certification pipeline in the frozen evaluation, but the study provides no evidence of a quantum-specific contribution, and classical baselines certified more pairs on this task. | negation/qualifier in the same sentence |
| quantum-specific | Its contributions are: 1. a decision-level evaluation of a quantum-derived graph-dynamics representation inside an unchanged split-conformal certification procedure for isomer energy ordering, with correctness defined relative to an electronic G4(MP2) referenc… | no negation in the sentence — see note |
| quantum-specific | The pre-specified Stage-2 decision rule returned status E (evidence insufficient for a quantum-specific contribution). | no negation in the sentence — see note |
| quantum-specific | **The decision-aligned result is a property of the model-selection rule**, applied identically to all representations; it is not evidence of a quantum-specific improvement. | negation/qualifier in the same sentence |
| quantum-specific | QGD-Δ - C11 was supported at all three sizes under decision-aligned selection, but because QGD-Δ - MF was not, the pre-specified criterion for a quantum-specific low-data benefit was not met. | negation/qualifier in the same sentence |
| quantum-specific | What does it not establish?** It does not establish a quantum-specific contribution, an improvement that holds across training draws under the pre-specified selection rule, an improvement at every low-cost level, usefulness under finite-shot measurement, or an… | negation/qualifier in the same sentence |
| quantum-specific | What is the useful scientific contribution?** The evaluation template — a decision-level endpoint, an unchanged certification layer, and matched mean-field and interaction-off controls passed through the identical pipeline, with repeated training draws and sep… | no negation in the sentence — see note |
| quantum-specific | What experiment would be required to establish a quantum-specific benefit more convincingly?** At minimum: a pre-specified positive QGD-Δ - MF (and QGD-Δ - U0) contrast with an equivalence margin, in a protocol registered with an external time stamp; replicati… | no negation in the sentence — see note |
| quantum-specific | **Selection-rule dependence and grid edges.** The decision-aligned result is a pipeline-selection effect, not a quantum-specific improvement. | negation/qualifier in the same sentence |
| quantum-specific | **No quantum-specific attribution.** MF, interaction-off and descriptor controls matched or exceeded QGD-Δ; equivalence with MF was not established; the interaction-off control did not meet the coverage gate in Stage 2. 5. | negation/qualifier in the same sentence |
| quantum-specific | On this task the study therefore does not support using this quantum representation for selective escalation, and it shows why matched classical controls are needed to separate pipeline improvements from quantum-specific contributions. ## 12. | negation/qualifier in the same sentence |
