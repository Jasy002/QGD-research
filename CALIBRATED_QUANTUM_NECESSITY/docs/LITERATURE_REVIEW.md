# Rigorous literature review — Calibrated Quantum Necessity (Stage 1)

**Date:** 2026-12-21 · **Branch:** `thesis/cqn-midterm` ·
**Companion logs:** `review/search_logs/search_log.json` (queries+counts),
`review/search_logs/verified_seeds.json/.csv` (38 seeds),
`review/fulltext_notes/reading_log.json` (30 full texts: pages/headings/keyword counts).
Full PDF texts and extracted snippets were used locally for reading and are
**not** redistributed in this repo; every claim below carries a locator
(section/table) in the evidence table (§9) so the reading can be audited
against the public sources.

**Evidence tiers used throughout (no tier, no claim):**

- **FULL** — arXiv/publisher PDF extracted (`pdftotext`) and targeted-read
  (abstract, introduction, headings, conclusion/discussion, keyword contexts).
  For long reviews (Cao et al. 194 pp., von Burg et al. 101 pp.) this means
  targeted sections, *not* cover-to-cover.
- **FULL-PILOT** — read in full (incl. ESI/tables) in the earlier pilot audit
  (`analysis/PILOT_QPE_FLOOR/PRIOR_ART_AUDIT.md`, 2026-10-01), locators there.
- **ABSTRACT / META** — abstract or bibliographic metadata only (OpenAlex/
  Crossref/arXiv record). Used only for existence/positioning, never for
  quantitative claims.
- **NOT-FOUND** — sought in the searched APIs and not retrieved; cited only
  to record the gap.

This is a *targeted systematic-style review* for a thesis (PRISMA-style
transparency, not a registered health systematic review). Protocol in §1.

---

## Executive summary

1. **No precedent found** in the searched sources (arXiv, OpenAlex, Crossref,
   Europe PMC via pilot) for the thesis combination: calibrated quantum
   active-space floor + SOTA-relative advantage-eligible set + population
   census with confidence intervals + Lean characterization. Closest works
   each miss at least two elements (§8 matrix).
2. **Energy-level advantage evidence is negative-to-absent** for ground-state
   chemistry (Lee et al. 2023, FULL): features that make state preparation
   feasible also empower classical heuristics; no evidence of generic
   exponential advantage was found by the reviewers either.
3. **Resource estimates target uniform per-energy accuracy**, not decision
   margins (Bellonzi et al. 2024; von Burg et al. 2021; Goings et al. 2022;
   HowQuantum 2020 — all FULL). Dynamic correlation outside the active space
   is the recurring unbudgeted term.
4. **The classical frontier keeps moving** (Legeza et al. 2026 DMRG on
   Fe₄S₄; Hosseini et al. 2026 GPU iQCC at 100–124 qubits, vendor preprint —
   treat as claim, not replicated fact; Oh et al. 2026 classical tractability
   subspace for free-fermion+magic states). Any advantage claim must be
   SOTA-relative and dated.
5. **Active-space-only answers do not converge decisions by themselves**
   (Lin et al. 2026 SQD/TCC: SQD alone non-converged, TCC(T) needed;
   Goings et al. 2022: NEVPT2 insufficient for the Cpd I doublet–quartet
   decision — pilot-audit FULL-PILOT locators).
6. **QML benchmarking literature independently reaches the matched-control
   lesson** (Bowles et al. 2024, FULL: out-of-the-box classical models beat
   quantum classifiers across 12 models × 6 tasks × 160 datasets;
   disentanglement often harmless). Quantum-*data* advantage (Danaci et al.
   2026, FULL) is a different regime and does not transfer to classical
   molecular data.
7. **Conformal statistics supply the guarantee language and its limits**
   (Angelopoulos & Bates 2022; Lei et al. 2018; Gibbs et al. 2021; Bates et
   al. CRC; Jin & Candès 2023 — all FULL): marginal exchangeable coverage
   only; covariate shift needs likelihood-ratio weighting; selection needs
   conformal p-values/FDR machinery. The census's family-transfer failure
   (0.64) is exactly the predicted failure mode.
8. **Bandit theory sets the honest bar for DRQR positioning** (Kaufmann et
   al. 2016, FULL; Poiani et al. 2024, FULL: tight instance-dependent
   lower bound for multi-fidelity BAI). Thesis scope (upper-bound-only,
   LUCB-like allocation under bias floors) is positioned accordingly —
   novelty claimed only for the bias-floor/decision-relevance formalization.

