# EXTENSION_LITERATURE_AUDIT (Part III; repeated against the final formulation in Part XX → EXTENSION_NOVELTY_AUDIT.md)

## 0. Method and access limitations

* **Script:** `scripts/ext_literature.py`, run on 2026-09-28.
* **Targeted verification:** 49 key works were queried on arXiv (title search) and OpenAlex. **All 49 were
  matched** (token overlap ≥ 0.75). The returned record and abstract are stored in `literature/key_papers.json`.
* **Topic search:** 28 queries (the 24 topics of Part III plus 4 final-formulation queries) on arXiv and OpenAlex,
  10 records per query and source. This gave 466 records and 404 unique titles (`literature/topic_search.json`,
  `literature/topic_summary.csv`).
* **Earlier stages** screened 1,144 records (`literature/`, `analysis/S2`, `analysis/FINAL/results/literature_final*`).
* **Access limitation (explicit):** only titles and **abstracts** were retrieved programmatically. No full text was
  downloaded or read in this stage. Google Scholar, Scopus and Web of Science were not accessible. In the records
  below, statements that go beyond the retrieved abstract are marked **[beyond abstract]**. They reflect standard,
  widely taught content of these papers, but were **not** re-checked against the full text in this stage.
* **Topic-search outcome for the final formulation:** the queries "conformal prediction isomer energy", "conformal
  prediction pairwise differences ordering certification", "conformal prediction semiempirical quantum chemistry"
  and "hierarchical conformal prediction groups max score" returned no record on conformal certification of
  molecular energy orderings (0–7 arXiv hits, all off-topic; OpenAlex hits off-topic). This agrees with the earlier
  stages. **Absence of evidence in two indexes is not evidence of absence.**

## 1. Records of closely related work

Each record gives: **P** problem · **O** mathematical object · **A** assumptions · **G** guarantee · **Cal**
calibration · **Sh** shift treatment · **Gr** graph structure · **D** decision objective · **Ref** reference
uncertainty · **Dom** domain · **Overlap** / **Difference** with this project.

### 1.1 Conformal foundations

**Vovk, Gammerman & Shafer 2005 (book); Papadopoulos et al. 2002 (inductive/split CP); Lei et al. 2018.**
**P** distribution-free prediction sets · **O** conformal quantile of exchangeable scores · **A** exchangeability ·
**G** marginal coverage ≥ 1−α · **Cal** split / full conformal · **Sh** none · **Gr** none · **D** none · **Ref** none
· **Dom** general. **Overlap:** the frozen threshold is a split-conformal quantile (of graph maxima). **Difference:**
none at the level of the method; the project applies it.

### 1.2 Shift (G1)

**Tibshirani, Barber, Candès & Ramdas 2019 — Conformal prediction under covariate shift.** **P** coverage when
covariates shift · **O** weighted conformal quantile · **A** known or accurately estimated likelihood ratio; same
`Y|X` (from abstract) · **G** finite-sample coverage under covariate shift / weighted exchangeability · **Cal**
weighted quantile with test point mass [beyond abstract] · **Sh** covariate shift · **Gr/D/Ref** none · **Dom**
general. **Overlap:** B_w is exactly this method at graph level. **Difference:** none in the method. The finding
here is that support overlap fails for X1/X3, so the method is vacuous.

**Barber, Candès, Ramdas & Tibshirani 2023 — Conformal prediction beyond exchangeability.** **P** coverage under
drift / non-exchangeability · **O** weighted quantiles; coverage gap bounded by TV-type terms [beyond abstract] ·
**A** none for validity of the bound · **G** coverage ≥ 1−α − (weighted TV gap) · **Sh** arbitrary, quantified ·
**Dom** general. **Overlap:** frozen `coverage_transfer` and B_tv are special cases of this logic. **Difference:**
none.

**Cauchois, Gupta, Ali & Duchi 2020/2024 — Robust validation.** **P** coverage for all test laws in an f-divergence
ball · **O** robust conformal quantile · **A** exchangeable training data; ball radius estimated · **G** (near)
valid coverage over the ball · **Sh** f-divergence ball · **Dom** general. **Overlap:** B_tv (TV ball, assumed
radius). **Difference:** none. Here the radius is assumed, not estimated.

