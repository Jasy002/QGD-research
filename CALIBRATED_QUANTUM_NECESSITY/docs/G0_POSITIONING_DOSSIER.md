# Gate G0 — positioning dossier (proposal §4, §15; Milestone M1)

**Status: PROVISIONAL.** Searches run 2026-10-01/02 (pilot + bottleneck audits,
logged in-repo) plus title clearance 2026-12-08. Google Scholar, Scopus, Web
of Science and patent databases were **not** searched (not reachable); full
texts below are as recorded in
`output-final_aristotle/analysis/PILOT_QPE_FLOOR/PRIOR_ART_AUDIT.md`.
Gate G0 passes fully only after the remaining full-text reads (marked TODO)
and a Scholar/Scopus/WoS check — scheduled as remaining work, not claimed done.

## Proposal §15 references — verification status

| Ref | Work | Full text read? | Overlap with this thesis (X+Y+Z of pilot audit) | Precedent for SOTA-relative calibrated eligibility? |
|---|---|---|---|---|
| 1 | Lee et al., Nat Commun 14, 1952 (2023) | Abstract/intro + state-preparation sections (pilot P13) | Reviews evidence; finds none for exponential advantage. No decision-level eligible set, no calibrated floor census | No |
| 2 | Chan, arXiv:2407.11233/2407.11235 (2024) | TODO full text (abstract-level in proposal §4) | Classification of advantage avenues; no finite-sample floor, no SOTA estimand | No (to confirm at full-text read) |
| 3 | arXiv:2202.01244 (P450 Cpd I) | **Full text** (pilot P2, incl. appendices) | Clearest published "gap ≤ floor ⇒ precision cannot help" instance (0.02 kcal/mol doublet–quartet). Single system, no census, no band identification | No |
| 4 | Legeza et al. 2603.28648; Hosseini Jenab 2603.08883; Oh 2604.26813 (2026) | TODO full text (identified in bottleneck search, ~3,000 records, 17 full texts across finalists) | Classical DMRG/iQCC/dequantization boundary movers — the SOTA side of the census, not the estimand | No (to confirm) |
| 5 | Bowles et al., arXiv:2403.07059 (2024) | Abstract-level (project QGD audits) | QML benchmarking pitfalls; no certification endpoint with calibrated floor | No |
| 6 | Danaci et al., arXiv:2605.21346 (2026) | TODO full text | QML advantage on *quantum data* (different task) | No |
| 7 | Matsuura & Johri, arXiv:2609.03220 (2026) | TODO full text | Beats *matched* baseline at 10 qubits; thesis comparator is unrestricted SOTA | No |
| 8 | Hafid et al., arXiv:2504.12893 (2025) | TODO full text | Sampling hardness, not decision certification | No |
| 9 | Project documents (REPORT/STAGE2/STAGE3, BREAKTHROUGH blueprint, PILOT_QPE_FLOOR, bottleneck, novelty audit, THEOREM_MAP) | In-repo, read | Supply: decision-layer theory (DRQR), pilot floors census inputs, negative QGD attribution | n/a (own work) |

## Searches already run (evidence in repo)

- Pilot audit (2026-10-01): arXiv API + OpenAlex + Europe PMC; queries logged in
  `PILOT_QPE_FLOOR/results/lit_search.jsonl`; forward citations: 134 works citing
  Goings et al. (PNAS) + 3 citing Bellonzi et al., all titles screened, relevant
  ones followed up (Castaldo & Reiher; Ollitrault et al.; Wang et al.; Gundlach et al.).
  16 works inspected in full text or in part. Proppe et al. (Faraday Discuss. 2016)
  **not verified** (publisher blocked, no OA copy).
- Bottleneck discovery (2026-10-02): ~3,000 arXiv/OpenAlex/Crossref records,
  17 full texts; Semantic Scholar rate-limited; Scholar/Scopus/WoS/PubMed/patents
  not searched. Conclusion there: NO-GO for a *new* quantum project — this thesis
  instead formalizes that boundary against SOTA, which is the proposal's stated
  expected Stage-1 outcome.
- Title clearance (2026-12-08, proposal §4.1): exact phrases
  "calibrated quantum necessity" / "decision-level quantum necessity" /
  "quantum necessity frontier" → 0 records in OpenAlex; arXiv/Crossref no
  collision (one unrelated "quantum necessity" photonic-QNN hit). Title
  uniqueness is not novelty evidence (logged limitation).

## Novelty statement carried into the thesis (honest form)

Within the literature searched (arXiv, OpenAlex, Europe PMC, Crossref;
2026-10-01/02 and 2026-12-08; Scholar/Scopus/WoS/patents not searched), no study
was identified that simultaneously (X) calibrates an empirical floor for the
energy difference returned by exact active-space phase estimation, (Y) uses it
in a sign-certification rule with an interval-identified advantage-eligible set
vs *published SOTA* classical bounds, and (Z) estimates that set's fraction with
exact decision-level confidence intervals over a decision census. Each element
is standard alone; the claim is the combination + the Lean characterization.
Algorithmic novelty: low. Prohibited wording (proposal §4): "first", "novel
method", "quantum advantage achieved", "outperforms SOTA", "validated on hardware".

## Remaining for full G0 (remaining-work chapter)

1. Full-text reads marked TODO above (Chan; 2026 DMRG/iQCC trio; Danaci;
   Matsuura & Johri; Hafid).
2. Forward citations from ≥5 seed papers; Scholar/Scopus/WoS/patent search via
   institute library access.
3. Proppe et al. 2016 verification attempt via library.