---

## 1. Review protocol

### 1.1 Review questions

- **RQ-L1.** Has anyone, for ground-state molecular decisions, calibrated a
  quantum-estimator error *floor*, compared it decision-by-decision against
  *best-available* classical bounds, and estimated an eligible fraction with
  uncertainty quantification over a population?
- **RQ-L2.** What do QPE/active-space resource studies assume about
  (a) target precision, (b) dynamic correlation, (c) basis/active-space
  truncation error — i.e. what is *outside* their error budgets?
- **RQ-L3.** What statistical guarantees (conformal, selection, risk
  control) and allocation theories (BAI/LUCB/multi-fidelity) exist, and what
  exactly do they *not* cover (bias floors, SOTA-relative decisions,
  population census)?

### 1.2 Sources and searches

| Layer | Date | Sources | Scale (logged in repo) |
|---|---|---|---|
| Prior broad (reused) | 2026-10-01 pilot audit | arXiv API, OpenAlex (search + forward citations), Europe PMC full text | 16 works full/partial text; 134+3 forward-citation titles screened (`PILOT_QPE_FLOOR/results/lit_*.jsonl`) |
| Prior broad (reused) | 2026-10-02 bottleneck | arXiv/OpenAlex/Crossref | ~3,000 records, 17 full texts across finalists |
| Prior broad (reused) | BREAKTHROUGH mission | arXiv AND/phrase + OpenAlex | 112 queries, 595 unique records, 348 forward-citing titles (`analysis/BREAKTHROUGH/`) |
| **This review** | **2026-12-21** | arXiv API + OpenAlex | 14 targeted queries (below); arXiv phrase-AND totals sum **517** hits, top-10 relevance screened = **82 unique**; OpenAlex broad counts sum 279,378 (not a screened pool — phrase search over full text), top-5 screened = 69 unique |

This review's 14 queries (full strings, hit counts, top records:
`review/search_logs/search_log.json`, script `run_searches.py`):

| ID | Query intent | arXiv hits | OpenAlex hits |
|---|---|---|---|
| Q01 | quantum advantage ground-state chemistry evidence | 39 | 78,471 |
| Q02 | QPE cost × active space × dynamic correlation | 3 | 37,663 |
| Q03 | DMRG spin-state benchmark | 2 | 776 |
| Q04 | conformal prediction × chemistry | 11 | 11,601 |
| Q05 | conformal exchangeability/shift | 245 | 56,848 |
| Q06 | QML benchmarking pitfalls | 1 | 1,957 |
| Q07 | dequantization QML | 20 | 466 |
| Q08 | fixed-confidence BAI/LUCB | 86 | 151 |
| Q09 | multi-fidelity BAI | 4 | 29,971 |
| Q10 | SQD chemistry | 93 | 53,762 |
| Q11 | CASPT2/NEVPT2 spin benchmark error | 0 | 96 |
| Q12 | decision-aware shot allocation | 2 | 5,656 |
| Q13 | chemical-accuracy critique | 10 | 135 |
| Q14 | "quantum necessity"/advantage-eligible (kill query) | 1 | 1,825 |

### 1.3 Eligibility

**Include** if the work (a) quantifies quantum-vs-classical ground-state
evidence/resources, (b) addresses active-space/dynamic-correlation error,
(c) benchmarks QML against classical controls, (d) supplies conformal/
selection/risk-control statistics, or (e) supplies BAI allocation theory —
and bears on RQ-L1…L3. **Exclude** pure hardware, unrelated ML, and
works retrievable only as titles (retained as META, never for claims).

### 1.4 Screening and verification flow

```
Identified: prior layers (595 + ~3,000 + pilot sets) + this run (517 arXiv hits;
            82 unique top-10 screened; 69 unique OpenAlex top-5 screened)
  → Curated core seeds: 38 (this review §9)
  → Bibliographic verification (arXiv ID / DOI / title route): 37 FOUND, 1 NOT-FOUND (Even-Dar et al. 2006 in OpenAlex)
  → Full texts extracted & targeted-read: 30 (arXiv PDFs via pdftotext)
  → Enhancement 2026-12-21: +3 proceedings/arXiv PDFs (Poiani 2024, Kalyanakrishnan, Gabillon) = 33 FULL
  → Pilot-audit FULL-PILOT reused: SSE17 (Radoń et al. 2024, incl. ESI Table S17)
  → ABSTRACT/META only (pre-enhancement): Poiani et al. 2022/2024, Gabillon et al. 2012, Kalyanakrishnan et al. 2012 — rows 24/26/28 since upgraded to FULL targeted (see below)
Included in synthesis with tier labels: 35 sources (§9) (2026-12-21 enhancement: rows 24/26/28 upgraded META/ABSTRACT → FULL targeted; Poiani 2022 remains META)
```

