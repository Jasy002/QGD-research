# SUPPLEMENTARY-MATERIAL PLAN

Every supplementary item is assembled from existing frozen files; nothing new is computed.

| SI | title | content | source files (frozen) |
|---|---|---|---|
| S1 | Protocols, pre-registration and deviations | the four stage protocols with commit time stamps; list of deviations and post hoc analyses (graph-max suggested by E1; X2 all-pairs post hoc; CH subgroup post hoc; extension stage exploratory) | `analysis/S1/S1_PROTOCOL.md`, `analysis/S2/S2_PROTOCOL.md`, `analysis/FINAL/FINAL_PROTOCOL.md`, `analysis/EXTENSION/EXTENSION_PROTOCOL.md`; deviation sections of the stage reports |
| S2 | Data provenance and processing | sources/DOIs, reference-energy definition (G4(MP2) electronic atomisation energies; X3 isomerisation energies assumed vibrationless), exclusions (X3: 4 overlap exclusions), dataset hashes | `analysis/E0/E0_REPORT.md`, `analysis/S2/S2_REPORT.md`, `analysis/FINAL/FINAL_DATA_AUDIT.md`, `data/raw_sha256.json` files |
| S3 | Full per-level internal tables | all methods × levels × corrections (raw/atoms/bond) × graph types (P1–P4); tightness quantiles; certification gains; reference-margin tables; re-split distribution | `analysis/S1/S1_TABLES.md` (T1–T14) |
| S4 | Subgroup and adversarial analyses | leave-one-element-class-out, aromatic holdout, CH graphs, scaffold-disjoint subset, polyyne failure class, 15 largest s/d with SMILES; X3 failures; C8H8 wrong certificates | S1 report §P; `analysis/FINAL/FINAL_CHEMICAL_ROBUSTNESS.md`; S2 report §F |
| S5 | Extension audit | all ten extension components, pre-registered rules, verdicts, dependence analysis | `analysis/EXTENSION/EXTENSION_RESULTS.md`, `EXTENSION_TABLES.md`, `EXTENSION_FINAL_VERDICT.md` |
| S6 | Formal statements (Lean 4) | statement of every theorem cited in Table 6 in mathematical notation, file/line, assumptions, axiom audit output; note on what is and is not formally verified | `RequestProject/S1Theory.lean`, `S2Theory.lean`, `ExtensionTheory.lean`; `results/lean_axiom_audit_*.txt`; `THEOREM_MAP.md` |
| S7 | Literature search log | queries, indexes, counts, threat screen, verified bibliography, limitations | `literature/*` |
| S8 | Reproduction | environment, commands, hashes, clean-clone results | `REPRODUCIBILITY_CHECKLIST.md`, `results/clean_clone_rerun.txt`, `requirements.txt` |
| S9 | Cost accounting | reference-evaluation counts per set, calibration cost, break-even analysis, timing caveats | `analysis/FINAL/FINAL_UTILITY.md`, S2 utility section |
| S10 | Earlier stages (history) | E0/E1 summaries, including the per-edge graph-level failure that motivated simultaneous calibration | `analysis/E0/E0_REPORT.md`, `analysis/E1/E1_REPORT.md` |
