# Q1-032 / Q1-033 - Claim-evidence scan and title clearance

**Date:** 2026-12-12
**Status:** PASS (with a documented similarity-check limitation).

## Q1-032 - Claim-evidence scan

Method: scan the canonical manuscript for strong-claim vocabulary (outperform, robust, equivalent, prove,
demonstrate, advantage, significant, validate, confirm, establish, superior, state-of-the-art, generalize) and
judge every occurrence against `CLAIM_EVIDENCE_MATRIX.md` and Table 7.

| Term | Occurrences | Finding |
|---|---|---|
| outperform | 2 | Only about prior work ("tuned classical baselines were generally not outperformed by the QML models studied") - not a claim about this study |
| advantage / superior | 2 | Only in explicit disclaimers ("no claim of quantum computational advantage", "no claim of superiority over classical methods") |
| significant | 2 | Correctly negative: "not significant", "no gain ... detected" |
| prove / establish | all hits | "improve", "prove" stem matches inside ordinary words; the explicit statements are "equivalence was not established", "the study does not establish" - correct |
| robust | 1 | Inside "robustness" section context, not a claim |
| validate | all hits | "validation-loss selection" (a named criterion), no validation claim |

**Verdict:** no claim in the manuscript exceeds its evidence class. Table 7 statuses (VERIFIED frozen draw,
NOT SUPPORTED, QUALIFIED, NOT CLAIMED) match the matrix classifications.

## Q1-033 - Title clearance

Title under test: *Quantum Graph-Dynamics Δ-Learning for Certified Isomer Energy Ordering: A Matched-Control
Empirical Evaluation* (alternative wording: "Ranking" instead of "Ordering").

| Search (2026-12-12) | Query | Result |
|---|---|---|
| OpenAlex title.search | "certified isomer energy ordering" | **0 records** |
| OpenAlex title.search | "certified isomer energy ranking" | **0 records** |
| OpenAlex title.search | "quantum graph-dynamics" | 72 records, all physics papers on "quantum dynamics on graphs" (quantum walks/networks) - different concept, no title collision |
| Crossref bibliographic | full title | no matching work (closest hits are unrelated) |
| arXiv API | "quantum graph-dynamics" | no results |

**Verdict:** the distinctive phrase combination is unoccupied in the searched indexes; both "Ordering"
and "Ranking" are clear. The final choice remains an author decision.

**Limitation:** Google Scholar, Scopus, Web of Science and patents were not searched, and a text-similarity
(plagiarism) check requires an external service (e.g. iThenticate) that the venue runs at submission. Title
uniqueness is also not evidence of contribution novelty (see R-1 in `Q1-030_031_RED_TEAM.md`).