### 1.5 Limitations of the search itself

Google Scholar, Scopus, Web of Science, patent databases and ChemRxiv
(separately) were **not** searched (no access in this environment) — the
same limitation logged by all prior layers. English-language sources only.
arXiv phrase-AND counts are strict (0 hits ≠ field absent; OpenAlex carries
those queries). Several 2026 preprints are single-group/vendor results
(Hosseini et al.) and are treated as *claims*, cross-checked only against
their own reported numbers. "No precedent found" is therefore a statement
about the searched sources, stated with that scope everywhere it is used.

---

## 2. Theme A — Quantum advantage evidence in ground-state chemistry

**Lee et al. 2023 (FULL; §2–4).** Systematic review of evidence for
*exponential* advantage in ground-state chemistry. Core argument: the
features that make quantum state preparation feasible (e.g. mean-field-like
structure, local correlations) also empower classical heuristics
(coupled-cluster and related methods scale favourably in practice), and
their numerical experiments support favourable classical scaling in the
studied regimes. Conclusion: no evidence for generic exponential advantage
was found. *Appraisal:* strongest synthesis in the set, but energy-level:
it does not ask which *decisions* (signs of gaps) need quantum resources —
the thesis's reframing. Its methods sections (§2.3 state preparation,
§2.4 power of classical heuristics, §3 scaling experiments) are the
locators used here.

**Chan 2024 (FULL; §§1–3).** Faraday Discussion introduction: conjectured
classical-heuristic cost scaling for chemistry problems and a classification
of advantage avenues (strong-correlation regimes, dynamics, quantum data —
paraphrased from §§2.6–2.8, 3.8–3.10 headings/argument). *Appraisal:*
perspective/essay — valuable taxonomy, no new computation; its "heuristic
cost conjecture" is explicitly conjectural (author's own framing), so the
thesis cites it as positioning, not evidence.

**Cao et al. 2019; von Burg et al. 2021; Elfving et al. 2020
"HowQuantum" (FULL, targeted).** The pre-2023 resource canon: QPE/qubitization
cost laws (Low & Chuang 2019, FULL: query complexity optimal in `t` and
`log(1/ε)`), double-factorization (von Burg et al.: >10× runtime improvement,
Ru catalyst cycle, *weeks* per single-point energy at realistic clock
assumptions; dynamic-correlation active-space growth named as the challenge
in abstract/conclusions). HowQuantum: resource estimates at "chemical
accuracy" for H₂/Cr₂ etc., with the explicit conclusion that dynamical
correlation must be treated separately and early devices suit
non-dynamic-correlation-dominated systems (conclusion locator). *Common
limitation (all three):* the accuracy target is a uniform per-energy
ε (typically 1 kcal/mol ≈ 1.6 mHa); margins, floors, and classical
counterparts at the same guarantee are not the object of study.

## 3. Theme B — The classical frontier keeps moving

**Legeza et al. 2026 (FULL).** Classical DMRG benchmark for Fe₄S₄
CAS(54,36) (IBM/RIKEN tracker system), CAS-SCF orbital optimization to
hundreds of orbitals/electrons on Blackwell hardware; reduced-precision
DMRG-SCF stable to 10⁻⁵–10⁻⁶ (conclusion). Direct evidence that
"classically hard" instances shrink: the SOTA bound `b^SOTA` is a moving,
dated quantity — the thesis therefore reports floors with their vintage.

**Hosseini Jenab et al. 2026 (FULL, vendor preprint — discounted).**
Parallel GPU iQCC claims 100–124-qubit Ru-catalyst ground states in
1.2–45 h "surpassing DMRG", arguing the dequantized frontier lies past
200 qubits (abstract/discussion). *Appraisal:* single-group, not
independently replicated; accuracy comparisons are internal (vs their
DMRG settings). Cited here only as an existence proof that classical
emulation claims now extend to 100+ qubits — i.e. qubit-count arguments
for advantage are not decision evidence.

**Oh et al. 2026 (FULL).** Proves a classically tractable intermediate
regime for free-fermion dynamics with block-product non-Gaussian ("magic")
inputs: amplitudes/overlaps/correlators computable to additive error
matching shot-noise scale (abstract/conclusion). *Appraisal:* complexity
result with explicit error model; relevant because it shrinks the
structurally-hard region from the classical side, complementing Lee et al.

