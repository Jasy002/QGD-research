# Cover letter (draft — author placeholders to complete before submission)

Dear Editors of *Quantum Machine Intelligence*,

We submit **"Calibrated Quantum Necessity: A Decision-Level Frontier for Molecular
Energy Ordering"** by Jasmine Sultana [et al. — author list TBD] for consideration as a Research Article.

**What the paper does.** Quantum-advantage claims in chemistry are usually argued
per energy against chosen baselines. We recast the question per *decision*: a
molecular ordering is advantage-eligible only if a calibrated quantum floor
certifies its sign while the best classical (SOTA) bound cannot
(2·b̂ < |g| ≤ 2·b^SOTA). We formalize this set in Lean 4 — identification band
from classical estimates with sharpness counterexamples, monotonicity, and a
floor-ordering theorem (eligibility requires b̂ < b^SOTA) — and estimate the
eligible fraction on a frozen-protocol census of 20 decisions with exact FCI
reference gaps and exact active-space quantum-model answers.

**Headline result.** The eligible set is empty in this population: the quantum
floor (6.65 kcal/mol at 95% coverage) exceeds classical floors (2.16–2.75)
about threefold, so eligibility fails by the floor-ordering theorem before any
counting (φ = 0, 95% upper bound 0.168; unchanged under all sensitivities).
Leave-one-out floor coverage is 0.95 but does not transfer across molecular
families (0.64), which we report as a calibration limitation. No quantum
hardware was used and no advantage is claimed; all quantum answers are exact
classical active-space solutions (emulated ideal QPE).

**Why it fits.** The paper contributes a reusable, falsifiable screen —
formal object + calibrated census template — that any future decision-level
advantage proposal must pass against best classical methods rather than weak
baselines, in the spirit of recent benchmarking-rigour literature
(Bowles et al. 2024; Lee et al. 2023). Reproducibility: frozen protocol,
seeded stdlib census scripts, SHA-256 manifests, and CI-verified Lean
formalization (standard axioms only) accompany the submission.

**Declarations.** [AUTHORS TO COMPLETE: competing interests, funding,
contributions, licence, repository DOI, AI-use statement.]
The work has not been published elsewhere and is not under consideration by
another journal. (Prior pilot/QGD-Δ work is cited as preliminary work;
no text or results are duplicated.)

Sincerely,
Jasmine Sultana [corresponding author TBD], on behalf of all authors
Department of Computer Science, Vidyasagar University · [EMAIL TBD] · [ORCID TBD]
