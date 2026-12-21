# Viva preparation — expected questions with defensible answers

Each answer is one paragraph; locators point to the report/review evidence.
Rule: never claim beyond the locator. State scope (Track A, n=20, searched
sources) in the same sentence as any negative claim.

**Q1. Isn't this just the pilot's NO-GO restated?**
No. The pilot compared a QPE floor against a classical *ladder* on 20
handpicked systems with a global 90% floor. The thesis adds (i) a formal
object — the SOTA-relative eligible set with an identification band —
proved in Lean with sharpness and monotonicity, and (ii) a frozen-protocol
census with per-decision LOO floors, exact CP intervals, nested resplits
and pre-registered sensitivities. The pilot is preliminary evidence
(report §6.1); the census estimands (φ_lo/φ_hi) were never computed there.
See `PROTOCOL.md`, `MIDTERM_REPORT.md` Ch. 4–6.

**Q2. n = 20 is underpowered — your upper bound is 13.9%.**
Correct and stated: at 0/20 the one-sided 95% upper bound is 0.139
(two-sided CP 0.168); the proposal's <5% stop threshold needs n ≥ 59.
That is why the claim is "empty in this population, bounded above,"
never "φ = 0 universally." Expanding n with computable quantum answers
is remaining work (report §8, M4/M5). The floor-ordering gap (≈3×) is
the effect size that matters here, and it is not a borderline call.

**Q3. Your "calibrated" floor fails family transfer (0.64).**
Yes — Gate G2 is PARTIAL for exactly this reason. LOO coverage is 0.95
within the pooled population, but diatomic→hydride transfer at cov0.90
is 0.636 (Gibbs et al.: exchangeability failure needs a known density
ratio, unavailable for molecular families). Hence the report says
*empirically calibrated per population*, and Mondrian per-family floors
are exploratory (hydride coverage 0.909, diatomic 1.000, still φ=0).
No distribution-free claim is made (report §6.2, §7).

**Q4. What's novel vs LUCB / Poiani's optimal MF-BAI?**
Algorithmically, little — and the thesis says so. DRQR/SES allocation is
LUCB-like; Poiani et al. 2024 prove a *tight* instance-dependent lower
bound for unbiased multi-fidelity BAI (full targeted read). Our distinct
assumptions: *every* fidelity carries an unknown bias floor, top-k
decision-relevance is characterized exactly, output is three-state
anytime-sound, and everything is Lean-verified. Novelty claimed: the
SOTA-relative eligible-set estimand + band + census, not a new bandit
algorithm (review Theme G).

**Q5. Isn't the math trivial set inclusions?**
The inclusions are elementary — deliberately. The contribution is that
before this work the SOTA-relative eligible set had no formal definition,
no identification band, and no sharpness/floor-ordering characterization
at all. Elementary + machine-checked + empirically instantiated beats
sophisticated + unproved. Sharpness witnesses show the band cannot be
narrowed without extra assumptions (`advantage_band_sharp_*`).

**Q6. Why NEVPT2 as "SOTA"? CCSD(T) is missing for D08.**
NEVPT2(k_C) is computed for all 20 decisions and is multireference-capable
(the pilot ladder's top rung); CCSD(T) is the sensitivity comparator
(n=19, D08 excluded) — φ=0 either way. SSE17 secondary analysis shows
the best classical floored method there is also CCSD(T)-family
(cov0.90 floor 3.50 vs CASPT2 7.30), so the comparator choice does not
drive the conclusion. Floors are dated to their vintage (report §5–6).

**Q7. Basis-set error excluded — doesn't that invalidate the floor?**
It bounds the claim: Track-A truth is same-basis FCI, so floors measure
correlation-treatment error only. Real deployments add basis error to
*both* sides. SSE17 (secondary) folds basis+reference error into
published deviations and still shows classical floors below the Track-A
quantum floor — context, not a φ input. Stated as limitation (report §5).

**Q8. Hand-picked systems, not a random sample — exchangeability?**
Conceded (assumptions A2/A4). Track A was chosen pre-outcome in the pilot
for difficulty (C₂, B₂, BN near-degeneracies…), so coverage guarantees are
empirical, family-stratified diagnostics are reported, and no population
inference beyond Track A is claimed. A random/stratified decision
population is the census-expansion path (§8).

**Q9. Why should a negative result pass an MTech?**
Because the proposal pre-registered both outcomes as publishable (§0/§7.1):
empty A* against *best* classical methods is a stronger boundary statement
than weak-baseline comparisons, and it is delivered with (i) a formal
characterization of exactly when it could be non-empty (`b̂ < b^SOTA`),
(ii) exact interval bounds, and (iii) a reproducible census another
researcher can re-run on new decision populations. Gate S0 firing is a
completed project outcome per the proposal's stop rule.

**Q10. What would change your answer?**
A decision class with `b̂ < b^SOTA` at the same guarantee: active spaces
beyond classical reach (past DMRG/iQCC frontier, cf. Legeza/Hosseini)
whose margins exceed 2·b̂ while classical bounds stay large, *and* a
dynamic-correlation treatment that doesn't itself set the floor
classically (Lin et al. show the correction, not the quantum sampling,
currently does the work). Quantum-data tasks (Danaci) are a different
regime and don't count here.

**Q11. Did you actually prove the reused theorems?**
The reused corpus (QDecisionBand, FidelityLadder, ExtensionTheory,
E1Theory, Stage5Cost) is prior project work; in this thesis it is cited
by statement with a CI build (full corpus green, run 50794354529) and an
axiom audit extended to the six reused declarations used for P1/P4/P5/P6.
New CQN theorems carry their own axiom audit (standard axioms only).
Per-declaration axiom audits for the *entire* legacy corpus are remaining
work, not claimed (report Ch. 4, THEOREM_MAP CQN section).

**Q12. Literature novelty — have you really checked everything?**
No — and the thesis says so: G0 is PROVISIONAL. Searched: arXiv, OpenAlex,
Crossref, Europe PMC (pilot layer); 38 seeds verified, 33 full texts
targeted-read. Not searched: Scholar/Scopus/WoS/patents (library access
needed); Poiani-2022 proceedings text unread (META). The novelty claim is
scoped to the searched sources with that date (review §1.5, §9).

**Q13. Why didn't you just run Aim 3 on hardware?**
Gates S0 (φ_lo = 0) and S1 (no FTQC resource assumed, proposal §11) both
fire before Aim 3. Running a superiority demo with no eligible decisions
and no hardware would be theatre. Stage 1 concludes with the
resource-requirement note instead (report §7–8).