**Gundlach et al. 2025 (META).** Survey/position expecting QPE to overtake
FCI/CC asymptotically. Bibliographic record only (IEEE QCE 2025); not used
for any quantitative claim — listed to show the optimistic pole exists in
the searched record.

**SSE17 — Radoń et al. 2024 (FULL-PILOT).** 17 transition-metal spin-state
decisions vs experiment-derived references; 11 wavefunction methods'
signed errors (ESI Table S17, transcribed in pilot CSV). Pilot analysis
(locators in `PILOT_REPORT.md` Parts IV/VII): CCSD(T) MAE 1.48, max 3.50
kcal/mol (floor 3.50; certifies 13/17 correctly), PBE0-CCSD(T) 15/17,
CASPT2 floor ~7.3 (9/17); the |ΔE|≈3 kcal/mol cases (A1/A7) are unresolved
by every method and comparable to the 1–3 kcal/mol reference uncertainty
itself. *Appraisal:* the best available classical-side spin-state census in
the corpus; also a warning — margins ≲3 kcal/mol on TM complexes are
reference-limited, not method-limited.

**Uncertainty quantification for classical methods (structural support).**
Reiher 2021 (FULL §§7–9): benchmark MAEs do not transfer automatically;
molecule-specific error information is required for objective conclusions —
the classical analogue of the thesis's per-decision floors. Simm & Reiher
2016 (FULL): Bayesian, system-focused DFT re-parametrization yielding
stochastically meaningful confidence intervals (nitrogen-fixation
demonstration). Both support the thesis stance that a single global
"classical error" number is not a valid SOTA bound.

## 4. Theme C — Active-space floors and dynamic correlation

**Goings et al. 2022 (FULL + FULL-PILOT corrections).** P450 Cpd I:
DMRG+NEVPT2 vs CCSD(T) spin gaps + qubitized QPE surface-code estimates
(abstract/conclusion targeted-read; detailed locators in pilot audit).
Findings carried into this thesis: doublet–quartet gap 0.02 kcal/mol;
authors state NEVPT2 is not accurate enough to resolve it and that
protein/environment modelling can flip the qualitative result; the sextet
(42.7 kcal/mol) is classically settled (CCSD(T)/DMRG agree within
0.1 kcal/mol). Simulating the *entire* problem on a quantum computer is
concluded infeasible due to resource-state counts. *This single-system
boundary is still an energy-level statement — no floor calibration, no
census, no band.*

**Lin et al. 2026 (FULL; abstract, §4.3, conclusion).** Ti-metallocene
1-hexene selectivity (needs ≤1 kcal/mol relative-energy agreement):
SQD-only relative energies **do not converge** within feasible active
spaces (spread ~6 kcal/mol across 20/25/30 orbitals in pilot-audit
locators); SQD+TCC(T) reduces active-space dependence substantially;
SQD-TCC(T) vs CCSD(T) differ by >1 kcal/mol. *Appraisal + correction
(from pilot audit):* SQD is hardware sampling, not QPE — the paper
evidences "outside-active-space correlation controls the decision", not a
QPE floor per se. One system; no calibrated floor; no stopping rule.

**Castaldo & Reiher 2026 (FULL, perspective).** Utility-scale argument:
quantum methods must integrate into high-throughput pipelines delivering
value on routine molecules, not only hero strongly-correlated cases;
classical wavefunction theory keeps narrowing the advantage window
(abstract/introduction). Position paper — cited for framing, not numbers.

**Ollitrault et al. 2025 (FULL; abstract/conclusion).** Basis-set
optimisation for QPE: Gaussian-coefficient tuning gains ≤10% of λ
(system-dependent, shrinking with size); frozen-natural-orbital truncation
from a large basis cuts λ up to 80% and orbital count up to 55% at fixed
accuracy (58 molecules + N₂ curve). *Appraisal:* real cost-law progress,
but the object optimized is still per-energy cost at fixed accuracy;
nothing about decision margins or floors. It also quantifies why enlarging
active spaces (the naive floor fix) is expensive: cost ≥ quadratic in
orbital count through λ.

