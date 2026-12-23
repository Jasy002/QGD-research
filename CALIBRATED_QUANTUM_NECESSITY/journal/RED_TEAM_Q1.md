# Q1 red team — hostile referee simulation on the CQN journal draft

Reviewer role: QMI referee testing novelty, statistical validity, and
reproducibility. Material: `MANUSCRIPT.md` + branch artefacts.
Severity: R = rejection-level risk, M = major, m = minor.
Disposition: FIXED-IN-DRAFT / LIMITATION (stated in manuscript) / FUTURE (expansion protocol).

| ID | Sev | Attack | Disposition |
|---|---|---|---|
| R1 | R | "Elementary set inclusions + LUCB-like allocation: no algorithmic novelty; Poiani et al. already have tight MF-BAI bounds." | LIMITATION + repositioned: contribution claimed is the SOTA-relative estimand/band/census, explicitly not a new BAI algorithm (§2.5, §4). Residual risk accepted — venue fit is the mitigation. |
| R2 | R | "n=20 curated decisions, LOO floors, pilot outcomes known: the census is exploratory data dredging with a 13.9% upper bound." | LIMITATION (stated §5/§8) + FUTURE: expansion protocol frozen (`EXPANSION_PROTOCOL.md`) with independent split, n≥59, before confirmatory claims. |
| R3 | R | "No precedent claim is unsafe: Scholar/Scopus/WoS/patents unsearched." | LIMITATION: G0 scoped to searched sources everywhere (§2, §8.5); library search listed as pre-submission task (checklist). |
| M1 | M | "Exchangeability fails (transfer 0.64) — 'calibrated' in the title is unjustified." | FIXED-IN-DRAFT wording: floors called empirically calibrated per population; G2 PARTIAL stated (§6, §8). Title retains proposal name; abstract carries the caveat in the results sentence. |
| M2 | M | "SOTA comparator is your own NEVPT2 run, not published best classical bounds." | LIMITATION (§8.4) + SSE17 secondary published-deviation floors (§6). Published-bound sourcing is expansion-protocol Tier-1 criterion. |
| M3 | M | "Quantum answers are classical CASCI — calling this quantum estimation is misleading." | FIXED-IN-DRAFT: emulated ideal QPE stated in abstract, §5, limitations, and quantum disclaimer; no hardware claim anywhere. |
| M4 | M | "Basis-set error excluded — floors are laboratory artefacts." | LIMITATION (§5, §8.3) with SSE17 cross-check direction. |
| M5 | M | "No lower bound for the algorithm — cost claims are one-sided." | LIMITATION: upper-bound-only scope (proposal decision); bias-floor converse (P1, reused Lean) is the lower-bound component that exists. Stated §2.5/§4. |
| m1 | m | "Highlights/abstract must not overclaim 'first'." | FIXED: prohibited wording list honoured; novelty scoped (§2). |
| m2 | m | "Vendor iQCC numbers (Hosseini) treated as fact?" | FIXED: discounted as unreplicated claim in review/manuscript related work. |
| m3 | m | "Even-Dar citation unverified." | FIXED: recorded NOT-FOUND in review evidence table; not cited for claims in manuscript. |
| m4 | m | "Figures/data availability DOI missing at submission." | OPEN (author action): Zenodo mint + licence confirm (checklist items 11–12). |

**Referee simulation verdict:** no numerical or formal errors found (census
assertions + Lean CI green); rejection risk concentrates in R1–R3 novelty/
scale/scope, all disclosed. Recommendation: submit only with the expansion
protocol committed (done) and author/admin items closed; expect major
revision at best on first Q1 pass.
