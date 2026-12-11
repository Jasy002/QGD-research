# Q1 upgrade - taskboard

Status key: `[ ]` open, `[~]` in progress, `[x]` done, `[!]` blocked.
Owner column is a placeholder until the authors assign people.

## Phase 0 - Decide

| ID | Task | Depends on | Done when | Status |
|---|---|---|---|---|
| Q1-001 | Choose target paper (A QGD-Delta, B DRQR, C proposal) | - | One-page decision memo committed | [~] memo committed (Paper A recommended); author sign-off pending |
| Q1-002 | Nominate canonical manuscript file | Q1-001 | All other variants carry a superseded notice | [~] canonical nominated (`QGD_Delta_Manuscript/01_FINAL_MANUSCRIPT.md`); superseded notices deferred to Q1-020 |
| Q1-003 | Venue shortlist + requirements matrix | Q1-001 | `VENUE_STRATEGY.md` filled with 3 venues | [~] 2026-12-11: QMI (primary) / Digital Discovery / MLST shortlisted; matrix filled for QMI + DD, MLST page 404 |

## Phase 1 - Evidence hardening

| ID | Task | Depends on | Done when | Status |
|---|---|---|---|---|
| Q1-010 | Recompute `cert` indicators from `dhat`/`bound`/threshold | - | Recomputed indicators match the stored `.npz` exactly (or discrepancies are explained) | [x] 2026-12-11: 12 files, 0 mismatches (`results/Q1-010_CERT_RECOMPUTE.md`) |
| Q1-011 | Nested draw x split sensitivity for Q1-B0 = +65 | Q1-010 | p-value and CI reported under joint resampling; calibration-bootstrap reconciled | [~] 2026-12-11: exact p reconfirmed; both resplits reconciled; joint interval approximated (`results/Q1-011_JOINT_SENSITIVITY.md`) |
| Q1-012 | Mean-field equivalence framing | - | Either a pre-specified margin + equivalence test, or the final "no discernible difference" wording is locked | [~] 2026-12-11: memo committed (`results/Q1-012_EQUIVALENCE_MEMO.md`); author decision required, non-equivalence wording recommended |
| Q1-013 | Coverage audit (B4 0.906; PD-CV MF 0.9218) | - | Sensitivity table quantifying each effect | [x] 2026-12-11: 6/6 graph coverages reproduced exactly; both effects quantified (`results/Q1-013_COVERAGE_AUDIT.md`) |
| Q1-014 | Data-matched gradient-boosting baseline | data access | B3 re-run at 8,000 molecules, or limitation explicitly accepted | [x] 2026-12-12: B3 at 8,000 molecules = 501 (0 wrong, coverage 0.956) vs 615 at 34,610; B0 re-derived = 287 validates the path (`results/Q1-014_B3_DATA_MATCHED.md`) |
| Q1-015 | Self-contained reproduction package | Q1-010 | Clean-checkout run reproduces the headline numbers (352/287/+65/p-values) | [~] 2026-12-12: clean checkout at HEAD reproduces 193/193 checks and the exact headline numbers (features_ideal supplied locally); 2 pytest failures documented, 1 is a genuine test/artifact mismatch (`results/Q1-015_SELF_CONTAINED_PACKAGE.md`) |
| Q1-016 | Zenodo DOI + data-availability statement | Q1-015 | DOI registered and cited in the manuscript | [ ] |
| Q1-017 | Independent re-execution log of the full pipeline | data access | Every step runs from raw data; log committed | [~] 2026-12-12: launched in the background in a clean clone with the exact pinned environment (Python 3.11.9, numpy 2.4.6, scipy 1.17.1, pandas 3.0.6, sklearn 1.9.1, rdkit 2026.03.6); adapted runner `Q1_UPGRADE/scripts/run_pipeline_q1_017.sh` (only change: cd into `output-final_aristotle/analysis/QML`); result to be recorded when it finishes |

## Phase 2 - Manuscript