**Synthesis for RQ-L2.** Across Theme A–C, error budgets are typically
reported as (i) algorithmic precision ε, (ii) qubit/Toffoli counts at
1 kcal/mol, with (iii) basis-set and dynamic-correlation truncation either
excluded, folded into λ, or flagged qualitatively. Almost none propagates
(iii) into a per-decision calibrated bound against a classical bound at
the same guarantee — the thesis's floor `b̂` is precisely that missing
quantity, and the pilot's Track-A measurement (CASCI(k_Q) error vs FCI:
median 2.83, cov0.95 floor 6.65 kcal/mol, *not* reduced by doubling the
active space) is the empirical instantiation.

## 5. Theme D — QPE algorithms and certification of *energies*

**Low & Chuang 2019 (FULL).** Qubitization: optimal query complexity in
simulation time and `log(1/ε)` — the cost law underpinning von Burg/
Bellonzi resource models. Precision scaling is classically simulable
*within the fixed Hamiltonian model*; model error is outside the theorem.

**Wang et al. 2023/2025 (FULL).** Early-FT ground-state estimation +
certification to a specified tolerance: depth governed by spectral gap
(`Õ(Δ⁻¹)`), certification via rejection sampling with high sample
complexity (abstract/conclusion). Certifies an *energy* within ε of the
model Hamiltonian's ground state — again model-internal.

**Russo et al. 2020 (FULL).** Robust phase estimation adapted to energy
*differences* without controlled unitaries/ancilla; H₂ proof-of-concept;
SPAM-tolerant. Conceptually closest to gap estimation, still fixed-model,
single-system, hardware-demo scale.

**Bellonzi et al. 2024 (FULL).** Closest prior work overall (utility ×
classical hardness × quantum resources per problem; §2 problem set, §3
classical CC/DMRG resources, App. B performance model). Highest-utility
N₂-fixation steps: ~139,000 QPU-hours (QPE) vs ~400,000 CPU-hours (DMRG)
[pilot-audit locators]. *Gap to thesis:* per-energy fixed accuracy;
no margin/floor/stopping/census (see §8 matrix).

## 6. Theme E — QML benchmarking, matched controls, regimes

**Bowles et al. 2024 (FULL).** 12 QML models × 6 tasks × 160 datasets:
out-of-the-box classical ML outperforms quantum classifiers overall;
removing entanglement often matches or improves quantum models; five
design questions follow (abstract/conclusion targeted-read). *Lesson
carried into the thesis:* benchmark conclusions are design-sensitive —
endpoint, control strength, and reporting choices must be pre-specified
(hence `PROTOCOL.md`), and "quantumness" must be ablated (mean-field /
interaction-off controls in Paper A are the chemistry instantiation).

**Cerezo et al. 2022 (FULL, review).** Trainability (barren plateaus),
generalization, and data-encoding costs as the binding QML constraints;
advantage opportunities concentrated on quantum data. Supports the
thesis's regime separation below.

**Danaci et al. 2026 (FULL; abstract/discussion).** Coherent processing of
*quantum data* beats measure-first strategies at 30–40 noisy qubits;
bottleneck becomes data acquisition (months–years of MF measurements),
not classical compute. *Appraisal:* genuine quantum-data advantage
evidence — and precisely why it does **not** transfer here: molecular
inputs in this thesis are classical data with classically computable
references, where measure-first/classical processing has no such
acquisition wall.

**Matsuura & Johri 2026 (FULL abstract).** Discretization-aware fine-tuning:
basis encoding at few qubits causes cross-class collisions (information
bottleneck); gains are within matched/encoding-constrained settings.
Cited as encoding-regime evidence only (abstract-level claims used).

**Hafid et al. 2025 (FULL; abstract/discussion).** 1-UCJ circuits can
implement arbitrary IQP computations ⇒ worst-case sampling hardness under
PH-noncollapse. *Appraisal:* sampling hardness of a circuit family ≠
decision advantage for chemistry; the thesis never uses sampling hardness
as evidence (recorded to delimit it).

**Tang 2018/2019 (FULL).** Dequantization template: quantum recommendation
speedup collapses to polynomial classical cost under comparable
sample-access data structures (§§1–4). Methodological moral adopted
throughout: every quantum-vs-classical comparison must match *input
access* assumptions, not just circuit counts — the thesis analogue is
matching training/calibration budgets and reporting the classical
computation spent on orbitals/features.

## 7. Theme F — Statistical foundations: conformal, selection, risk

**Angelopoulos & Bates 2022 (FULL §§1–4).** Split-conformal procedure and
finite-sample marginal coverage under exchangeability; calibration-set
size effects (§3.2), Mondrian extensions (§4). The thesis's floor
construction is this procedure applied to per-decision model errors;
§3.2's small-calibration widening is exactly the n=20 phenomenon in the
census.

