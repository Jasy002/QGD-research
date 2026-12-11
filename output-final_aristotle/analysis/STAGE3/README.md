# STAGE 3 — Research-question discovery (no experiments)

* `STAGE3_RESEARCH_QUESTION_DISCOVERY.md`: the main report, following the 16-part output structure of the brief.
  * **Decision: NO EXTENSION — KEEP THE EXISTING PAPER UNCHANGED.**
  * The strongest problem found (C2, decision-certified stopping of quantum energy-difference estimation) is recommended
    as a separate follow-up study.
* `STAGE3_LITERATURE_AUDIT.md`: the search record, the coded close prior art, and what changed relative to Stage 2.
* `scripts/s3_literature.py`, `scripts/s3_literature_supp.py`: the searches (arXiv, OpenAlex, Crossref).
* `results/s3_literature.json`, `results/s3_literature_supp.json`, `results/*_run.log`: every query, hit count and
  retrieved record.
* `../../RequestProject/QGDStage3Selection.lean`: the gate rule and the recorded gate outcomes.
  * `stage3_decision_observed`: the rule gives "NO EXTENSION".
  * `decision_eq_go_iff`: GO holds exactly when some candidate passes every gate.
  * These check the application of the rule, not the judgements.

The frozen paper, its abstract, and all Stage-1/Stage-2 files are unchanged.
