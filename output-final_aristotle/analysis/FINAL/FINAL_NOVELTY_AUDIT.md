# FINAL_NOVELTY_AUDIT — last targeted literature audit

## 1. Search performed in this stage (`scripts/final_literature.py`; raw records `results/literature_final.json`)
* **Queries:** 15 targeted queries covering the brief's list:
  * molecular energy ordering;
  * differential error / error cancellation between isomers;
  * conformal prediction in molecules and quantum chemistry;
  * simultaneous / graph / group-conditional conformal calibration;
  * formula-level calibration;
  * conservative molecular comparison;
  * certified ranking;
  * uncertainty-aware screening;
  * decision-relevant uncertainty;
  * adaptive expensive evaluation and multi-fidelity active learning;
  * Bonferroni vs max-statistic simultaneous coverage.
* **Sources:** OpenAlex, Crossref, arXiv, Europe PMC and Semantic Scholar, 25 records per query.
* **Returned:** 1,050 records, 914 unique titles (`results/literature_final_summary.csv`).
  * Semantic Scholar rate-limited 14 of its 15 queries (HTTP 429), and OpenAlex rate-limited 2.
  * Google Scholar, Scopus and Web of Science were **not** searched (no API access).
* **Screening:** titles only, by keyword filter plus reading. **No full text** was read in this stage. Earlier
  stages screened about 1,050 (S1) and 1,144 (S2) records and read about 25 abstracts (S1); see `literature/`.

## 2. Closest retrieved work (titles screened in this stage; earlier stages in `literature/`)
| theme | examples retrieved | relation to this work |
|---|---|---|
| conformal prediction for molecular properties | "Conformalized Graph Learning for Molecular ADMET Property Prediction …" (JCIM); "Conformal Drug Property Prediction with Density Estimation under Covariate Shift" (2023); "Reliable Molecular Retrieval from Mass Spectra Using Conformal Prediction" (JCIM) | per-molecule property intervals; not differential isomer-order certification |
| group / simultaneous conformal | "Group-weighted conformal prediction" (EJS 2026); "Blockwise Joint Conformal Prediction for Simultaneous Multi-Component …"; "Subset-Simultaneous Conformal Inversion …"; earlier stages: max-score simultaneous conformal and new-group conformal (Diquigiovanni et al.; Dunn, Wasserman & Ramdas; Lee, Barber & Willett) | **the statistical mechanism used here is established** |
| quantum-chemistry uncertainty | "Molecule-Specific Uncertainty Quantification in Quantum Chemical Studies" (2021); "Estimating Systematic Error and Uncertainty in Ab Initio Thermochemistry (ATOMIC)"; "Uncertainty Quantification for In Silico Chemistry" (Chem. Rev. 2026) | reference- and method-error estimation; not graph-calibrated order certification |
| adaptive / multi-fidelity screening | "Accelerating high-throughput virtual screening through molecular pool-based active learning" (2021); multi-fidelity transfer learning with DFTB baselines | adaptive expensive evaluation; no simultaneous validity guarantee on pairwise decisions |
| error cancellation in relative energies | connectivity-based hierarchy for thermochemistry; isodesmic schemes | error cancellation is well known; calibrating it for order certificates was not found |

No retrieved title combines the following in one method:
* calibrated differential-error bounds;
* formula-level graph calibration;
* order certificates relative to a stated reference, with reference fallback.

Title screening cannot exclude that such work exists. **A "first" claim is not supported.**

## 3. Classification
**D. New application / methodological adaptation.**

Justification:
* The statistical core is established:
  * split conformal and max-score simultaneous calibration over groups;
  * Bonferroni as a baseline;
  * exchangeability-based coverage.
* The final stage shows that Bonferroni matches the maximum-score step on the external benchmark
  (FINAL_BASELINE_COMPARISON §3). The combination therefore yields no technical property beyond its established
  parts, which rules out C.
* The Lean theorems formalize standard arguments; they are not new mathematics (not A).
* There is no new statistical method (not B).
* It is more than E (incremental application). The decision problem — certify isomer orderings relative to
  G4(MP2) from calibrated differential bounds on a fixed similarity graph, with expensive fallback — and its
  machine-checked guarantee chain were not found in the retrieved literature. The work also carries its own
  empirical negative results: per-edge conformal is not graph-safe; certificates are reference-relative;
  non-benzenoid and strained-cage failure classes; maximum-score ≈ Bonferroni.

**Limitations of this audit:**
* titles only;
* rate-limited sources;
* no Google Scholar, Scopus or Web of Science;
* the novelty statement is relative to what was retrieved.