**Lei et al. 2018 (FULL §§1–4).** Full/split conformal regression +
jackknife variants with finite-sample validity and oracle comparisons.
*Precision note:* the census's leave-one-out *quantile floors* are LOO
conformal quantiles per decision, **not** jackknife+ prediction intervals
(Lei et al. §2.4) — the review does not conflate them.

**Gibbs et al. 2021 (FULL §§1–3).** Weighted conformal prediction under
covariate shift with known/estimated likelihood ratio; weighted
exchangeability. *Implication:* family-transfer failure (hydride↔diatomic)
is not repairable for free — it needs a known density ratio between
molecular families, which chemistry does not supply. Mondrian (per-family)
calibration is the alternative, at n the pilot/midterm census cannot
afford (§5 of midterm report).

**Bates et al. (CRC) (FULL §§1–2).** Conformal risk control: expected
monotone-loss control with `O(1/n)` tightness, generalized to shift and
quantile risks. *Positioning:* CRC controls an *average* loss over a
deployment distribution; the thesis needs per-population *identification*
of a set (which decisions are eligible) — related language, different
estimand. CRC is the right tool if the census later targets expected
false-certification rates.

**Jin & Candès 2023 (FULL §§1–2; drug-discovery application §4.2).**
Conformal p-values + BH-style thresholding control false selections under
exchangeability — the correct machinery when *screening* many candidates
by predicted values, and the formal backdrop for the project's earlier
finding that decision-aligned selection broke coverage (MF coverage
0.922 < 0.95 gate). The thesis census avoids selection-on-test by
construction (LOO floors, pre-registered comparator).

## 8. Theme G — Allocation theory (BAI) and DRQR's honest position

**Kaufmann et al. 2016 (FULL).** Fixed-confidence/fixed-budget BAI
complexity framework: information-theoretic lower bounds for identifying
`m` best arms (Thm. 4 generic bound), refined two-arm Gaussian/Bernoulli
results, improved stopping rules; uniform sampling optimal for
equal-variance Gaussian, suboptimal otherwise (conclusion). This is the
theory DRQR's cost claims must be read against: DRQR-S provides an
*upper* bound (`B₀ + 4·levelCost` per candidate) under biased
multi-fidelity box evidence; no algorithm-level lower bound is claimed in
Stage 1 (proposal Q1-050 scope decision, retained).

**Poiani et al. 2022 (META)** — *Multi-Fidelity Best-Arm Identification*
(proceedings record verified; no arXiv version found). **Poiani et al. 2024
(FULL targeted read, enhancement 2026-12-21)** — *Optimal Multi-Fidelity
Best-Arm Identification* (arXiv:2406.03033): tight instance-dependent
lower bound on MF-BAI cost complexity with a matching upper bound in the
high-confidence regime, no instance knowledge assumed (§6 conclusions). *Positioning
consequence:* in unbiased/known-fidelity MF-BAI, optimality theory now
exists; DRQR's distinct assumptions are (i) *every* fidelity biased
(bias floor `b_ℓ`, possibly no exact level), (ii) exact three-state
decision-relevance characterization for top-k, (iii) Lean machine
verification. Algorithmic novelty is low by design (LUCB-like synchronized
allocation); the thesis claims the formalization + decision layer, not a
new BAI algorithm family.

**Kalyanakrishnan et al. 2012 (FULL targeted read 2026-12-21 enhancement,
Michigan PDF: abstract + §5 conclusion)** — LUCB for PAC subset selection
(Explore-m), instance-dependent expected sample complexity vs worst-case
Halving. **Gabillon et al. 2012 (FULL targeted read 2026-12-21 enhancement,
HAL hal-00772615: abstract/intro)** — UGapE unified fixed-budget/confidence
algorithm, common complexity notion both settings. **Even-Dar et al. 2006 (NOT-FOUND in OpenAlex title search)** —
cited in the bandit literature generally; recorded here as unverified in
the searched APIs rather than silently dropped.

## 9. Cross-cutting synthesis matrix

Elements: **F** calibrated quantum floor · **D** decision-level rule ·
**S** SOTA (unrestricted) classical comparator · **C** population census
with CIs · **T** formal theorem/proof of the boundary. (● present,
◐ partial/qualitative, ○ absent — per tier-labelled reads above.)

