# Q1-040 - Cover letter draft

> **DRAFT - placeholders in brackets must be completed by the authors before submission.**

---

Dear Editors of *Quantum Machine Intelligence*,

We submit the manuscript **"Quantum Graph-Dynamics Δ-Learning for Certified Isomer Energy Ordering: A
Matched-Control Empirical Evaluation"** by [AUTHOR NAMES] for consideration as a Research Article.

**What the paper does.** We evaluate a quantum-derived graph-dynamics representation (QGD-Δ) inside an unchanged
split-conformal certification procedure for molecular isomer energy ordering. On a held-out QM9 test split
(181 formula groups, 1,534 isomer pairs; all quantum features obtained by exact classical simulation, no quantum
hardware), the correction increased certified pairs from 287 to 352 (+65; exact sign-flip Holm-adjusted
p = 4.39 × 10⁻⁶).

**Why we believe it fits the journal.** The central finding is negative and, we think, useful: the gain is
**not attributable to the quantum interaction component**. A mean-field approximation of the same Hamiltonian
certified 358 pairs (difference −6, p = 0.622), interaction-off and classical learners certified more, the result
does not survive training-draw resampling under the pre-specified selection rule, and it degrades under finite
shots. The paper contributes a decision-level, matched-control evaluation template for quantum machine learning
in molecular screening and documents where a quantum-specific benefit is absent. It makes no claim of quantum
computational advantage.

**Reproducibility.** A reproducibility package in the companion repository re-derives the reported numbers from
stored artifacts, with an evidence registry that stops the manuscript build on any disagreement, and the
manuscript's tables and figures are script-generated.

**Declarations.** [AUTHORS TO COMPLETE: competing interests, funding, data availability, author contributions,
licence.] The work has not been published elsewhere and is not under consideration by another journal.

Thank you for considering our submission.

Sincerely,
[CORRESPONDING AUTHOR], on behalf of all authors
[AFFILIATION] · [E-MAIL] · [ORCID]

---

## Notes for the authors (not part of the letter)

- Fill every bracket; do not claim data availability until the repository DOI/licence exist (Q1-016, Q1-026).
- If the title changes to "Ranking", update it here and in the manuscript together.