**Aolaritei, Wang, Zhu, Jordan & Marzouk 2025 — Conformal prediction under Lévy–Prokhorov distribution shifts.**
**P** robustness to local and global perturbations · **O** LP ambiguity sets propagated to the score; worst-case
quantile · **A** LP radius parameters · **G** valid intervals under LP shift, linking parameters to width and level
(abstract) · **Sh** LP ball · **Dom** general. **Overlap:** the candidate "`d_cal + Δ_shift`" form is exactly the LP
form (`q_{1−α+ρ} + ε`, [beyond abstract]). Lean `shift_coupling_coverage` is its elementary coupling version.
**Difference:** none. **This kills the novelty of any "shift-aware certification theorem" (T1).**

**Podkopaev & Ramdas 2021 (label shift); Gibbs & Candès 2021 (adaptive conformal inference, online shift);
Ai & Ren 2024 "Not all distributional shifts are equal" (title-level only).** **Overlap:** alternative shift models.
**Difference:** online / label-shift settings do not match batch deployment on new formulas. No component was built
on them.

### 1.3 Conditional / group validity (G2)

**Vovk 2012 — Conditional validity of inductive conformal predictors; Lei & Wasserman 2014; Foygel Barber, Candès,
Ramdas & Tibshirani 2021 — The limits of distribution-free conditional predictive inference.** **P** conditional
coverage · **O** training- and object-conditional validity; impossibility of pointwise conditional coverage
[beyond abstract for the exact statements] · **G** impossibility (pointwise); Mondrian group validity (Vovk) ·
**Dom** general. **Overlap:** EXTENSION_IMPOSSIBILITY #1; C_comp / C_size are Mondrian predictors. **Difference:**
none.

**Gibbs, Cherian & Candès 2023/2025 — Conformal prediction with conditional guarantees.** **P** interpolate between
marginal and conditional validity · **O** coverage over a class of covariate shifts; exact finite-sample coverage for
finite-dimensional classes, for example pre-specified subgroups (abstract) · **Overlap:** the strongest feasible
relaxation for G2. **Difference:** not implemented. For disjoint groups it reduces to Mondrian [beyond abstract].

**Romano, Barber, Sabatti & Candès 2020 (equalized coverage); Jung, Noarov, Ramalingam & Roth 2023 (batch
multivalid CP).** **P** group-wise coverage (disjoint / overlapping groups) · **Overlap:** group validity.
**Difference:** none relevant.

### 1.4 Hierarchical / grouped exchangeability (closest to the graph-level unit)

**Dunn, Wasserman & Ramdas 2022 — two-layer hierarchical models; Lee, Barber & Willett 2023/2026 — inference with
hierarchical data.** **P** conformal prediction when observations come in groups · **O** group-level
exchangeability; pooling / subsampling; second-moment coverage (abstracts) · **A** hierarchical exchangeability ·
**G** coverage for a new group (or a new observation in a group) · **Gr** groups (not pairwise graphs) · **Dom**
general, medical. **Overlap:** the frozen method's exchangeable unit is the *formula graph* (a group of edges), and
its max-over-group score is a simultaneous version of group-level conformal calibration. **Difference:** the
frozen method certifies *pairwise sign decisions on all edges of a new group simultaneously* via the max score. The
extension adds nothing here.

### 1.5 Multiple outputs, simultaneity, graphs (G5)

**Messoudi, Destercke & Rousseau 2021 (copula-based multi-target CP); Stankevičiūtė et al. 2021 (conformal
time-series forecasting, Bonferroni over horizons) [beyond abstract].** **Overlap:** simultaneous coverage over
several outputs; Bonferroni vs dependence-aware calibration. **Difference:** targets are output vectors, not
pairwise order decisions. The present negative finding (no dependence gain) is data-specific.

**Huang, Jin, Candès & Leskovec 2023 (conformalized GNN); Clarkson 2023 (node classification); Marandon 2024
(conformal link prediction with FDR control).** **P** conformal inference on graphs (nodes / edges) · **Gr**
network graph; dependence handled (Marandon: FDR for edge discovery) · **Overlap:** edge-level decisions on a graph
with dependence. **Difference:** the network is the data object there. Here the "graph" is a comparison graph of
isomers, and the units of exchangeability are whole graphs. Marandon controls FDR, whereas this project controls a
family-wise (any-wrong) risk.

**Holm 1979; Genovese, Roeder & Wasserman 2006 (p-value weighting); Westfall & Young 1993 (max-T, book, not
queried).** **Overlap:** union bound, weighted Bonferroni (F_bf), max-statistic calibration (the frozen max score).
**Difference:** none.

### 1.6 Risk control, selection, abstention, deferral, decisions (G4, G7)

