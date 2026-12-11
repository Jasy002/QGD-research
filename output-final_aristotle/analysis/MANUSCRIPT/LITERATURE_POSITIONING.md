# FINAL LITERATURE POSITIONING (Phase 2)

**Scope and method.** 24 topic queries (all topics listed in the master prompt) were run against OpenAlex and
arXiv by `scripts/ms_literature.py` (717 records, 529 unique; `literature/topic_records.json`,
`literature/topic_summary.csv`), followed by a targeted threat screen (425 records; `literature/threat_records.json`,
`literature/threat_screen.csv`). Every cited work was verified against the Crossref or arXiv registry
(`literature/bib_verified.json`: 52/52 verified; no citation is taken from memory without registry verification).
**Limitation:** screening was at title/abstract level; full texts were not systematically reviewed; Google Scholar,
Scopus and Web of Science were not searched. Absence of a threatening paper in this screen is therefore not proof
of absence, and **no priority ("first") claim is made**.

## Close papers (threat assessment)

Threat levels: HIGH = would pre-empt the statistical construction; MODERATE = same idea in another domain or
close problem; LOW = related background.

| # | citation (registry-verified) | year | method | dataset / domain | problem | overlap with this work | difference | threat | manuscript implication |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Diquigiovanni et al., *J. Multivariate Anal.*, doi:10.1016/j.jmva.2021.104879 [diquigiovanni2022] | 2022 | split-conformal bands from the max of modulated residuals over the output coordinates | multivariate functional data | simultaneous prediction bands | calibrating a **maximum of normalised scores** to obtain simultaneous coverage — the same statistical construction as graph-max | unit = function, not formula graph; no differential energies, no certificates, no selective evaluation | **HIGH (statistical novelty)** | graph-max must be presented as an instance of known max-score calibration; no new-theory claim |
| 2 | Timans et al., arXiv:2311.10900 [maxrank2023] | 2023 | max-rank FWER correction for multiple conformal tests, exploiting positive dependence; compared with Bonferroni | generic conformal applications | multiple testing in conformal prediction | same aggregation (max) and same comparator (Bonferroni) | we find weak dependence (ICC ≈ 0.06) and **no** advantage over Bonferroni; molecular application | **HIGH (for any "better than Bonferroni" claim)** | cite; state that gains over Bonferroni depend on dependence, which is weak here (C6) |
| 3 | Dunn et al., *JASA*, doi:10.1080/01621459.2022.2060112 [dunn2023] | 2023 | conformal prediction for two-layer hierarchical (grouped) data | grouped data | valid prediction for new groups | calibration at the **group** level with group-level exchangeability | we calibrate a within-group maximum for simultaneous coverage of all group members' pairwise differences | MODERATE | cite as the basis of group-level exchangeability |
| 4 | Lee et al., arXiv:2306.06342 [lee2023hier] | 2023 | distribution-free inference with hierarchical data | hierarchical data | coverage for new groups / members | same exchangeability unit reasoning | no simultaneous-over-edges target, no chemistry | MODERATE | cite with [dunn2023] |
| 5 | Fermanian et al., arXiv:2501.11384 [fullrank2025] | 2025 | transductive conformal inference for ranks from a black-box ranker | generic ranking | prediction sets for ranks of new items | uncertainty for **orderings** | ranks among many items vs. pairwise order certificates with abstention; no approximate-vs-reference physics | MODERATE | cite in related work and positioning |
| 6 | Choi et al., arXiv:2606.15217 [ccc2026] | 2026 | weighted conformal one-sided lower bounds per candidate; advance only certified candidates | offline model-based optimisation | per-candidate certification | **certify-or-abstain** logic with conformal bounds | thresholds on single candidates under deliberate shift (importance weights); ours: pairwise differential errors, graph-level simultaneity, reference-method fallback | MODERATE | cite as the closest decision-certification analogue; do not claim the certify-or-abstain idea as new |
| 7 | Laghuvarapu et al., arXiv:2310.12033 [laghuvarapu2023] | 2023 | density-ratio weighted conformal (CoDrug) under covariate shift | drug-property data | shift-robust molecular prediction sets | molecular conformal prediction under shift | property labels, not energy differences; our density-ratio extension was vacuous (no overlap) | MODERATE | cite; explain why weighting could not be used here (C13) |
| 8 | Tursunbadalov et al., arXiv:2607.06605 [minority2026] | 2026 | shows marginal conformal under-covers minority classes; class-conditional fix | virtual-screening classification | group-wise coverage | same phenomenon as our aromatic/CH under-coverage | classification; ours: regression of differential errors | LOW–MODERATE | cite as corroborating that marginal ≠ group-wise (C11) |
| 9 | Hu et al., *Mach. Learn.: Sci. Technol.*, doi:10.1088/2632-2153/aca7b1 [hu2022mlip]; Ho et al., arXiv:2510.00721 [mlipcal2025] | 2022; 2025 | conformal / conformal-inspired calibration of MLIP uncertainties | interatomic potentials | calibrated energy/force intervals | calibrated uncertainty for molecular energies | per-structure intervals; no pairwise differences, graphs or certificates | LOW–MODERATE | cite in related work |
| 10 | Cortés-Ciriano et al., arXiv:1908.03569 [cortes2019] | 2019 | review of conformal prediction in drug discovery | bioactivity/ADMET | reliable predictions | conformal in molecular science | not energies | LOW | background |
| 11 | Pernot, *J. Chem. Phys.* 156, 114109 [pernot2022]; Pernot et al., *J. Chem. Phys.* 148, 241707 [pernot2018] | 2022; 2018 | calibration of uncertainty in computational chemistry; ECDF of absolute errors | method benchmarks | method error statistics | error statistics of approximate methods | no finite-sample conformal guarantee or decision certificates | LOW–MODERATE | background; supports our reference-relative framing |
| 12 | Simm et al., *JCTC* 12, 2762 [simm2016]; Proppe et al., *JCTC* 13, 3297 [proppe2017] | 2016; 2017 | Bayesian / bootstrap error estimation for reaction energies and property models | DFT reaction energies | systematic error estimation | error bars on energy **differences** (reactions) | model-based (not distribution-free); no graph simultaneity | MODERATE (domain) | cite; distinguish distribution-free finite-sample guarantee |
| 13 | Ramakrishnan et al., *JCTC* 11, 2087 [ramakrishnan2015]; Zaspel et al., *JCTC* 15, 1546 [zaspel2019] | 2015; 2019 | Δ-ML and multilevel correction from cheap to expensive levels | QM9 | multi-fidelity energy prediction | approximate → high-level refinement | learning corrections vs. certifying when refinement is unnecessary | LOW–MODERATE | background |
| 14 | Janet et al., *Chem. Sci.* [janet2019]; Graff et al., *Chem. Sci.* [graff2021] | 2019; 2021 | uncertainty-controlled discovery; pool-based active learning for screening | materials / docking | resource allocation under uncertainty | uncertainty-aware allocation of expensive evaluations | heuristic uncertainty, no finite-sample certificate | LOW–MODERATE | cite for the resource-allocation motivation |
| 15 | Jin et al., arXiv:2210.01408 [jin2023]; Bates et al., *Ann. Stat.* [bates2023outliers] | 2022; 2023 | conformal p-values for selection with FDR control; outlier testing | generic | selection with error control | selecting items for follow-up with guarantees | FDR over candidates vs. family-wise per graph over pairwise orders | MODERATE | cite; note alternative error criteria (FDR) as future work |
| 16 | Das et al., arXiv:2007.06436 [g4mp2bench2020] | 2020 | benchmark of G4(MP2) and DFAs vs. experimental ΔHf | 1,694 compounds | reference accuracy | G4(MP2) reliability | reference benchmark, not certification | LOW (supporting) | cite in reference-uncertainty discussion |
| 17 | Tibshirani et al. [tibshirani2019]; Cauchois et al. [cauchois2020]; Barber et al. [barber2023]; Barber et al. [barber2021limits]; Gibbs et al. [gibbs2025]; Romano et al. [romano2020]; Vovk [vovk2012] | 2012–2025 | weighted / robust / non-exchangeable / conditional conformal | generic | shift and conditional validity | our formal limits (C14) are elementary instances of these known facts | none claimed | **HIGH (for any theory-novelty claim on shift/conditional results)** | present C14 as supporting, elementary formalisations of known limits |

## Search for invalidating work — result

No indexed work found (title/abstract level) that combines (a) calibrated bounds on *differential*
approximate-vs-reference molecular energy errors, (b) formula-graph simultaneous calibration, and (c) order
certificates with reference-method fallback for selective expensive evaluation. Each component individually has
close precedent (rows 1–7, 12, 15). The defensible position is therefore **methodological integration and
application** (NOVELTY_STATEMENT.md), with no priority claim.

## Implications applied to the manuscript
* Section 2 cites rows 1–17; Section 12.2 states the positioning explicitly.
* The word "first" does not occur as a priority claim (checked by `scripts/presubmission_checks.py`).
* The Bonferroni comparison is framed against [maxrank2023]: gains require dependence; observed ICC ≈ 0.06.
