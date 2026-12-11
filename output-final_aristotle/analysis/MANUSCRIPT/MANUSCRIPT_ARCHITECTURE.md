# MANUSCRIPT ARCHITECTURE (Phase 8)

Governing rule: only frozen ledger claims (C1–C15, `FINAL_CLAIM_LEDGER.md`) may appear. Citation keys refer to
`literature/bib_verified.json`.

| section | scientific purpose | claims allowed | evidence required | citations required | figures / tables | forbidden overclaims |
|---|---|---|---|---|---|---|
| Title | name the object precisely | framework name; "formula-level simultaneous calibration"; "failure boundaries" | — | — | — | "first", "quantum", "guaranteed", "exact" |
| Abstract | placeholder only | — | — | — | — | the abstract must not be written until the user supplies the format |
| 1 Introduction | decision problem; why differences; why simultaneity; contribution and limits up front | C1 (informal), C3, C6, C10, C15 summary | E1 history (graph failure of per-edge), ledger | curtiss2007g4mp2, papadopoulos2002, vovk2005, lei2018, diquigiovanni2022, maxrank2023 | — | "novel theory", "solves allocation", "quantum-enabled" |
| 2 Related work | position against conformal, chemistry UQ, multi-fidelity, data | positioning only; no priority | literature audit | all rows of LITERATURE_POSITIONING.md | — | "no prior work exists" (only "we found no …, screening limited") |
| 3 Problem formulation | define energies, edges, coverage, certificate, target, reference | definitions; soundness of covered+certified | Lean soundness lemma | curtiss2007g4mp2 | — | "true order" without "relative to G4(MP2)" |
| 4 Framework | graph rule, scale model, pipeline, cost unit | method description | S1 protocol | — | Fig 1, Fig 2 | "learned", "AI-driven" |
| 5 Graph-level calibration | threshold definitions; baselines; size-band variant | method description | S1/EXTENSION protocols | — | — | — |
| 6 Formal guarantees | Theorem 1 + corollaries; what theorem does not give | C1, C14 | Lean names, axiom audit | papadopoulos2002, vovk2005, lei2018, vovk2012, barber2021limits, tibshirani2019, cauchois2020, barber2023, moura2021lean4, mathlib2020 | Table 6 | "new theorem", "calibration-conditional", "shift-robust", "Lean verifies the code" |
| 7 Experimental design | stages, data, splits, statistics, accounting | design facts; data re-use disclosure | protocols, Table 1 | ramakrishnan2014, kim2019qm9g4mp2, narayanan2019chemsci, nandi2023, dandu2020, karton2012c8h8, x2figshare, paf64, clopper1934 | Table 1 | "independent confirmation" for S1 |
| 8 QM9 results | internal validity, safety, tightness, savings, Bonferroni | C2, C3, C4, C5, C6 | S1/S2 JSON; Tables 2–3 | — | Fig 3, Fig 4, Tables 2–3 | "validated across chemical space", "superior to Bonferroni", "guaranteed savings" |
| 9 External validation | X1, X3, X2, reference dependence | C7, C8, C9, C10 | S2/FINAL JSON; Table 4 | g4mp2bench2020, karton2012w1f12 | Table 4, Fig 5 | "broad external validation", "robust to shift", "exact energies" |
| 10 Size-band refinement | exploratory refinement | C12 | EXTENSION; Table 5a | vovk2005 | Fig 6, Table 5a | "solves shift", "confirmatory", "improves on Bonferroni" |
| 11 Negative & failure analysis | subgroups, shift failures, rejected extensions | C11, C13, (C9) | S1 §P, EXTENSION; Table 5b | minority2026 (optional) | Fig 5, Table 5b | omission of any rejected component |
| 12 Discussion | what is supported; positioning; Bonferroni; quantum relevance | C1–C15 restated conservatively | ledger | diquigiovanni2022, maxrank2023, dunn2023, lee2023hier, fullrank2025, ccc2026 … | — | speculation about impact |
| 13 Limitations | complete list | all ledger limitations | ledger | — | — | removal of any limitation |
| 14 Reproducibility | how to reproduce | reproducibility facts | REPRODUCIBILITY_CHECKLIST.md | — | — | "fully bitwise reproducible" (EXTENSION is numerical) |
| 15 Conclusion | frozen headline | frozen headline (verbatim/weakened) | ledger | — | — | any strengthening of the headline |
| SI | full detail | as ledger | frozen stage reports | as needed | S-tables | new claims |