**Bates et al. 2021 (RCPS); Angelopoulos et al. 2022 (conformal risk control); Angelopoulos et al. 2021/2025 (Learn
then Test).** **P** calibrate a decision parameter to control a risk · **O** monotone-risk calibration; multiple
testing over parameters · **Overlap:** "certify iff gap > bound" with risk = any wrong certificate in a graph can
be cast as risk control of a monotone family [beyond abstract]. **Difference:** none in the method.

**Jin & Candès 2023 — Selection by prediction with conformal p-values; Bates et al. 2023 — conformal p-values for
outliers.** **P** screening with FDR control using conformal p-values (drug discovery is a stated application) ·
**Overlap:** decision-relevant screening with conformal guarantees. F_adapt uses conformal p-values. **Difference:**
FDR over selected units vs family-wise risk over pairwise orders. Their theory explains why post-selection
allocation needs care; T5b is the elementary family-wise counterpart.

**Geifman & El-Yaniv 2017; El-Yaniv & Wiener 2010 (selective classification); Madras et al. 2018; Mozannar & Sontag
2020 (learning to defer).** **P** abstain / defer to an expert under risk or coverage constraints · **Overlap:**
CERTIFY vs ABSTAIN→reference is a selective / deferral decision. **Difference:** those works learn the rejector.
Here the rejector is fixed by a calibrated bound. No learned rejector was proposed, because E-type scores failed.

**Lekeufack et al. 2023 (conformal decision theory); Kiyani, Pappas & Hassani 2025 (decision-theoretic foundations
of CP).** **P** calibrate decisions directly; optimal prediction sets for risk-averse agents (abstracts) ·
**Overlap:** G4 framing. **Difference:** general theory. The project's decision problem is trivial given the bound
(T5a).

### 1.7 Molecular / quantum-chemistry uncertainty (G3, G8)

**Cortés-Ciriano & Bender 2019 (CP in drug discovery); Hirschfeld et al. 2020; Busk et al. 2022 (calibrated UQ for
molecular properties); Hu et al. 2022 (conformal UQ for ML interatomic potentials); Janet et al. 2019 (uncertainty
metric in chemical discovery).** **P** UQ for per-molecule property predictions · **Overlap:** conformal /
calibrated molecular UQ. **Difference:** per-molecule properties and ML models, not certified *orderings* of
isomer pairs of a quantum-chemical method against a reference.

**Pernot 2022 (calibrated UQ in computational chemistry); Pernot & Savin 2018 (ECDF of absolute errors); Proppe &
Reiher 2017; Simm & Reiher 2016 (systematic error estimation for reaction energies).** **P** error statistics and
UQ for quantum-chemistry methods against references · **Ref** reference quality discussed · **Overlap:**
method-error statistics relative to a reference; Simm & Reiher treat reaction-energy (difference) errors.
**Difference:** no finite-sample, graph-level simultaneous certification of orderings. These works also do not
give a calibrated reference-error bound usable here.

**Ramakrishnan et al. 2015 (Δ-ML); Zaspel et al. 2019 (multi-level combination); Graff et al. 2021 (pool-based
active learning for virtual screening).** **P** multi-fidelity learning / budgeted screening · **Overlap:** G6
(budget allocation of expensive calculations). **Difference:** no statistical certification of decisions.

**Bannwarth, Ehlert & Grimme 2019 (GFN2-xTB); Goerigk et al. 2017 (GMTKN55); Ramakrishnan et al. 2014 (QM9).**
Sources of the approximate method and data. No overlap in method.

## 2. Consequences for the extension candidates

| candidate | equivalent prior work | outcome |
|---|---|---|
| shift-aware certification theorem (T1) | Tibshirani 2019; Barber 2023; Cauchois 2020; Aolaritei 2025 | known; only the impossibility and the elementary coupling bound are stated, not claimed as new |
| conditional chemical coverage theorem (T2) | Vovk 2012 (Mondrian); Foygel Barber 2021; Gibbs 2023 | known |
| reference composition theorem (T3) | triangle inequality + union bound (textbook) | known and elementary |
| graph-dependent risk theorem (T4) | Bonferroni / max-T; hierarchical conformal | known; negative empirical finding |
| decision-constrained certification (T5) | risk control, LTT, selective classification, conformal p-value selection | trivial within the framework; adaptive allocation invalid |
| "Risk-Aware Certification Graph" (Part XII) | = conformal risk control + Mondrian + robust CP + selective deferral | **name discarded**; no unified framework retained |
