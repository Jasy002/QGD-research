# Definition of Q1-ready - gates

Every gate must be **PASS with committed evidence** before submission. Current status: all gates OPEN.

| # | Gate | Required evidence | Status |
|---|---|---|---|
| G1 | **One canonical manuscript** | Single `.md` source of truth + generated `.docx`; every other variant marked superseded; zero placeholders (author names, affiliations, e-mail, repository URL) | OPEN |
| G2 | **Reference integrity** | 30/30 references metadata-verified; >50% published 2021-2026; every DOI printed as `https://doi.org/...`; missing DOIs justified; every entry cited in the text; Holm (1979) resolved | OPEN |
| G3 | **Headline numbers Class A** | Certification indicators recomputed from `dhat`/`bound`/threshold; B0 = 287 (2 wrong), Q1 = 352 (0 wrong), +65, exact p = 2.1954587318174498e-06, Holm p = 4.3909174636348996e-06 all reproduced from inputs | PASS 2026-12-11 (cert rule; see gate log) |
| G4 | **Self-contained reproducibility** | Clean checkout reproduces the headline numbers; package bundles per-edge data, tests, logs and a run guide; archive DOI registered | OPEN |
| G5 | **Claim discipline** | No manuscript claim exceeds its `CLAIM_EVIDENCE_MATRIX.md` classification; equivalence is not claimed without a margin; quantum attribution, robustness and finite-shot statements match the evidence | OPEN |
| G6 | **Author and legal declarations** | All 7 declarations complete; licence chosen; data-availability statement with DOI; title decision recorded | OPEN |
| G7 | **Review and presentation** | Red team has no rejection-level issue; visual PDF check done; similarity and title clearance passed | OPEN |

## Gate rules

- A gate can only be marked PASS by appending a dated line with the evidence path.
- Gates G3-G4 are the ones a Q1 referee will test first; do not start Phase 2 polish before them.
- If a gate is abandoned (e.g., no data access for Q1-017), the limitation must be written into the manuscript and
  the gate marked PASS-WITH-LIMITATION with the reason.

## Gate log

- **2026-12-11 - G3 PASS.** Certification rule recomputed from stored per-edge inputs: 12 files, 18,408 edge
  records, 0 mismatches for `cert`, `wrong` and `cov` (`Q1_UPGRADE/results/Q1-010_CERT_RECOMPUTE.md`). The exact
  sign-flip and Holm p-values were independently re-enumerated in `FINAL_EVIDENCE_VERDICT.md` and
  `END_TO_END_REPRODUCIBILITY_AUDIT.md`.