| Work | F | D | S | C | T | Misses (closest gap) |
|---|---|---|---|---|---|---|
| Lee et al. 2023 | ○ | ○ | ◐ | ○ | ○ | energy-level, no decisions/floors |
| Chan 2024 | ○ | ◐ | ◐ | ○ | ○ | taxonomy/conjecture, no census |
| Goings et al. 2022 | ◐ | ◐ | ● | ○ | ○ | single system, no calibration |
| Bellonzi et al. 2024 | ○ | ○ | ● | ◐ | ○ | fixed per-energy accuracy |
| Lin et al. 2026 | ◐ | ● | ◐ | ○ | ○ | single decision, SQD≠QPE |
| Castaldo & Reiher 2026 | ◐ | ○ | ◐ | ○ | ○ | perspective, no test |
| Bowles et al. 2024 | ○ | ◐ | ● | ◐ | ○ | ML tasks, no chemistry floor |
| Danaci et al. 2026 | ○ | ● | ◐ | ◐ | ◐ | quantum-data regime only |
| Kaufmann/Poiani BAI line | ○ | ● | ○ | ○ | ● | no bias floor, no chemistry |
| **This thesis (Stage 1)** | ● | ● | ● | ● (Track A n=20) | ● (Lean, CI-verified) | small curated population; G0 provisional |

**Gap statement (scoped to searched sources).** No inspected work combines
all five elements for molecular ground-state decisions. The thesis's
contribution is exactly the combination at pilot scale, with the boundary
outcome (empty eligible set) established by both the formal floor-ordering
theorem and the calibrated census.

## 10. Evidence and provenance table (all cited sources)

Tier abbreviations as in the header. "Locator" = where the used claim sits.

| # | Source (verified_seeds label) | Tier | Locator for claims used | Used for |
|---|---|---|---|---|
| 1 | lee2023 (arXiv:2208.02199) | FULL | §2.3–2.4, §3, §4 | Theme A negative evidence |
| 2 | chan2024 (2407.11235) | FULL | §§1–3 (targeted) | taxonomy/conjecture, positioning |
| 3 | goings2022 (2202.01244) | FULL + FULL-PILOT | abstract, conclusion; pilot audit Parts I–II | Theme C single-system boundary |
| 4 | bellonzi2024 (2406.06335) | FULL | §§2–3, App. B | closest prior work; resource scales |
| 5 | lin2026_sqd (2609.16558) | FULL + FULL-PILOT | abstract, §4.3, §5 | SQD non-convergence/TCC |
| 6 | castaldo2026 (2603.19081) | FULL | abstract, §1, §4 headings | utility framing |
| 7 | ollitrault2020 (ACS JCET 2025; arXiv via title) | FULL | abstract, §4 | λ/orbital cost laws |
| 8 | reiher2021_uq (2109.03732) | FULL | §§6–9 (targeted) | transferability critique |
| 9 | simm2016 (1603.08557) | FULL | abstract, §§2–3 | Bayesian error intervals |
| 10 | rado_sse17 (DOI 10.1039/D4SC05471G) | FULL-PILOT | Table 1, ESI Table S17 (pilot locators) | classical spin-state floors |
| 11 | legeza2026 (2603.28648) | FULL | abstract, conclusion | moving classical frontier |
| 12 | hosseini2026 (2603.08883) | FULL (discounted) | abstract, discussion | iQCC claim, vendor caution |
| 13 | oh2026 (2604.26813) | FULL | abstract, conclusion | classical tractability subspace |
| 14 | bowles2024 (2403.07059) | FULL | abstract, conclusion | benchmarking pitfalls |
| 15 | danaci2026 (2605.21346) | FULL | abstract, discussion | quantum-data regime delimitation |
| 16 | matsuura2026 (2609.03220) | FULL (abstract claims only used) | abstract | encoding bottleneck |
| 17 | hafid2025 (2504.12893) | FULL | abstract, discussion | sampling hardness ≠ decision advantage |
| 18 | angelopoulos2021 (2107.07511) | FULL | §§1–4 | conformal procedure/limits |
| 19 | lei2018 (JASA 2018; arXiv:1604.04173) | FULL | §§1–4 | full/split/jackknife+ (distinguished) |
| 20 | bates2021_crc (2208.02814) | FULL | §§1–2 | risk-control estimand contrast |
| 21 | jin2023_selection (2210.01408) | FULL | §§1–2, §4.2 | selection/FDR machinery |
| 22 | gibbs2021 (1904.06019) | FULL | §§1–3 | covariate-shift weighted conformal |
| 23 | kaufmann2016 (JMLR 16, 2016) | FULL | abstract, §7 conclusion, Thm. 4 context | BAI complexity bar |
| 24 | kalyanakrishnan2012 | FULL (targeted, 2026-12-21) | abstract, §5 conclusion (Michigan PDF) | LUCB/PAC subset (Explore-m) positioning |
| 25 | evendar2006 | NOT-FOUND | OpenAlex title search (sim 0.41 best) | recorded gap |
| 26 | gabillon2012 | FULL (targeted, 2026-12-21) | abstract, introduction (HAL hal-00772615) | UGapE unified BAI positioning |
| 27 | poiani2022 | META | proceedings record (DOI 10.52202/068431-1298) | MF-BAI existence |
| 28 | poiani2024 | FULL (targeted, 2026-12-21) | arXiv:2406.03033 abstract, §6 conclusions | tight MF-BAI lower bound vs DRQR scope |
| 29 | tang2018 (STOC 2019) | FULL | abstract, §§1–4 | dequantization/access-matching |
| 30 | cao2019 (Chem. Rev. 2019) | FULL (targeted) | §§1–4 headings/abstract | resource canon context |
| 31 | vonburg2021 (PRResearch 2021) | FULL (targeted) | abstract, conclusions | DF-QPE costs, dynamic-corr challenge |
| 32 | low2019_qubitization (Quantum 2019) | FULL | abstract, §6 | query-complexity law |
| 33 | iqpe_wang2023 (2304.09827) | FULL | abstract, §6 | energy certification scope |
| 34 | robust_rpe (2007.08697) | FULL | abstract, conclusion | gap estimation algorithms |
| 35 | cerezo2022 (Nat. Comput. Sci. 2022) | FULL (targeted) | abstract, §I | QML challenges/regimes |
| 36 | howquantum2020 (2009.12472) | FULL | abstract, conclusion | per-energy accuracy framing |
| 37 | sqd_openalex_top (PRX Quantum 2025) | META | OpenAlex record | SQD literature existence (not used quantitatively) |
| 38 | gundlach2025 (IEEE QCE 2025) | META | OpenAlex record | optimistic pole existence only |