| ID | Task | Depends on | Done when | Status |
|---|---|---|---|---|
| Q1-020 | Consolidate variants into one manuscript | Q1-002 | One canonical `.md` + `.docx`; others superseded | [~] 2026-12-11: canonical declared (`MANUSCRIPTS.md`); coverage analysis shows merged DOCX drafts cover only ~24% of A - true merge is editorial work (`results/Q1-020_MANUSCRIPT_CONSOLIDATION.md`) |
| Q1-021 | Fix 5 quality-review issues (abstract, table refs, CI, numbering, baseline caveats) | Q1-020 | Each fix traceable in the changelog | [x] 2026-12-11: 2 issues fixed in template + rebuild, 3 verified already resolved; audit 73/73 (`results/Q1-021_MANUSCRIPT_FIXES.md`) |
| Q1-022 | Rewrite abstract/intro around the contribution | Q1-021 | No claim above its evidence class | [x] 2026-12-11: abstract rewritten to 247 words (QMI limit 250) with all required elements verified; intro rewrite remains part of Q1-020 editorial work (`results/Q1-022_ABSTRACT.md`) |
| Q1-023 | Reference repair (recency, DOI format, missing DOIs) | - | >50% 2021-2026; all DOIs in `https://doi.org/` form | [~] 2026-12-11: DOI format fixed 23/23 (`.md` + `.docx`); recency 12/30 and 7 missing DOIs need author decisions (`results/Q1-023_REFERENCE_REPAIR.md`) |
| Q1-024 | Verify 11 metadata-only references + Holm (1979) | - | 30/30 metadata-verified; 1 unverifiable item resolved or justified | [~] 2026-12-12: Crossref check - 23/23 DOIs resolve and match; Holm confirmed unregistered; published versions found for rydbergattr2025 + qrc2024 (`results/Q1-024_REFERENCE_METADATA.md`); full-text claim checks remain manual |
| Q1-025 | Resolve 9 uncited reference entries | - | Every entry cited or removed | [x] 2026-12-11: all 30 references are cited - the "9 uncited" was a regex artifact (`results/Q1-025_REFERENCE_USAGE.md`) |
| Q1-026 | Author declarations (7 items) | authors | Names, affiliations, e-mail, ORCID, contributions, competing interests, funding filled | [ ] |
| Q1-027 | Title decision ("Ordering" vs "Ranking") + licence | authors | Both recorded in the manuscript | [ ] |
| Q1-028 | Figures/tables: one numbering scheme, captions, alt text | Q1-020 | No dangling references | [x] 2026-12-11: verified 16 captions = 16 referenced items, 0 dangling (`Q1_UPGRADE/results/Q1-021_MANUSCRIPT_FIXES.md`); alt text remains with Q1-029 |
| Q1-029 | DOCX -> PDF visual check | converter | Page-level check signed off | [ ] |

## Phase 3 - Red team

| ID | Task | Depends on | Done when | Status |
|---|---|---|---|---|
| Q1-030 | Reviewer simulation, extend `REVIEWER_ATTACK.md` | Q1-020 | New issues logged with severity | [x] 2026-12-11: full-manuscript hostile review - 4 R, 9 M, 5 m issues (`results/Q1-030_031_RED_TEAM.md`) |
| Q1-031 | Statistical line-by-line review | Q1-011 | Every p-value/CI/multiplicity claim audited | [x] 2026-12-11: all checked numbers match stored evidence; one internal inconsistency found (equivalence-margin wording, M-2) |
| Q1-032 | Claim-evidence scan | Q1-022 | No claim above its `CLAIM_EVIDENCE_MATRIX.md` class | [x] 2026-12-12: scan of all strong-claim vocabulary - no claim exceeds its evidence class (`results/Q1-032_033_CLAIM_AND_TITLE.md`) |
| Q1-033 | Title clearance + similarity check | Q1-027 | Clear record committed | [x] 2026-12-12: both title variants return 0 records in OpenAlex; no Crossref/arXiv collision; external similarity check remains a submission-time service (`results/Q1-032_033_CLAIM_AND_TITLE.md`) |
| Q1-034 | Fix rejection-level red-team issues | Q1-030..33 | None remaining | [~] 2026-12-12: R-1 positioning strengthened in §2; M-4/R-2(qualitative)/m-4 fixed; full R-2 nested inference still needs a Stage-2 rerun (Q1-017) |

## Phase 4 - Submission

| ID | Task | Depends on | Done when | Status |
|---|---|---|---|---|
| Q1-040 | Cover letter + highlights + graphical abstract | Q1-034 | Drafted | [x] 2026-12-12: cover letter drafted with author placeholders; highlights drafted; graphical abstract specified (`results/Q1-040_COVER_LETTER_DRAFT.md`, `results/Q1-040_HIGHLIGHTS_AND_GRAPHICAL_ABSTRACT.md`) |
| Q1-041 | Venue submission checklist | Q1-003 | All boxes pass | [~] 2026-12-12: QMI checklist assembled (31 items) - scientific boxes pass; author block, name-year style, declarations, licence, figure formats remain (`results/Q1-041_QMI_SUBMISSION_CHECKLIST.md`) |
| Q1-042 | Submit | Q1-040..41 | Submission confirmation archived | [ ] |

## Phase 5 - DRQR theory paper (parallel)

| ID | Task | Depends on | Done when | Status |
|---|---|---|---|---|
| Q1-050 | Algorithm-level lower bound or explicit upper-bound-only scope | - | Stated in the paper and `THEOREM_MAP.md` | [~] 2026-12-12: Option A (upper-bound-only formal note) decided; to be recorded in `THEOREM_MAP.md` when the paper draft exists (`results/Q1-050_DRQR_PAPER_SCOPE.md`) |
| Q1-051 | Position vs LUCB/racing/best-arm literature | - | Related-work section with fair comparisons | [~] 2026-12-12: positioning table drafted with required honest statements and prohibited wording (`results/Q1-050_DRQR_PAPER_SCOPE.md`) |
| Q1-052 | Decide on experiments (or formal-only submission) | - | Decision recorded | [x] 2026-12-12: no chemistry experiment; optional synthetic check only if Option C is taken (`results/Q1-050_DRQR_PAPER_SCOPE.md`) |
