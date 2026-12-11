# FINAL REVISION LOG

No frozen result, rule, threshold, dataset or verdict of E0, E1, S1, S2, FINAL or EXTENSION was modified.

## Claim-ledger amendments (after freeze; limitation-only, never strengthening)

| id | ledger claim | change | reason |
|---|---|---|---|
| A1 | C8 | added limitation: X3 graphs are smaller than QM9 CAL graphs (mean 4.50 vs 8.37 edges; FINAL `shift`) so graph coverage is not directly comparable | Phase 1 audit finding; Reviewer 1.3 |
| A3 | C9 | count clarification: 44 distinct isomers in the data release vs 45 in the source publication | user summary said "45 C8H8 isomers"; frozen data contain 44 |
| A2 | C11 | named the adversarial class: conjugated polyyne isomers (e.g. C9H4, C8H4O, C8H6; S1 report §P) | the ledger's "conjugated triple-bond isomers" was imprecise; Reviewer 2.5 |

## Manuscript revisions

| # | section | change | trigger |
|---|---|---|---|
| 1 | §9.2 | X3 graph-size mismatch stated (4.50 vs 8.37 edges) | audit X / A1 |
| 2 | §11.1 | polyyne failure class named; the unsupported phrase "among the largest normalised errors" removed | audit / A2 |
| 3 | §12.3 | causal "Because within-graph dependence … behave similarly" → "consistent with" | Phase 12 causal-language scan |
| 4 | §6 | graph-size distribution declared part of the exchangeability assumption | Reviewer 1.3 |
| 5 | §5 | 2B described as deliberately simple reference point; PE/BF identified as validity comparators | Reviewer 2.2 |
| 6 | §7.2 | reference = G4(MP2) electronic atomisation energy (ZPE removed); PAF64 assumed vibrationless | Reviewer 2.3; E0 report |
| 7 | §13 item 10 | limitation: no comparison with learned UQ models | Reviewer 3.1 |
| 8 | §12.4 | stochastic quantum reference error would enter the composition term; cannot be bounded from 15 pairs | Reviewer 4.2 |
| 9 | §13 item 1 | "Certificates guarantee agreement" → "Under the stated assumptions, certificates concern agreement" | Phase 12 overclaim scan |
| 10 | Figures list | Fig 3 and Fig 4 captions corrected to match the generated figures (Fig 3 includes X1/X3; Fig 4 has two panels) | Phase 12 figure-caption check |
| 12 | §7.2 | X2 described as 44 distinct isomers in the data release (source publication: 45) | audit Z3 / A3 |
| 13 | Table 6 | `fifteen_pairs_insufficient` described as arithmetic on the conformal rank (no exchangeability hypothesis); `mondrian_marginal` described correctly as group-wise ⇒ marginal (not the reverse) | Phase 12 Lean-statement check |
| 14 | §1 | "expensive method in all experiments is G4(MP2)" → notes W1-F12 for the adversarial C8H8 set | Phase 12 consistency check |
| 11 | References | "et al." no longer added when the registry does not report the author count; such entries are marked [first author] | citation audit |

## Package-level fixes

| # | item | change |
|---|---|---|
| P1 | environment | `requirements.txt` added (pinned versions from the frozen JSON `env` fields) |
| P2 | reproducibility | S1 clean-clone rerun completed: byte-identical (`results/clean_clone_rerun.txt`) |
| P3 | checks | `scripts/build_references.py` (citation verification) and `scripts/presubmission_checks.py` (overclaim scan, number trace, abstract placeholder) added |