Reading log (pages/chars/headings/keyword counts per FULL source):
`fulltext_notes/reading_log.json`. Search logs: `search_logs/`.

## 11. What this review changes in the thesis

1. **G0 upgraded from "abstracts only" to tiered full-text evidence** for
   30 sources (incl. all prior TODO full-text reads: Chan, Legeza/Hosseini/Oh
   trio, Danaci, Matsuura, Hafid — now FULL-targeted; enhancement 2026-12-21
   adds Poiani-2024/Kalyanakrishnan/Gabillon FULL targeted reads, 33 FULL
   sources total). Remaining G0 gaps: Scholar/Scopus/WoS/patents;
   Poiani-2022 proceedings full text; Proppe et al. 2016.
2. **Positioning hardened:** DRQR scope statement now explicitly contrasts
   Poiani et al.'s tight MF-BAI lower bound (unbiased fidelities) with the
   thesis's biased-floor upper-bound-only scope.
3. **Census interpretation anchored:** family-transfer failure is the
   Gibbs/Angelopoulos-predicted exchangeability failure, not an anomaly;
   selection machinery (Jin & Candès) explains why the earlier
   decision-aligned comparison was invalid.
4. **No claim in the midterm report depends on a META-tier source.**
   Quantitative literature numbers used (Goings/Bellonzi/SSE17) carry
   FULL/FULL-PILOT locators.

## 12. Limitations of this review

- Databases: arXiv + OpenAlex + Crossref (+ Europe PMC via pilot) only;
  no Scholar/Scopus/WoS/patents/ChemRxiv-direct, no paywalled full texts
  beyond arXiv/publisher OA versions read here.
- "FULL" = targeted reading of extracted text (abstract/intro/headings/
  conclusion/keyword contexts), plus prior pilot close reads where marked;
  long reviews were not read cover-to-cover in this pass.
- 2026 preprints (incl. vendor iQCC result) are unrefereed claims at
  review time; treated as such.
- Screening of the 517-hit arXiv pool was top-10-per-query + curated seeds,
  not exhaustive full screening of every hit; OpenAlex broad counts are
  reported for transparency, not as a screened denominator.
- The review is frozen at the 2026-12-21 session date; the classical
  frontier (Theme B) will date the SOTA bounds — by design, the thesis
  reports them with vintage.

*End of review. Companion midterm synthesis: `../thesis/MIDTERM_REPORT.md` Ch. 2.*
