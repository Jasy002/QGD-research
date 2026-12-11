# A vs B vs C — Scientific strategic decision audit (information only)

* `ABC_DECISION_AUDIT.md` is the main report, organised in the 22 parts of the brief. It covers:
  * Parts 1–5: the scientific question, prior art, novelty, importance and quantum necessity of each option;
  * Parts 6–14: falsifiability, utility, generalisability, feasibility, publication strength, impact, risk, workload
    and reuse;
  * Part 15: the hostile-reviewer test;
  * Parts 16–18: failure scenarios, the minimum viable paper and the scientific ceiling;
  * Part 19: the decision table;
  * Part 20: a paper structure for each option;
  * Part 21: decision gates;
  * Part 22: the three path summaries and **"DECISION INFORMATION I NOW HAVE"**.

  The report does not choose an option or rank them.
* `ABC_LITERATURE_AUDIT.md` is the prior-art record for Options B and C. It covers the search scope and limits, a
  coded table of the closest work, the C candidate slate with verdicts, and the novelty context for A.
* `scripts/abc_literature.py` and `scripts/abc_literature_supp.py` run the searches: 72 queries over arXiv, OpenAlex
  and Crossref. `scripts/abc_forward_citations.py` runs the forward-citation check for 7 seed papers.
* `results/` holds every query, hit count and retrieved record: `abc_literature*.json` with their run logs, and
  `abc_forward_citations.json`.

**Freeze.**
* No experiment was run and no implementation was started.
* The existing paper, the submitted abstract, QGD-Δ, Stage 1 and Stage 2 are unchanged.
