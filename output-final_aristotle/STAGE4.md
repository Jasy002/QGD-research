# DRQR Stage 4: research-problem discovery and selection

**Scope.** This stage is about choosing a research problem. It contains no abstract, introduction,
manuscript, paper title, implementation or numerical results.

**Status legend.**

| Label | Meaning |
|---|---|
| **LEAN** | Machine-checked in this repository, with no `sorry` and only standard axioms |
| **HAND** | Argued on paper here, not machine-checked |
| **STD** | A standard textbook fact, cited rather than re-proved |
| **OPEN** | Not established |

Lean names refer to `RequestProject/*.lean`. The Stage-4 results are in `RequestProject/Stage4.lean`,
namespace `DRQR.Stage4`.

**Evidence base.** The Stage-4 literature search is logged in `literature/`:

| Source | Script | Records | Notes |
|---|---|---|---|
| Crossref + Europe PMC | `stage4_search.py` | 836 unique | 77 queries. Crossref indexes IEEE, ACM, APS, AIP, ACS, RSC, Springer, Elsevier, Wiley, INFORMS, SIAM, IOP and others. Europe PMC covers PubMed, bioRxiv and ChemRxiv. |
| OpenAlex | `openalex_search.py` | 192 unique | 65 queries. The second pass was cut off by the API rate limit, and the log marks the failed queries. |
| arXiv | `arxiv_search_stage4.py`, `arxiv_search_stage4b.py` | about 237 | 50 targeted "kill" queries |
| arXiv, Stage 3 | earlier scripts | 432 | Earlier batches |

Screening depth: every retrieved title was screened, and about 30 Stage-4 abstracts were read (quoted
where used). **No full text was read in Stage 4.** Google Scholar, Scopus and Web of Science could not
be queried by script. Patents were not searched. Section AE records these limits claim by claim.

---

# A. CURRENT DRQR DIAGNOSIS

**What DRQR is (verified).** A certification layer for top-k selection from interval estimates in
which every fidelity level carries an *absolute* bias bound `|b_{i,m}| ≤ B_m`. Its verified results:

* exact certification condition (#4);
* bias-floor converse and sufficiency (#5–#10);
* three-state δ-correct anytime rule (#11);
* per-candidate cost `B₀ + 4Φᵢ` for an abstract run (#18);
* a negative result: synchronised multi-fidelity schedules admit no constant-factor oracle bound (#20).

**Diagnosis (Stage 4).**

1. **The mechanism is not new.** It is LUCB / successive elimination on intervals widened by a known
   bias bound (Stage 3, C.5). Nothing in Stage 4 changes this.
2. **"Decision-relevant, not accuracy-relevant" quantum estimation is now published territory.**
   *Decision Kernels for Quantum Error Mitigation* (arXiv 2607.02888, 2026; abstract read):
   * proves that shift-invariant decisions (argmin, ranking, **top-k filtering**) depend only on gaps;
   * shows that the decision kernel is the pullback of *shared device noise* through the mitigation map;
   * proves a fixed-allocation converse.

   This takes the strongest *motivational* claim of DRQR.
3. **The unidentifiability of common-mode error is also published.** Two 2026 preprints (abstracts
   read) make the same point in two different fields:
   * RBFE networks: *What Cycle Closure Can and Cannot See in a Relative Binding Free Energy Network*
     (Polomoshnov, ChemRxiv 10.26434/chemrxiv.15007931). The per-ligand ("gradient") part of the error
     "biases the affinities and is invisible to any statistic computed from the network's own values,
     at any magnitude".
   * LLM evaluation: *Evaluator Ensembles Under Reward Hacking* (arXiv 2608.08002). "Common-mode error
     is not identifiable from internal judge scores alone."
4. **DRQR's bias model is misspecified for its own application.** The dominant empirical structure of
   computational-chemistry error is **partial cancellation between similar systems**. Examples:
   * relative binding free energies of congeneric series;
   * isodesmic / connectivity-based-hierarchy schemes (Collins et al., JPCA 2018,
     10.1021/acs.jpca.7b12202);
   * homodesmotic VQE reaction energies with small active spaces (arXiv 2603.12737: "favorable error
     cancellation within the homodesmotic framework").

   DRQR's absolute-bias floor `2(bᵢ + bⱼ)` ignores this entirely. It is **pessimistic exactly where
   screening decisions are made** (close analogues near the cut-off), and it cannot express *why* a
   cheap level can suffice for some comparisons and not for others.
5. **The quantum component is still interchangeable** with any biased estimator (Stage 2/3
   quantum-necessity audit).

**Verdict.** DRQR as it stands is a correct, formally verified, modest methods contribution (novelty
level N2, with a narrow N5 element: the exact all-levels-biased threshold). It is **not** a Q1-strength
research problem. Its mathematics is reusable (Section B). Its *bias model* is the part that must change.

---

# B. COMPLETE RESEARCH ASSET MAP

Classes: **A** foundational; **B** useful but incremental; **C** already well covered by prior
literature; **D** a building block for a new problem.

| Existing asset | Mathematical value | Algorithmic value | Quantum value | Molecular value | Class | Reusable in the Stage-4 direction? |
|---|---|---|---|---|---|---|
| Certification condition (#4, `worstCaseCertified_iff_pairwise`) | exact pairwise criterion | stopping rule | none | none | B/C | Yes. It is the special case of the certification graph with only absolute edges. |
| Bias-floor impossibility (#5–#7) | clean two-point converse | defines the UNRESOLVED region | none | none | C (technique) / D | Yes. The Stage-4 pair converse (`pair_reversal`) generalises it to differential bounds. |
| Three-state certification (#11) | union bound | anytime labels | none | none | C | Yes. Extended to four states (MODEL-VIOLATION). |
| Anytime δ-correctness (`certified_labels_anytime`) | standard | needed | none | none | C | Yes, unchanged. It is the probabilistic wrapper of the new certificates. |
| Interval/score-box reasoning (`canFlip_iff_ambiguous`) | exact for independent intervals | ambiguity set | none | none | B | Partly. It is **false for joint evidence** (`ambiguous_not_canFlip_joint`), which is precisely the Stage-4 setting. |
| Whole-run cost bound (#18) | doubling trick | per-candidate budget | none | none | C | Partly. It still applies per evaluation node, but the planning problem is new. |
| Adaptive overhead γ²/(γ−1) (#15) | elementary | schedule design | none | none | C | Yes |
| Fidelity–shot crossover (#23) | elementary | level choice | weak (bias vs. variance of QEM) | none | B | Yes, as a within-node sub-routine |
| Top-k structure (inclusive ties, shift invariance) | useful | — | none | protein term cancels (`binding_rank_protein_invariant`) | B/D | **Yes.** Shift invariance is the seed of cancellation. |
| Binding-energy error propagation (3ε; ranking caveat) | elementary | — | none | correct error bookkeeping | B | Yes. It is the first instance of cancellation: the shared protein term. |
| Quantum-estimator interpretation (shot noise + bias) | none new | — | the application layer | — | C | Only as the application |
| Multi-level negative result (#20) | a legitimate negative result | shows the limits of synchronised schedules | none | none | D | **Yes.** It motivates *coupled* planning. |
| Lean formalization (≈3,500 lines + Stage 4) | high: correctness guarantee | — | — | — | A (for rigour) | Yes |

**Summary.** Nothing in DRQR is wasted, but nothing in it is a new problem either. The reusable
core is the two-point converse, the anytime wrapper and shift invariance. The part to discard is
the claim that absolute per-candidate bias bounds are the right primitive.

---

# C. LITERATURE WHITE-SPACE MAP

## C.1 New Stage-4 records (in addition to the 30 coded in STAGE3.md C.2)

Every record below was retrieved in Stage 4. "Read" means that the abstract was read; no full text
was read.

| # | Title (year, venue, id) | Authors (first) | Exact problem | Relevance / overlap with Stage-4 candidates | Read |
|---|---|---|---|---|---|
| S1 | Decision Kernels for Quantum Error Mitigation (2026, arXiv 2607.02888) | Scavino | finite-shot QEM for downstream decisions (argmin, ranking, top-k) | **Kills** "decision-aware QEM" and "common-mode cancels at the decision level" as quantum novelty. Fixed allocation, Gaussian; no worst-case bias class, no multi-level bridging, no planning. | abstract |
| S2 | What Cycle Closure Can and Cannot See in an RBFE Network (2026, ChemRxiv 10.26434/chemrxiv.15007931) | Polomoshnov | what network consistency checks can detect (HodgeRank decomposition), measured on 1145 edges | **Kills** "identify per-ligand bias from a single-method network". It supports the premise that decision certification needs *external structural bounds* or *cross-level* information. | abstract |
| S3 | Evaluator Ensembles Under Reward Hacking (2026, arXiv 2608.08002) | — | common-mode error in judge ensembles | Common-mode unidentifiable from internal scores; covariance geometry. Kills "common-mode identification" as a new theorem. | abstract |
| S4 | Optimal Measurement Network of Pairwise Differences (2019, JCIM 10.1021/acs.jcim.9b00528) | H. Xu | choose which pairwise differences to compute (FEP) to minimise covariance | **Closest design prior**: variance-optimal pair selection. It does not treat worst-case bias, decisions or multiple fidelities. | title |
| S5 | Optimal designs for pairwise calculation: FEP (2019/20, J. Comput. Chem. 10.1002/jcc.26095) | Q. Yang et al. | optimal experimental design of FEP pairs for prediction precision | Same as S4 (variance, WLS) | abstract |
| S6 | Precise binding free energy calculations … optimal measurement network (2021, JCTC 10.1021/acs.jctc.1c00703) | P. Li et al. | application of S4 | variance design | title |
| S7 | Data-driven generation of perturbation networks for RBFE (2022, ChemRxiv / Digital Discovery) | — | learn RBFE network design | heuristic, no guarantees | abstract |
| S8 | The maximal and current accuracy of rigorous protein–ligand binding free energy calculations (2023, Commun. Chem.; preprint 10.21203/rs.3.rs-2179899) | G. Ross et al. | largest public FEP benchmark + experimental reproducibility | **Dataset candidate** and an empirical bias source | abstract |
| S9 | Probabilistic performance estimators for computational chemistry methods: systematic improvement probability and ranking (2020, JCP 10.1063/5.0006204) | Pernot, Savin | ranking of *methods* under benchmark uncertainty | Different object (ranks methods, not candidates); uses error correlation | abstract |
| S10 | Systematic Error Estimation for Chemical Reaction Energies (2016, JCTC 10.1021/acs.jctc.6b00318) | Simm, Reiher | Bayesian DFT error estimation | a source of calibrated bias bounds | title |
| S11 | Accurate Thermochemistry for Organic Cations via Error Cancellation (CBH) (2018, JPCA 10.1021/acs.jpca.7b12202) | Collins, …, Raghavachari | error-cancelling reaction schemes | chemistry evidence for cancellation | title |
| S12 | Reaction-level consistency within VQE: homodesmotic ring strain (2026, arXiv 2603.12737) | Roy, Sarkar, Tewari | active-space choice for reaction energies on VQE | **quantum** evidence that small active spaces suffice through cancellation | abstract |
| S13 | Optimization of Richardson extrapolation for QEM (2022, PRA 10.1103/physreva.106.062436) | Krebsbach, Trauzettel, Calzona | node/shot optimisation for ZNE | kills "bias–variance-optimal ZNE design" as new | title |
| S14 | Direct analysis of zero-noise extrapolation (2025, Quantum 10.22331/q-2025-11-14-1909) | Mohammadipour, Li | ZNE bias/variance bounds, sample complexity | same as S13 | abstract |
| S15 | Optimal inference in a class of regression models (2018, Econometrica 10.3982/ecta14434; SSRN 2017) | Armstrong, Kolesár | bias-aware minimax CIs over convex bias classes | kills the "extrapolation-certified decisions" math core (minimax linear under a bias class) | title |
| S16 | Statistical estimation and optimal recovery (1994, AoS 10.1214/aos/1176325367) | Donoho | minimax linear estimation of linear functionals | same as S15 | title |
| S17 | Predicting the output from a complex computer code when fast approximations are available (2000, Biometrika 10.1093/biomet/87.1.1) | Kennedy, O'Hagan | autoregressive multi-fidelity GP | Bayesian multi-fidelity competitor, but the top level is treated as the target | title |
| S18 | Multi-Fidelity BAI (NeurIPS 2022, 10.52202/068431-1298); Optimal MF BAI (NeurIPS 2024, 10.52202/079017-3874) | Poiani et al. | MF best-arm identification | top fidelity exact (Stage 2) | title |
| S19 | Active ranking from pairwise comparisons (2019, AoS 10.1214/18-aos1772) | Heckel, Shah, Ramchandran, Wainwright | active ranking, unbiased comparisons | comparison-based ranking without bias floors | title |
| S20 | Top-k queries on uncertain data (SIGMOD 2009, 10.1145/1559845.1559886); Certain and possible answers for ranking (PVLDB 2023, 10.14778/3583140.3583151) | Ge et al.; Feng, Glavic, Kennedy | certain/possible top-k over uncertain tuples | **the "decision identifiability set" concept exists** in databases | title |
| S21 | Robust ordinal regression in preference learning and ranking (2013, Mach. Learn. 10.1007/s10994-013-5365-4) | Corrente, Greco, Kadziński, Słowiński | necessary vs. possible preference relations | same concept in MCDA | title |
| S22 | Using CRN with selection procedures (2016, Crafts of Simulation Programming); CRN in quantum trajectories (2026 preprint 10.20944/preprints202608.2297) | — | common random numbers in R&S | *variance* cancellation by pairing is classical | abstract (S22b) |
| S23 | Quantum Gambling: best-arm strategies for generator selection in ADAPT-VQE (2026, JCTC 10.1021/acs.jctc.6c00568) | Huang, Izmaylov | BAI to save quantum measurements | as Stage 3 #21, now published | title |
| S24 | Human-Anchored Inference for Ranking New Models with LLM Judges (2026, arXiv 2609.19599) | Zhou et al. | infer the human-reference score from biased judges with a learned bias function | biased-proxy ranking, semiparametric, **statistical** (not worst-case), single proxy | abstract |
| S25 | MultiXC-QM9 (2023, Sci. Data 10.1038/s41597-023-02690-2) | Nandi, Vegge, Bhowmik | multi-level QC energies on QM9 | **dataset candidate** for the premise test | title |
| S26 | GMTKN55 (2017, PCCP 10.1039/c7cp04913g) | Goerigk et al. | benchmark of reaction energies for many methods | **dataset candidate** | title |
| S27 | A hybrid quantum computing pipeline for real world drug discovery (2024, Sci. Rep. 10.1038/s41598-024-67897-8); Prioritizing quantum computing use cases in drug discovery (2025, Drug Discov. Today 10.1016/j.drudis.2025.104323) | Li et al.; Kovyrshin et al. | quantum pipelines for drug discovery | application context; no certification | title |

Classical references cited from memory and **not re-checked in Stage 4**:
* HodgeRank (Jiang, Lim, Yao, Ye 2011), cited by S2;
* Δ-machine learning (Ramakrishnan et al. 2015);
* knowledge gradient (Frazier, Powell, Dayanik 2008);
* Pareto-front bandits (Auer et al. 2016);
* conformal selection (Jin & Candès 2023);
* difference constraints / Bellman–Ford (standard textbooks).

## C.2 White-space map

| Research area | Solution maturity | Remaining gap | Math gap? | Algorithmic gap? | Quantum gap? | Molecular gap? |
|---|---|---|---|---|---|---|
| Fixed-confidence top-k / BAI, unbiased | saturated | none | no | no | no | no |
| BAI under bias / contamination / misspecification | mature for best-arm (Mukherjee 2021; Yang 2025; Ao 2026) | top-k with *structured, partially shared* bias | small | small | no | no |
| Multi-fidelity BAI | mature, but the top level is always exact | all levels biased (DRQR, modest); **levels with cross-candidate bias structure** | **yes** | **yes** | weak | yes |
| Decision-aware QEM | opened in 2026 (S1) | adaptive / worst-case / multi-level versions | some | some | **taken at the motivational level** | no |
| Common-mode error | identifiability negative results exist (S2, S3) | using *bounded* differential error for decisions | yes (bridging, planning) | yes | medium (epoch noise) | yes |
| Pairwise-difference network design (FEP) | variance-optimal designs exist (S4–S7) | **worst-case bias + decision objective + multiple levels** | **yes** | **yes** | none | **yes** |
| Partial identification / certain answers | mature concept (S20, S21, econometrics) | its structure under multi-level cancellation classes | some | some | no | no |
| Bias-aware minimax inference | mature (S15, S16) | experimental-design + decision version | small | small | ZNE design already studied (S13, S14) | no |
| Multi-fidelity Bayesian optimisation / active learning in chemistry | mature, heuristic | guarantees | little | little | no | no |
| Pareto identification (bandits) | developing | biased-objective Pareto certification | some | some | no | some |
| VOI / knowledge gradient | mature | worst-case bias version | little | little | no | no |
| Chemical-space generative search | active, empirical | certification of search conclusions | unclear | unclear | no | yes (empirical) |

**Apparent gaps that are search artefacts.**
* "Decision identifiability" exists as *certain/possible answers* (S20), *necessary relations* (S21)
  and *identified sets*.
* "Common-mode cancellation" exists as *CRN* (S22) and *decision kernels* (S1).
* "Fidelity routing" exists as *multi-fidelity BAI* and *HTVS pipeline design* (Woo et al. 2021, Stage 3 #27).

**Genuine-looking white space** (not found in any retrieved record): **worst-case certification of a
selection decision when (i) no level is exact, (ii) each level's bias is only partially shared across
candidates, with a similarity-dependent bound, and (iii) the analyst chooses which (candidate, level)
evaluations to run.**
* The variance analogue exists (S4–S6).
* The single-level unidentifiability exists (S2, S3).
* The absolute-bias analogue is DRQR.

---

# D. 40+ CANDIDATE RESEARCH QUESTIONS

N-level = realistic novelty level after the kill tests (Section 5 of the brief). "Kill" = the reason
a candidate is downgraded.

| # | Research question | Area | N-level | Kill / status |
|---|---|---|---|---|
| Q1 | Which decisions are certifiable when every level is biased with absolute bounds? | decision identifiability | N2/N5-narrow | DRQR; PIBAI (best-arm) and Le Cam technique |
| Q2 | Minimum resource to make a top-k decision identifiable, absolute bias | resource complexity | N2 | follows from DRQR + KCG lower bound (unbiased part) |
| Q3 | Decision identifiability under *differential* (cancelling) bias bounds | identifiability | **N5** | survives (S1–S3 do not cover worst-case differential classes) |
| Q4 | Can cross-level "bridge" evaluations certify comparisons that no single level can? | multi-fidelity inference | **N5/N6** | survives; formal example proved |
| Q5 | Complexity of choosing which (candidate, level) evaluations certify a decision at minimum cost | complexity | **N6** | survives; NP-hardness proved (core in Lean) |
| Q6 | Is per-candidate fidelity routing optimal when errors cancel? | algorithms | N6 (negative) | survives; refuted formally (`level_need_is_pairwise`) |
| Q7 | Can multiple biased levels identify latent per-candidate bias? | bias identification | N0 | killed: single-level impossibility (S2, S3); cross-level only with structure |
| Q8 | Can data falsify the stated bias bounds? | calibration | N3/N5 | partly: cycle-closure tests exist (S2); **cross-level** negative cycles survive |
| Q9 | Common-mode quantum error cancels in top-k decisions | correlated evidence | N0/N1 | killed by S1 (decision kernels) and CRN |
| Q10 | Covariance-aware confidence bounds for paired quantum estimates | correlated evidence | N1/N2 | CRN, correlated sampling in QMC |
| Q11 | Decision-aware ZNE design (choose noise-scale nodes for decisions) | QEM | N2 | S1, S13, S14 |
| Q12 | Extrapolation-certified decisions (CBS/ZNE shape classes) | bias identification | N2/N5 | math core is minimax-linear under a convex bias class (S15, S16) |
| Q13 | Bias–variance-optimal combination of levels for a pairwise difference | estimation | N2 | S15/S16 + S13 |
| Q14 | Mixed bias/variance aggregation over networks (shortest path ↔ effective resistance) | math | N5 (plausible) | survives as the T8 conjecture |
| Q15 | VOI per unit quantum cost for next evaluation | VOI | N1 | knowledge gradient, BO |
| Q16 | Worst-case VOI under bias classes | VOI | N2/N3 | reduces to certificate-distance reduction; heuristic |
| Q17 | Which molecule gets the next quantum computation? | allocation | N1 | LUCB / knowledge gradient |
| Q18 | Quantum estimator portfolio selection per candidate | QEM | N2 | S1 (decision-aware selection of QEM) |
| Q19 | Shot allocation across commuting groups for decisions | quantum measurement | N2 | measurement-allocation literature + S1 |
| Q20 | Calibration-epoch scheduling so competitors share common-mode noise | quantum scheduling | **N3/N5** | survives as the quantum special case of Q5 (levels = epochs) |
| Q21 | Certified Pareto membership under bounded biased objectives | multi-objective | N5 (narrow) | survives; vector version of the DRQR floor |
| Q22 | Pareto certification with objectives from heterogeneous sources (quantum binding + ML ADMET) | multi-objective | N3 | application of Q21 |
| Q23 | Certified futility: prove a decision is unresolvable at all available levels, and stop | stopping | N2/N3 | clinical-trial futility stopping; DRQR UNRESOLVED |
| Q24 | Active-space routing: which molecules need a larger active space for the decision | quantum chemistry | N3 | special case of Q3–Q5 (levels = active spaces) |
| Q25 | Basis-set routing for decisions | quantum chemistry | N2/N3 | special case (levels = basis sets); CBS extrapolation known |
| Q26 | Decision-aware conformer selection | molecular | N2 | Boltzmann weighting, ensembles |
| Q27 | Pose selection certification | molecular | N2 | docking rescoring literature |
| Q28 | Catalyst screening certification under DFT bias | molecular | N2 | application of Q3 |
| Q29 | Reaction selection under cancelling errors | molecular | N3 | application of Q3 (isodesmic) |
| Q30 | Certified RBFE network design for top-k ligands | molecular | **N5** | survives; S4–S7 are variance-only |
| Q31 | Chemical-space exploration with certification of the final hit list | search | N2/N3 | BO/active learning + certification layer |
| Q32 | Learning bias classes from reference subsets with coverage (conformal) | calibration | N2 | conformal prediction and conformal selection |
| Q33 | Transfer of bias bounds across chemical series | calibration | N2 | Δ-ML |
| Q34 | Robust top-k when bias bounds are misspecified (graceful degradation) | robustness | N3 | robust statistics; plausible theorem |
| Q35 | Minimax regret of fidelity allocation under biased levels | theory | N2 | multi-fidelity regret literature |
| Q36 | Decision value of quantum evaluation vs classical level | quantum decision value | N1 | no quantum-specific structure |
| Q37 | Certified conclusions in autonomous discovery loops | meta-science | N3 | agent literature (e.g. arXiv 2609.23957) |
| Q38 | Instance-dependent sample complexity of top-k under graph-structured bias | theory | **N6** (if proved) | survives; OPEN |
| Q39 | LP-relaxation approximation for certification planning | algorithms | N5 | survives; OPEN |
| Q40 | Batch-effect-aware adaptive screening (plates as levels) | classical analogue | N3 | same maths as Q20 |
| Q41 | Hybrid Bayesian/worst-case certification (prior on bias, worst case within support) | statistics | N3 | partial-identification + Bayesian literature |
| Q42 | Four-state output (IN / OUT / UNRESOLVED / MODEL-VIOLATION) with anytime guarantee | certification | N3 | survives as a component |

---

# E. MATHEMATICAL NOVELTY OPPORTUNITIES

1. **Certification geometry under differential bias (Q3).** Admissible biases at level m satisfy
   `|b_{i,m}| ≤ B_m` and `|b_{i,m} − b_{k,m}| ≤ d_m(i,k)`, with no relation across levels.
   * The evidence then becomes a system of difference constraints.
   * Certifying `i ≻ j` becomes a negative-weight path from `i` to `j` in a *certification graph*.
   * The identified set of every pairwise order is given by shortest paths.
   * DRQR is the special case in which `d_m ≡ 2B_m`.

   Soundness and exactness are both **LEAN**:
   * `certificate_sound`;
   * `certified_iff_negative_chain`, which assumes symmetric `d` and data consistent with the model,
     and includes an LP-duality proof for difference constraints.

   Separation from DRQR **LEAN**. Bridging **LEAN**.
2. **Complexity of certification planning (Q5).** Minimum-cost choice of evaluations is NP-hard, even
   with infinite shots and a pseudometric bias class.
   * **LEAN:** `gadget_certified_iff`, `gadD_triangle`, `gadget_plan_cost_ge`, `gadget_plan_of_hitting_set`.
   * **HAND:** that the reduction is polynomial.
3. **Non-separability (Q6).** The level a candidate needs is a function of *pairs*, not of the
   candidate alone. **LEAN:** `level_need_is_pairwise`.
4. **Model falsification by cross-level inconsistency (Q8).** A negative cycle refutes the bias class.
   **LEAN:** `data_refute_model`.
   * Single-level networks cannot detect per-candidate shifts (S2).
   * Cross-level cycles can detect violations of the stated bounds.
5. **Bias vs. variance aggregation over networks (Q14, conjecture).**
   * Under worst-case bias, combining parallel paths does not reduce the bias bound. Only the best
     path counts, which gives shortest-path geometry.
   * Under independent noise, parallel paths combine like conductances, which gives effective-resistance
     geometry (as in S4/S5 and HodgeRank).
   * The minimax interval for `μᵢ − μⱼ` is plausibly a convex flow problem that interpolates between the
     two: minimise over unit `i→j` flows `f` the quantity `Σ_m ‖div f_m‖_{BL*(d_m,B_m)} + z·√(Σ f²σ²/n)`.

   **OPEN.**
6. **Instance-dependent complexity (Q38).** A transportation-cost lower bound in which the adversary
   also chooses biases within the class. **OPEN; this is the hard theorem.**

---

# F. ALGORITHMIC NOVELTY OPPORTUNITIES

1. **Certification-graph certifier.**
   * Recompute shortest paths after every evaluation, over the finite-shot widened graph
     (`widen_admissible`).
   * Output four-state labels.
   * The per-round cost is `O(|V|·|E|)` (Bellman–Ford) or `O(n³)` (all pairs).

   Novelty: medium, because the mechanism is still "certify, then refine".
2. **Coupled evaluation planner.**
   * Choose the next (candidate, level) pair, *including bridge candidates that are not themselves
     ambiguous*.
   * Batch competitors at a common level or epoch.
   * An exact integer program for small instances; greedy or LP rounding for large ones.
   * This is algorithmically new relative to DRQR and LUCB, which only ever refine ambiguous candidates.
     (`bridge_certifies` shows that a non-ambiguous candidate can be the most useful evaluation.)
3. **Futility detection** (Q23): stop when every remaining path's best achievable weight stays
   non-negative even at infinite shots. Low novelty.
4. **Calibration step**: estimate `(B_m, L_m)` envelopes from a reference subset. The robust-quantile
   or conformal upper envelope is standard.

---

# G. ARCHITECTURAL NOVELTY OPPORTUNITIES

| Architecture | Verdict |
|---|---|
| A. Decision-first quantum estimation | Standard pipeline under a new name (S1, DRQR). **Reject as novelty.** |
| B. Per-candidate fidelity routing | **Refuted as optimal** under cancellation (`level_need_is_pairwise`). Keep only as a baseline. |
| C. Bias-identification architecture (multiple estimators infer latent bias) | Latent per-candidate bias is unidentifiable (S2, S3). **Reject** as stated. Reformulate as "bound, do not identify". |
| D. Quantum estimator portfolio | Covered by S1 (decision-aware QEM selection). **Reject.** |
| E. Decision-aware QEM | S1. **Reject** as a primary claim. |
| F. Quantum decision gateway (classical pre-screen decides if quantum is worth it) | Standard funnel (HTVS; Woo et al. 2021). It is meaningful only if the gateway is the certification graph itself. |
| **G. Certification-graph architecture** (calibrate bias class → build graph → plan coupled evaluations incl. bridges and same-epoch batches → evaluate → certify / audit) | The only architecture whose components follow from a new mathematical object. **Retained.** |

---

# H. QUANTUM-SPECIFIC NOVELTY OPPORTUNITIES

Each constraint is tested for "what decision problem exists *because* the estimator is quantum?"

| Quantum constraint | Decision problem it creates | Genuinely quantum? |
|---|---|---|
| Shot noise | variance only; classical Monte Carlo is identical | No |
| Measurement grouping / commuting observables | covariance between energies of *one* molecule; not between candidates | Weak |
| Circuit depth | cost model of a level | No (cost only) |
| Readout error, gate noise **drifting over calibration epochs** | the bias is shared within an epoch and differs across epochs, so **competitors should be measured in the same epoch** | **Partly.** It is a quantum instance of batch effects; the scheduling problem is Q20 = Q5 with levels = epochs. |
| ZNE / PEC | bias–variance trade-off per estimate; design studied (S13, S14); decisions (S1) | No new decision problem |
| Symmetry verification | post-selection changes cost and variance | No |
| Active-space selection | the level of each candidate; cancellation between similar molecules with *matched* active spaces (S12) | **Partly.** Matched active spaces give small `d_m`; this is a hypothesis to test. |
| Basis-set selection | classical as well | No |
| Hamiltonian approximation | a level | No |
| Estimator portfolios | S1 | No |

**Conclusion.** No candidate has high quantum-specific novelty. The honest quantum role is:
1. quantum levels are the most expensive, so coupled planning matters most;
2. epoch-shared device noise and matched active spaces are *mechanisms* that produce small
   differential bias (to be measured);
3. epoch scheduling is a quantum-hardware instance of the planning problem.

No quantum advantage is claimed.

---

# I. MOLECULAR / SCIENTIFIC-DISCOVERY OPPORTUNITIES

| Problem | Existing methods | Precise limitation | Mathematical gap | Quantum role | Data | Ground truth | Feasibility | Novelty risk |
|---|---|---|---|---|---|---|---|---|
| Ligand ranking in a congeneric series | RBFE/FEP networks (S4–S8) | variance-optimal networks; no guarantee on the *decision* under systematic force-field/method bias | worst-case certification + planning (Q30) | optional high level | FEP benchmark (S8) | experiment (noisy) | high | medium |
| Virtual screening funnel | HTVS pipelines (Woo 2021), MF BO | no decision guarantee | Q3–Q5 | a level | docking + rescoring sets | weak | medium | medium |
| Binding-energy comparison against one protein | QM/MM, fragment methods | the protein term cancels (proved); ligand–complex bias partly shared | Q3 | a level | small model complexes | CCSD(T) proxies | medium | medium |
| Reaction / conformer / isomer energy ranking | isodesmic, CBH (S11, S12) | cancellation used heuristically, never with a certificate | Q3, Q29 | active-space VQE | GMTKN55 (S26), MultiXC-QM9 (S25) | high-level reference | **high** | low–medium |
| QC method / basis / active-space selection | benchmarks (S9, S10) | method choice is per system, not per decision | Q24, Q25 | yes | GMTKN55 | reference | high | medium |
| Multi-objective screening | MO BO, Pareto bandits | biased heterogeneous objectives | Q21 | one objective | ADMET + binding | mixed | medium | medium |
| Chemical-space search | BO, generative models | no certificate on final conclusions | unclear | none essential | many | weak | medium | high |

**Most promising molecular setting:** decisions among *similar* molecules, where both sides of the
theory show up. Examples are congeneric ligands, isomer/conformer energies and homodesmotic reaction
sets.
* Cancellation makes cheap levels sufficient for close analogues.
* Dissimilar scaffolds (core hopping; cf. JCIM 2026, 10.1021/acs.jcim.5c02204, abstract read) force
  expensive levels.

---

# J. DECISION-IDENTIFIABILITY ANALYSIS

**Definition.**
* An *evaluation plan* is a set `S ⊆ candidates × levels`.
* Its infinite-shot data are `y_{i,m} = μ_i + b_{i,m}`, for `(i,m) ∈ S`.
* The ladder is `Λ = (B_m, d_m)`.

The decision ambiguity set is

  𝒟(S, y) = { TopK(μ) : ∃ b admissible for Λ on S, y = μ + b on S }.

The decision is **identifiable** iff |𝒟(S, y)| = 1.

**Is this new? No, as a concept.** It is the identified set of partial identification; certain vs
possible answers in uncertain databases (S20); necessary vs possible relations in robust ordinal
regression (S21). Reusing it with a new name ("Decision Identifiability Region") would be renaming,
**so we do not claim the concept.**

**What is new-looking is its structure in the multi-level cancellation model.**

1. The admissible set is a *difference-constraint polyhedron* in `μ` (`consOf`, `consOf_sound`, LEAN):
   * one constraint per same-level pair;
   * two per evaluation, through a reference node.
2. Pairwise order `i ≻ j` is identified ⇔ the shortest-path distance from `i` to `j` in the
   certification graph is negative.
   * (⇐) **LEAN** (`certificate_sound`).
   * (⇒) **LEAN** (`certified_iff_negative_chain`, via `exists_potential_of_no_negative_chain` and
     `consOf_complete`). It assumes symmetric differential bounds and data consistent with the model.
     The encoding is exact (`consOf_complete`), and LP duality for difference constraints is proved
     without any finiteness assumption.
3. TopK is identified ⇔ every (selected, rejected) pair is identified (**HAND**, immediate from the
   definition of TopK).
4. In DRQR's model (`d_m ≡ 2B_m`), a path through the reference node has weight `yⱼ − yᵢ + B + B`,
   which recovers the Stage-2/3 floor.

**Decision-required resource.** `R*_dec(Λ, μ, b, c)` = min{ c(S) : 𝒟(S, y) is a singleton }.
* Infinite shots: computing `R*_dec` is **NP-hard** (Section X, T3).
* Finite shots: `R*_dec` also includes the shot costs needed to shrink the widened edges
  (`widen_admissible`).

**Is `R*_dec` known under another name?**
* In MF-BAI it is the cost complexity *with an exact top level*.
* In DRQR it is per-candidate.
* In FEP network design the objective is variance.

We found no record of the coupled, worst-case, no-exact-level version. **Confidence: medium**
(search limits in AE).

---

# K. MULTI-FIDELITY BIAS-IDENTIFICATION ANALYSIS

Model: `y_{i,m} = μ_i + b_m(x_i, θ_i) + ε_{i,m}`.

**Can several biased levels identify the latent bias, and hence the decision?**

1. **No structure ⇒ impossible.** LEAN, Stage 3: `bias_limited_indistinguishable_multilevel`.
2. **A per-level common shift is unidentifiable and irrelevant.**
   * It is unidentifiable: S2, S3.
   * It is irrelevant to top-k: `inTopK_add_const`, LEAN.
   * So the goal is *not* to identify the bias but to **bound the part of it that differs between
     compared candidates**.
3. **Structural classes and what they give.**
   * **Extrapolation shape** (ZNE, CBS: `b_{i,m} = β_i φ(m) + r_{i,m}`): the decision is identified by
     combining levels with affine weights. The worst-case residual is `Σ|w_m|ρ_m`, a minimax-linear
     problem (S15, S16). The design side is known (S13, S14). **Novelty low.**
   * **Differential (cancellation) class** (`|b_{i,m} − b_{k,m}| ≤ d_m(i,k)`): the decision is
     identified by same-level comparisons and cross-level bridges. The identified set is given by
     shortest paths. **Selected** (Sections T–X).
   * **Both combined:** possible future work (flow formulation, E.5).
4. **Theorem form.**
   * *Decision identifiable ⇔ for every cross pair, the certification distance is negative.*
     Pairwise equivalence **LEAN** (`certified_iff_negative_chain`). Lifting it to top-k is HAND
     and immediate.
   * *Every cross-level bridge certificate requires a candidate evaluated at ≥ 2 levels.* **HAND**:
     a chain changes level only through an evaluation node shared by two levels or through the
     reference node. `bridge_necessary` is the LEAN example.
5. **Detection of violations.** Negative cycles, which need at least two levels on overlapping
   candidates (`data_refute_model`, LEAN). This is complementary to S2, which shows what a single
   network cannot see.

**Prior art found:** none treating (3b) with a decision objective. The closest are S2 (identifiability
limits, single method), S4/S5 (variance design) and S24 (statistical bias function, single proxy).

---

# L. CORRELATED-EVIDENCE ANALYSIS

* Common-mode error cancels in differences: **known**. Sources: CRN in R&S (S22); correlated sampling
  in QMC (retrieved: ACS Symp. Ser. 2012, "Correlated Sampling for Energy Differences in DMC"); the
  decision kernels of S1.
* The Stage-3 audit already showed that box certificates over-refine under joint evidence
  (`ambiguous_not_canFlip_joint`, LEAN).
* **What survives:**
  1. the *worst-case* (bias) version: cancellation that is **bounded**, not modelled as a covariance;
  2. its interaction with **multiple levels** (bridging, cross-level inconsistency);
  3. its consequence for **planning** (coupling; NP-hardness).
* **A distinction worth stating.**
  * Statistical correlation reduces *variance* of a difference, and parallel evidence averages.
  * Bounded systematic error does not average over paths: the best path counts (shortest path).
  * The Stage-4 theory is about the latter.

  Mixed regimes are open (E.5).
* **Quantum measurement covariance** (shared circuits, grouped Pauli terms) concerns one molecule's
  energy. Covariance between different molecules arises from shared device state, i.e. the epoch.
  That is the only quantum-specific correlated-evidence mechanism retained.

---

# M. VALUE-OF-INFORMATION ANALYSIS

* `argmax_i (decision value of evaluating i) / (cost of i)`, in Bayesian form, is the knowledge
  gradient / expected value of information / Bayesian experimental design. **Mature**; no novelty
  claim.
* With worst-case bias there is no posterior over `b`, so Bayesian VOI is undefined without a prior.
  The natural worst-case analogue is: **reduction in the certification distance of the critical
  cross pairs per unit cost.**
  * This is a heuristic acquisition rule inside the planner (Y).
  * It is **not** a separate contribution.
* The one VOI fact that is new and formal: **the most valuable next evaluation can be a candidate that
  is not ambiguous at all** (a bridge; `bridge_certifies` / `bridge_necessary`). LUCB, DRQR and
  uncertainty sampling never choose such a candidate. This is a *qualitative* separation; its
  quantitative benefit is an experimental question.

---

# N. CHEMICAL-SPACE / MOLECULAR-SEARCH ANALYSIS

* Moving from "rank given candidates" to "where to search" enters BO, active learning, RL, generative
  models and evolutionary search. These are all mature and empirical.
* We found no theorem opportunity there that is specific to our setting.
* **Rejected as the main direction.** The certification graph can later certify the *final* shortlist
  of any search loop. That is an application, not a contribution.

---

# O. MULTI-OBJECTIVE / PARETO ANALYSIS

* **Pareto certification under absolute bounded bias.** `x` is certified Pareto-optimal if for every
  `x'` some objective has `LCB_f(x) > UCB_f(x')`; it is certified dominated if some `x'` has
  `LCB(x') ≥ UCB(x)` in all objectives.
  * The DRQR two-point converse extends objective-wise (**HAND, plausible**, not formalised).
  * The exact floor is per-objective, with an existential/universal structure over objectives.
* Prior art: Pareto-front bandits (Auer et al. 2016, from memory). We found no biased version in the
  searches (`cr_pareto_bai`, `s4_pareto_biased`: 0 hits), **but the search was shallow here**.
* Molecular value: binding (quantum or FEP, biased) with toxicity/solubility (ML, biased
  differently).
* **Ranked #4.** It is a vector extension of DRQR (N5-narrow) and inherits DRQR's weaknesses unless
  combined with the cancellation class.

---
# P. 20 SURVIVING RESEARCH CONCEPTS

These are internal prioritisation scores (0–5). **They do not override prior-art conflicts** (Q).

Column key:

| Code | Criterion |
|---|---|
| Prob | problem novelty |
| Math | mathematical novelty |
| Alg | algorithmic novelty |
| Arch | architecture novelty |
| Qu | quantum novelty |
| Mol | molecular novelty |
| Thm | theorem potential |
| Feas | experimental feasibility |
| Risk | prior-art risk (5 = low risk) |
| Dist | overall research distinctiveness |

| # | Working title | Prob | Math | Alg | Arch | Qu | Mol | Thm | Feas | Risk | Dist |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C1 | Certification graphs under partially shared systematic error (Q3–Q6, Q8, Q30) | 4 | 4 | 3 | 3 | 1 | 3 | 4 | 4 | 3 | **4** |
| C2 | Certified RBFE / pairwise-network design for top-k decisions (Q30) | 3 | 3 | 3 | 2 | 0 | 4 | 3 | 4 | 3 | 3 |
| C3 | Calibration-epoch scheduling for decision certification on quantum hardware (Q20) | 3 | 2 | 3 | 2 | 3 | 1 | 3 | 3 | 3 | 3 |
| C4 | Pareto certification under biased heterogeneous objectives (Q21, Q22) | 3 | 3 | 2 | 2 | 0 | 3 | 3 | 3 | 3 | 3 |
| C5 | Bias–variance network aggregation (shortest path ↔ resistance) (Q14) | 3 | 4 | 2 | 1 | 0 | 2 | 4 | 3 | 3 | 3 |
| C6 | Instance-optimal sample complexity under graph-structured bias (Q38) | 3 | 5 | 2 | 0 | 0 | 0 | 5 | 2 | 3 | 3 |
| C7 | Extrapolation-certified decisions (ZNE/CBS shape classes) (Q12) | 2 | 2 | 2 | 1 | 2 | 2 | 3 | 4 | 1 | 2 |
| C8 | Certified futility / unresolvability stopping (Q23) | 2 | 2 | 2 | 1 | 0 | 1 | 2 | 5 | 2 | 2 |
| C9 | Robust certification under misspecified bias bounds (Q34) | 2 | 3 | 2 | 1 | 0 | 1 | 3 | 4 | 3 | 2 |
| C10 | Four-state certification with model-violation alarms (Q42, Q8) | 2 | 2 | 2 | 2 | 0 | 1 | 2 | 5 | 3 | 2 |
| C11 | Active-space routing for decisions (Q24) | 2 | 1 | 2 | 2 | 2 | 3 | 1 | 3 | 3 | 2 |
| C12 | Data-driven bias-class calibration with coverage (Q32, Q33) | 2 | 2 | 2 | 1 | 0 | 2 | 2 | 4 | 2 | 2 |
| C13 | LP-relaxation planning with approximation guarantee (Q39) | 2 | 3 | 3 | 1 | 0 | 0 | 3 | 4 | 3 | 2 |
| C14 | Hybrid Bayesian/worst-case certification (Q41) | 2 | 3 | 2 | 1 | 0 | 1 | 3 | 4 | 2 | 2 |
| C15 | Batch-effect-aware adaptive screening (Q40) | 2 | 2 | 2 | 1 | 0 | 2 | 2 | 4 | 2 | 2 |
| C16 | Reaction-energy ranking with certified cancellation (isodesmic) (Q29) | 2 | 1 | 1 | 1 | 1 | 3 | 1 | 5 | 3 | 2 |
| C17 | DRQR as is: all-levels-biased top-k certification (Q1) | 1 | 2 | 1 | 1 | 0 | 1 | 2 | 5 | 2 | 1 |
| C18 | Decision-aware ZNE node design (Q11) | 1 | 1 | 1 | 1 | 2 | 0 | 1 | 4 | 1 | 1 |
| C19 | Worst-case VOI acquisition (Q16) | 1 | 1 | 2 | 1 | 0 | 0 | 1 | 4 | 2 | 1 |
| C20 | Certified conclusions of autonomous discovery loops (Q37) | 3 | 1 | 1 | 2 | 0 | 2 | 1 | 2 | 2 | 1 |

---

# Q. NOVELTY FALSIFICATION RESULTS

Kill-switch questions (brief §26), applied to each concept. "Survives" means that no retrieved record
does it. It does **not** mean that the idea is proven new.

| # | Closest prior (Stage 3/4 ids) | Just LUCB / MF-bandit / AL / BO / VOI / QEM / UQ / screening? | Verdict |
|---|---|---|---|
| C1 | DRQR; S1; S2; S4/S5; PIBAI; KCG | The mechanism is certify-then-refine (LUCB-like). The **object** (differential-bias graph), the **bridging** and the **planning hardness** are not LUCB, MF-BAI or S1. | **SURVIVES** (reformulated: "bound, not identify") |
| C2 | S4–S7 (variance designs) | Close to a new *objective* for known designs, but worst-case bias changes the geometry (path, not resistance) | SURVIVES as the *application instance of C1*; not standalone |
| C3 | batch effects; S1 | It is C1 with levels = epochs | MERGED into C1 (T7) |
| C4 | Pareto bandits | a vector version of the DRQR floor | SURVIVES, narrow |
| C5 | HodgeRank, DiffNet, S15 | it is a sub-theorem of C1 | MERGED (OPEN conjecture) |
| C6 | KCG, Poiani 2024, Garivier–Kaufmann framework | the key missing theorem of C1 | MERGED (T6) |
| C7 | S13–S16 | minimax-linear + ZNE design | **KILLED** (N2) |
| C8 | futility stopping in sequential trials | known concept | KILLED as main; kept as a component |
| C9 | robust statistics | plausible, incremental | component |
| C10 | S2 (cycle closure tests) | single-level version exists; the cross-level version is part of C1 | MERGED |
| C11 | S12; DRQR | application of C1 | MERGED |
| C12 | conformal selection; Δ-ML | known tools | component (calibration step) |
| C13 | set cover / LP rounding | unknown whether planning is set-cover-like | MERGED (T5, OPEN) |
| C14 | partial-identification Bayes | incremental | future work |
| C15 | plate / batch-effect design | the classical twin of C3 | used as the classical-analogue argument (AA) |
| C16 | CBH, isodesmic | application | experiment E2 in C1 |
| C17 | PIBAI, Ao 2026, LUCB | Stage 3 | **KILLED** as the headline |
| C18 | S1, S13, S14 | QEM | **KILLED** |
| C19 | knowledge gradient | VOI | **KILLED** |
| C20 | agent literature | no theorem | **KILLED** (no theory → method chain) |

**2024–2026 check for C1** (queries `s4_*`, `s4b_*`, `cr_kill_*`, `ep_*`). Records that touch one
ingredient:
* S1 (decision-aware QEM, 2026);
* S2 (single-network identifiability, 2026);
* S3 (common mode, 2026);
* S24 (biased-proxy ranking, 2026);
* Poiani 2024 (MF-BAI);
* S12 (VQE cancellation, 2026).

None combines no exact level + bounded differential bias + multiple levels + decision certification +
planning. **Not searched:** Google Scholar full text, patents, dissertations beyond the Crossref /
Europe PMC index.

---

# R. TOP 5 SURVIVING DIRECTIONS

### R1. Certification graphs under partially shared systematic error (C1, absorbing C2, C3, C5, C6, C10, C11, C13)

**1–4. Problem, research question, gap.**
* *Exact problem:* certify a top-k decision from multi-level evaluations. Every level is biased, and
  the biases of two candidates at the same level differ by at most `d_m(i,k)`. The analyst also
  chooses the evaluations.
* *Main research question:* what can be certified, at what minimum cost, and by which algorithm?
* *Gap:* the variance version (S4/S5), the absolute-bias version (DRQR) and single-network
  identifiability (S2) exist; the bounded-differential, multi-level, decision version was not found.

**5–7. Object, theorem, algorithm.**
* *Object:* certification graph, certification distance, decision-required resource.
* *Strongest theorem:* certification is exact via shortest paths (LEAN), and planning is NP-hard
  (LEAN core). The target is instance-dependent complexity (OPEN).
* *Algorithm:* coupled certification planner (Y).

**8–10. Architecture and roles.**
* *Architecture:* G (Section Z).
* *Quantum role:* expensive levels; epoch common mode; matched active spaces.
* *Molecular role:* congeneric and similar-molecule decisions.

**11–15. Prior work, experiment, risk.**
* *Closest prior:* S4/S5, S1, S2, DRQR.
* *Exact difference:* worst-case bounded differential bias + multi-level bridging + planning.
* *Experiment:* E0–E4 (AC).
* *Major risk:* empirical `d_m` may not be much smaller than `2B_m` (premise H1).
* *Falsification:* if, on calibrated data, the certification graph certifies no more decisions per unit
  cost than DRQR-S in the similar-molecule regime, the direction collapses.

### R2. Certified pairwise-network design for top-k ligand selection (C2)

The FEP instance of R1:
* levels = force field / protocol / QM-corrected FEP;
* `d` scales with perturbation size.

| Item | Detail |
|---|---|
| Theorem | same as R1 |
| Closest prior | S4–S7 |
| Difference | objective (decision) and geometry (bias ⇒ paths) |
| Data | S8 |
| Risk | FEP practitioners may regard it as "just network design" |
| Falsification | no certified-decision gain over A-optimal networks at equal cost |

### R3. Pareto certification under biased heterogeneous objectives (C4)

| Item | Detail |
|---|---|
| Object | certified Pareto set / certified dominated set |
| Theorem | objective-wise bias floor + converse (plausible) |
| Algorithm | Pareto-LUCB with widened intervals |
| Quantum role | one objective (binding) is expensive and biased |
| Molecular role | binding + ADMET |
| Closest prior | Pareto bandits |
| Risk | incremental |
| Falsification | an existing biased-Pareto identification paper (search depth low) |

### R4. Robust certification under misspecified bias bounds (C9 + C10)

| Item | Detail |
|---|---|
| Object | false-certification rate as a function of the bound violation |
| Theorem | graceful degradation (if the true bound is `κB`, then errors only on pairs with gap `< …`); plausible |
| Value | practical necessity for any certifier |
| Closest prior | robust statistics, S2 |
| Risk | incremental |

### R5. Bias–variance aggregation over comparison networks (C5)

| Item | Detail |
|---|---|
| Object | minimax interval for `μᵢ − μⱼ` from a network with bounded bias and independent noise |
| Theorem | the interval equals a convex flow program that interpolates between shortest path and effective resistance (conjecture) |
| Algorithm | SOCP |
| Closest prior | HodgeRank, S4, S15 |
| Risk | may reduce to S15 (minimax affine over a convex class) with a graph-specific formula |
| Status | a sub-theorem of R1, and a strong one if proved |

---

# S. COMPARATIVE ANALYSIS OF TOP 5

| | R1 | R2 | R3 | R4 | R5 |
|---|---|---|---|---|---|
| Scientific importance | high: explains when cheap levels suffice and where expensive computation is unavoidable | medium–high (FEP practice) | medium | medium (necessary) | medium (theory) |
| Prior-art separation | medium (object and planning unseen; ingredients known) | medium–low | medium (shallow search) | low | medium–low |
| Mathematical depth | medium now (soundness, separation, bridging, NP-hardness); high if T6 is proved | as R1 | low–medium | low–medium | medium–high |
| Methodological novelty | medium–high (bridges, coupled planning) | medium | low | low | low |
| Quantum relevance | low–medium (epochs, active spaces) | none | low | none | none |
| Experimental feasibility | high (existing datasets + Aer) | high | medium | high | high |
| Reproducibility | high | high | medium | high | high |
| Reviewer resistance | medium | medium–low | low | low | medium |

R1 dominates, and R2, R4 and R5 are naturally *parts* of R1. R3 is independent and weaker.

---

# T. SINGLE STRONGEST CANDIDATE

**Selected (conditionally): R1, certification graphs for selection decisions under partially shared
systematic error, with coupled multi-fidelity evaluation planning.**

| Gate | Result | Justification |
|---|---|---|
| G1 Scientific importance | **PASS** | It determines whether a cheap level suffices for a given *comparison*, and which extra evaluation (possibly of a non-ambiguous bridge candidate) makes the decision certifiable. It flags when data contradict the assumed error model. This changes what can be *decided* and what can be *avoided*. |
| G2 Prior-art separation | **CONDITIONAL PASS** | No retrieved record combines the ingredients. Each ingredient exists (S1, S2, S4, S15, DRQR). The search did not cover Scholar full text or patents. |
| G3 Mathematical depth | **CONDITIONAL** | Proved in Lean: exact identifiability (soundness + completeness), separation from DRQR, bridging, non-separability, NP-hardness core. **Missing: the instance-dependent complexity / lower bound (T6)** and an approximation guarantee for planning (T5). Without one of them, the theory is "clean but light". |
| G4 Methodological novelty | **PASS** | The planner evaluates bridges and couples competitors, which LUCB, DRQR and MF-BAI never do (formal separations). |
| G5 Quantum relevance | **WEAK** | The theory is estimator-agnostic. The quantum role is an application layer plus the epoch-scheduling special case. It must be presented as such. |
| G6 Experimental feasibility | **PASS** | The premise test uses existing multi-level datasets. Simulation uses Aer with 4–12 qubits. No hardware is needed. |
| G7 Reproducibility | **PASS** | Deterministic datasets, seeds, Lean artefacts |
| G8 Reviewer resistance | **PARTIAL** | Survives "just LUCB" (object and planning differ) and "just decision kernels" (worst-case, multi-level, planning). Vulnerable to "the bias class is assumed" (mitigated by calibration and alarms) and "the gains are empirical" (premise H1). |

**Verdict.** A strong novel direction is **not yet established**. R1 is the most defensible candidate
we found, and it is the only one whose novelty comes from a new mathematical object rather than from
renaming. Two things decide whether it becomes strong:
1. the empirical premise H1 (small differential bias between similar molecules at cheap levels);
2. at least one of T5/T6.

If H1 fails, the recommendation reverts to a modest methods paper on DRQR (Option A/B in AG).

---

# U. EXACT NEW PROBLEM STATEMENT

> **Existing methods assume** one of three things:
> * the top fidelity is exact (MF-BAI);
> * each candidate's systematic error is bounded independently of every other candidate (DRQR,
>   biased-arm BAI);
> * systematic error is statistical noise that averages over repeated or networked comparisons
>   (variance-optimal FEP network design, CRN, decision kernels under Gaussian finite-shot noise).
>
> **This becomes inadequate when** candidates are compared with approximate methods whose errors are
> systematic, do not average away, and are **partly shared** between similar candidates at the same
> level but not across levels or across dissimilar candidates. This is the normal situation for
> congeneric ligands, isomers and conformers, homodesmotic reaction sets and, on quantum hardware,
> circuits run within one calibration epoch.
>
> **The unresolved scientific problem is** to decide, with a guarantee, which candidate comparisons a
> cheap level can settle, which require an expensive level, and which evaluations make the whole
> selection decision certifiable at the least cost.
>
> **We seek to determine**:
> * the set of selection decisions that are certifiable from a given evaluation plan;
> * the minimum-cost plan that makes a decision certifiable;
> * an adaptive procedure that reaches certification with a δ-guarantee and near-minimal cost.
>
> **The mathematical challenge is** to characterise identifiability under bounded differential
> (cancelling) bias across several levels (shortest-path geometry), and to prove matching upper and
> lower bounds on the cost of certification when the adversary controls biases within the class.
>
> **The algorithmic challenge is** that the planning problem is NP-hard and non-separable across
> candidates. The algorithm must choose bridge evaluations and batch competitors, which no
> per-candidate rule can do optimally.
>
> **The quantum challenge is** to measure whether quantum levels have small differential bias, and
> under which matching conditions:
> * matched active spaces;
> * the same ansatz structure;
> * the same calibration epoch.
>
> It is also to schedule expensive quantum evaluations so that competitors share their common-mode
> error.
>
> **The scientific/application challenge is** to calibrate credible bias classes (`B_m`, `d_m`) for
> real chemistry levels from reference data, and to detect when they are violated.
>
> **The experimentally testable hypothesis is**:
> * (H1) for similar molecules, the empirical differential bias at cheap levels is much smaller than
>   the absolute bias;
> * (H2) consequently, certification-graph planning certifies the same decisions as absolute-bias
>   certification at substantially lower cost, with a false-certification rate within δ, in the
>   similar-molecule regime, and with no benefit in the dissimilar regime.

---

# V. MAIN RESEARCH QUESTION + RQ1–RQ5

**Main RQ.** When systematic errors of approximate (classical or quantum) chemistry levels are partly
shared between similar candidates, which selection decisions can be certified from a given set of
evaluations, and how can evaluations be chosen to certify a decision at near-minimal cost?

**RQ1 — Fundamental theory.** For the bias class `|b_{i,m}| ≤ B_m`,
`|b_{i,m} − b_{k,m}| ≤ d_m(i,k)`, what is the exact identifiability condition for top-k decisions? What
is the instance-dependent cost of certification, with upper and lower bounds?

**RQ2 — Algorithm/method.** Which adaptive planner, choosing (candidate, level) evaluations including
bridges and same-level batches, is δ-correct? How close does it come to the optimal plan, given that
exact planning is NP-hard?

**RQ3 — Quantum-resource behaviour.** Do quantum levels (active-space VQE with or without error
mitigation, within vs. across calibration epochs) show small differential bias between similar
molecules? How much quantum cost does coupled planning save relative to per-candidate refinement?

**RQ4 — Scientific/molecular application.** On congeneric or similar-molecule decision tasks (ligand
series, isomer/conformer and reaction-energy rankings), how many decisions become certifiable at cheap
levels, and where is the expensive level unavoidable?

**RQ5 — Robustness/failure regimes.** How do certificates degrade when the calibrated bias class is
violated? How often do negative-cycle alarms detect violations? When does the method bring no gain
(dissimilar candidates, ties, cancellation absent)?

---

# W. NEW MATHEMATICAL OBJECT

**Definitions.**

| Name | Definition |
|---|---|
| Ladder | `Λ = (B_m, d_m)_m` (`Ladder`), where `B_m` is an absolute bound and `d_m` a differential bound, typically `d_m(i,k) = min(L_m·ρ_m(i,k), 2B_m)` for a similarity pseudometric `ρ_m` |
| Plan | `S ⊆ [n] × [M]`, with cost `c(S) = Σ_{(i,m)∈S} c_m` plus shot costs |
| Admissible set | `𝒜(S,y) = {(μ,b) : b admissible on S (Admissible), y = μ + b on S (Reproduces)}` |
| Certification graph | `𝒢(S,y)`: nodes are the candidates plus a reference node. Constraint edges (`consOf`): `i→k` with weight `y_{k,m} − y_{i,m} + d_m(i,k)` for each shared level `m`; `ref→i` with weight `y_{i,m} + B_m`; `i→ref` with weight `B_m − y_{i,m}`. |
| Certification distance | `D_S(i→j)` = shortest-path weight from `i` to `j`. `i ≻ j` is certified iff `D_S(i→j) < 0`. |
| Decision-required resource | `R*_dec = min{c(S) : every cross pair has D_S < 0}` |

**Operational meaning.**
* `D_S(i→j)` is the worst-case (most unfavourable) value of `μⱼ − μᵢ` still consistent with the
  evidence. Negative means that `i` beats `j` for every admissible explanation of the data.
* `R*_dec` is the least computation that makes the decision certain under the stated error model.

**Relation to known concepts.**
* It is an identified set (partial identification) and a difference-constraint LP. Its duality is
  proved here in Lean. It specialises to DRQR boxes when `d ≡ 2B`.
* It is the worst-case counterpart of the Laplacian/least-squares geometry of FEP networks (S4, S5,
  HodgeRank).

**Is it genuinely distinct?**
* As a concept (identified set), no.
* As a structure (multi-level cancellation ⇒ shortest-path certificates with bridges; planning over
  it), not found in the literature searched.
* We therefore present it as a **formulation**, not as a new concept.

**Computability.**
* Bellman–Ford, `O(|V||E|)`, per certification check. All cross pairs: `O(n³)`.
* Negative cycles are detected in the same pass.

**Measurable quantities.** The empirical `d_m(i,k)` on reference data, `D_S` and `R*_dec` (by
integer programming on small instances).

**Theorems enabled.** Section X.

**Experimental validation.** Section AC.

**Formal content (LEAN, `RequestProject/Stage4.lean`):**

| Result | Lean name |
|---|---|
| chain bound | `chain_bound` |
| certificate soundness | `chain_certifies`, `certificate_sound` |
| exactness | `exists_potential_of_no_negative_chain`, `consOf_complete`, `certified_iff_negative_chain` |
| falsification | `negative_cycle_refutes`, `data_refute_model` |
| finite-shot widening | `widen_admissible` |
| pair converse | `pair_reversal` |
| separation from DRQR | `cancellation_beats_absolute_floor` |
| bridging | `bridge_certifies`, `bridge_necessary` |
| non-separability | `level_need_is_pairwise` |
| hardness gadget | `gadget_certified_iff`, `gadD_symm`, `gadD_triangle`, `gadget_plan_cost_ge`, `gadget_plan_of_hitting_set` |

---
# X. THEOREM PACKAGE

Setting: ladder `Λ = (B_m, d_m)` with symmetric `d_m`; plan `S`; data `y`; finite-shot radii `r`.

| # | Statement | Status | Evidence |
|---|---|---|---|
| **T1** Identifiability | For data consistent with the model, `i ≻ j` holds for every admissible instance ⇔ there is a chain of generated constraints from `i` to `j` of negative weight (certification distance `< 0`). TopK is identified ⇔ this holds for every (selected, rejected) pair. | **PROVED** (pairwise, LEAN); top-k lifting HAND and immediate | `certified_iff_negative_chain`, `certificate_sound`, `consOf_complete`, `exists_potential_of_no_negative_chain` |
| T1a Bridging | There are instances in which two candidates never share a level, no certificate exists without a third candidate evaluated at two levels, and one exists with it | **PROVED** (LEAN, explicit instance) | `bridge_certifies`, `bridge_necessary` |
| T1b Separation from absolute-bias certification | There are instances certified under cancellation that admit a reversal under the absolute (DRQR) class at the same level | **PROVED** (LEAN) | `cancellation_beats_absolute_floor` |
| T1c Model falsification | A negative cycle ⇒ no admissible instance reproduces the data | **PROVED** (LEAN) | `data_refute_model` |
| **T2** Impossibility | If no negative chain exists, there is an admissible instance with `μⱼ ≥ μᵢ` reproducing the same data. So *any* procedure whose observations depend only on the biased means (any shots, any adaptivity) errs on one of the two instances with probability ≥ ½, and a δ-correct procedure certifies with probability ≤ δ. | **PROVED** at the identifiability level (LEAN: T1 (⇒) direction; `pair_reversal` for single-level pairs). The probabilistic wrapper reuses the Stage-2/3 two-point lemmas (`bias_limited_error_ge_half`, `bias_limited_joint_certify_le`); stating it for the graph model is **PROVABLE NOW** (routine). | — |
| **T3** Resource complexity | Computing `R*_dec` (minimum-cost plan making TopK identifiable, infinite shots, unit costs) is NP-hard, even for pseudometric differential bounds and k = 1. | **PROVED** (reduction core LEAN; polynomiality HAND) | `gadget_certified_iff`, `gadD_symm`, `gadD_triangle`, `gadget_plan_cost_ge`, `gadget_plan_of_hitting_set` |
| T3a Non-separability | The level a candidate needs depends on a pair quantity. No rule that assigns levels from a candidate's own data can be optimal. | **PROVED** (LEAN) | `level_need_is_pairwise` |
| T3b Tractable cases | (i) one level; (ii) levels totally ordered with nested `d_m` and monotone costs, no bridging benefit ⇒ polynomial (greedy per pair / shortest path with node costs). | (i) PROVABLE NOW; (ii) **PLAUSIBLE** | — |
| **T4** Algorithm correctness | The certification-graph certifier (Y) run on finite-shot data with the widened ladder `(B_m + r_max, d_m + r_i + r_k)` never outputs a wrong certified label at any round, with probability ≥ 1 − δ, for any stopping rule and any adaptive choice of evaluations. MODEL-VIOLATION is raised only if the bias class is false or a coverage event fails. | **PROVABLE NOW.** Ingredients in LEAN: `widen_admissible`, `certificate_sound`, `data_refute_model`, Stage-2 `certified_labels_anytime`. The assembly is not formalised. | — |
| **T5** Adaptive / resource overhead | Against the best plan *with known means*: (a) the per-evaluation-node doubling overhead ≤ 4 (as Stage 2, #15); (b) the planning overhead of a greedy or LP-rounding planner relative to `R*_dec`: `O(log(#cross pairs))` if certification planning is a submodular cover. | (a) **PLAUSIBLE** (Stage-2 argument per node); (b) **UNKNOWN**. Coverage by paths is not obviously submodular (bridges create complementarities), so (b) may be **LIKELY FALSE** in general. | — |
| **T6** Near-optimality / matching lower bound | Instance-dependent lower bound: `E[cost] ≥ log(1/δ)·inf_{w∈plans} max_{alt} (...)`, a transportation program in which alternatives range over admissible (μ, b) pairs that reverse a cross pair. There is a matching upper bound for a tracking planner. | **REQUIRES NEW THEORY** (Garivier–Kaufmann-type argument with a set-valued bias adversary; the alternative set is a union of polyhedra). The central open theorem. | — |
| **T7** Quantum / molecular special cases | (a) **Epoch common mode.** If `b_{i,m,e} = c_{m,e} + u_{i,m,e}` with `|u| ≤ β_m` (a common offset per calibration epoch `e`), then `d = 2β_m` within an epoch and `2B_m` across epochs. The common part cancels exactly (shift invariance, `inTopK_add_const`, LEAN). Scheduling competitors into shared epochs is T3 with levels = (method, epoch), hence NP-hard in general. (b) **Shared protein.** The protein term cancels from ligand ranking (`binding_rank_protein_invariant`, LEAN). (c) **Congeneric ligands with `d = L·(perturbation size)`.** `D_S` reduces to a metric shortest path; certification of a pair at one level needs `yᵢ − yⱼ > min(L·ρ, 2B)` + noise (`pair_reversal` gives the converse). | (a) **PROVABLE NOW** (modelling step + T1/T3); (b) **PROVED**; (c) **PROVED** for the pair converse, sufficiency immediate | — |
| T8 (conjecture) Bias–variance aggregation | The minimax half-width for `μᵢ − μⱼ` under bounded differential bias and independent noise is `min_f Σ_m ‖div f_m‖_{BL*(d_m, B_m)} + z·‖f‖_{Σ}` over unit flows. It interpolates between shortest path (σ → 0) and effective resistance (bias → 0). | **PLAUSIBLE** | — |

**Things we do NOT claim.**
* T5(b) and T6 are not established.
* "Per-candidate routing is within a constant factor of optimal" is **false** in general: T3a, and
  the Stage-3 multi-level negative result #20.

---

# Y. NEW ALGORITHM

**Certification-Graph Certifier with coupled planning (CGC).** This is a specification, not an
implementation.

```
Input: candidates [n], levels [M] with costs c_m, calibrated ladder (B_m, d_m), per-shot noise s_m,
       k, δ, budget C_max.
State: for each evaluated (i,m): running mean ŷ_{i,m}, shots N_{i,m}, radius r_{i,m} from an
       anytime confidence sequence with risk δ/(#nodes · schedule)   [Stage-2 union bound]
Loop:
 1. Build the widened graph G: edges i→k per shared level m, with weight
    ŷ_{k,m} − ŷ_{i,m} + d_m(i,k) + r_{i,m} + r_{k,m}; reference edges with B_m + r.
 2. Bellman–Ford from every candidate (or Floyd–Warshall).
    If a negative cycle exists → label MODEL-VIOLATION, report the cycle, stop.   [T1c/T4]
 3. For each candidate i: CERT-IN if D(i→j) < 0 for at least n−k candidates j (i is certainly above
    n−k others, so at most k−1 can beat it); CERT-OUT if D(l→i) < 0 for at least k candidates l;
    else UNRESOLVED.   [T1, three-state + alarm]
 4. If all labels are certified, or the cost reaches C_max → output labels (+ futility flags:
    pairs whose distance stays ≥ 0 even with r → 0 at every available level).
 5. Planning step (coupled): over candidate actions a = (i, m, Δshots), including
      – refining an existing node,
      – adding a new level for an ambiguous candidate,
      – adding a bridge node (candidate not ambiguous itself)          [T1a]
      – adding competitors to a common level / epoch batch             [T7a]
    pick the action maximising Σ_{critical cross pairs} [reduction of max(0, D(i→j))] / cost(a),
    evaluated with the optimistic post-action radius. Small instances: exact ILP over the next
    batch. Execute the action; update ŷ, r.
```

**Correctness.** T4 (provable now). **Cost guarantee:** OPEN (T5, T6).

**What is new versus LUCB / DRQR-S / MF-BAI:**
1. certificates are paths, not intervals;
2. actions include bridges and co-level batching;
3. the fourth state, MODEL-VIOLATION;
4. the level is chosen per *pair*, not per candidate.

**What is not new:** the anytime union bound, doubling schedules and greedy cost-effectiveness
selection.

---

# Z. NEW ARCHITECTURE

The architecture is forced by the problem; no component is decorative.

```
(1) Candidate set (given; any generator)
      ↓
(2) Cheap level on all candidates
      ↓
(3) Bias-class calibration on a reference subset evaluated at several levels:
    estimate B_m and the differential envelope d_m(i,k) = min(L_m·ρ_m(i,k), 2B_m) with a
    chosen similarity ρ_m (e.g. fingerprint / perturbation size / active-space and circuit match /
    same-epoch indicator), using upper-quantile or conformal envelopes; hold-out validation.
      ↓
(4) Certification graph (T1): distances, labels, negative-cycle audit
      ↓
(5) Coupled planner (Y.5): bridges, co-level batches, epoch batching for quantum levels
      ↓
(6) Targeted evaluations: higher classical level / quantum level (active-space VQE ± mitigation)
      ↓
(7) Back to (4) until certified, futile, violated or out of budget
      ↓
(8) Output: CERT-IN / CERT-OUT / UNRESOLVED / MODEL-VIOLATION, with the certificate paths
    (human-auditable: "i beats j because i~k at level A and k~j at level B")
```

Step (3) is where the method can fail (misspecified class). Steps (4)'s audit and RQ5 exist to
measure that failure.

---

# AA. QUANTUM ROLE

**Quantum-necessity test** (replace the quantum estimator with a classical one with identical bias,
variance, cost and confidence):

| Result | Disappears? |
|---|---|
| T1–T6 | **No**. They are estimator-agnostic. |
| T7a (epoch scheduling) | The *mathematics* survives (it becomes batch or plate effects), but the *instance* and its parameters are specific to quantum hardware: calibration drift, shared readout/gate noise within an epoch. |
| Scientific capability | "Decide which comparisons need the quantum level, and schedule competitors so that shared device error cancels" survives classically as "which comparisons need the expensive level". |

**Quantum-specific novelty: low (1/5).** The honest statement is that quantum computation is the
**most expensive level with a distinctive error structure**:
* common-mode within an epoch;
* active-space truncation errors that may cancel for matched active spaces (S12);
* mitigation bias that may be similar for structurally similar circuits.

The Stage-4 direction gives a principled way to use that structure and to test whether it exists
(RQ3). Nothing here constitutes a quantum algorithm or a quantum advantage, and no such claim may be
made without experimental evidence.

---

# AB. MOLECULAR / SCIENTIFIC ROLE

* **Where it matters:** decisions among *similar* molecules, where systematic error cancellation is a
  long-standing practice:
  * congeneric series in lead optimisation (RBFE practice; S4–S8);
  * isomer and conformer energy rankings;
  * homodesmotic / CBH reaction sets (S11, S12).
* **What the theory predicts**, falsifiably:
  * cheap levels suffice for close analogues;
  * the expensive level is needed for scaffold-hopping comparisons;
  * bridge compounds (an intermediate analogue evaluated at two levels) can replace expensive
    evaluations of the compounds of interest.
* **What we do not claim:** clinical or drug-discovery impact. Experimental affinities have their own
  noise (S8 reports variability between assays). Ground truth for "the decision" is therefore defined
  relative to a reference level or to experiment, with its uncertainty stated.

---

# AC. EXPERIMENTAL PLAN (design only; nothing has been run)

| ID | Purpose | Data / simulator | Procedure | Primary outcome | Kill criterion |
|---|---|---|---|---|---|
| **E0** | **Premise test (H1)** | GMTKN55 (S26: many methods with reference values), MultiXC-QM9 (S25: several functionals and basis sets; reference levels to be verified in the data files) | For each cheap level m: residual `b_{i,m} = y_{i,m} − y_{i,ref}`; plot the empirical envelope of `|b_i − b_k|` against similarity ρ(i,k) and compare with `2·B_m` (upper quantiles); held-out coverage of the fitted envelope | ratio `d_m(ρ)/(2B_m)` for near neighbours | if `d_m/(2B_m)` ≳ 0.7 for near neighbours on most levels, **abandon R1** |
| E1 | Synthetic mechanism study | generator: clustered chemical space; bias = cluster offset + Lipschitz field + idiosyncratic term; levels with (c_m, s_m, B_m, L_m) | CGC vs baselines across regimes: similar / dissimilar / mixed / bridges available / adversarial biases at the bound / misspecified class (κ·true bound) | cost to full certification; % certified at budget; false-certification rate | none (mechanism) |
| E2 | Chemistry replay | E0 datasets, top-k over reaction or isomer energies, with the reference level as the ground truth | offline replay with cached values + simulated shot noise | as E1 + calibration coverage | no gain over DRQR-S at equal false-certification rate in the similar regime |
| E3 | FEP replay | S8 benchmark (public), FEP as a level with bias vs experiment; `d` from perturbation size | top-k ligands per target | certified decisions per cost vs a variance-optimal network (S4/S5) | no gain over A-optimal design |
| E4 | Quantum level (simulated) | Qiskit Aer, small molecules / reactions (4–12 qubits, e.g. H₂, LiH, H₂O, NH₃, small hydrocarbons in minimal active spaces), noise models with drifting parameters to emulate epochs; ZNE on/off | measure the within-epoch vs cross-epoch differential bias; run CGC with epoch-aware batching | RQ3 answer; quantum-cost saving | no within-epoch cancellation ⇒ report negative (legitimate) |
| E5 | Failure regimes | E1–E4 | ties, dissimilar candidates, violated bounds | alarm rate, degradation curves | — |

**Baselines.**

| ID | Baseline |
|---|---|
| B0 | Uniform refinement |
| B1 | DRQR-S (absolute bias, per-candidate) |
| B2 | Single-fidelity LUCB at the top level |
| B3 | MF-BAI-style algorithm treating the top level as exact (misspecified by design) |
| B4 | Variance-optimal pair network (S4/S5 style) + interval ranking |
| B5 | Bayesian multi-fidelity GP / Δ-learning posterior ranking (S17 style) with credible intervals |
| B6 | Oracle planner: ILP with known means, small instances |

**Statistics.**
* Paired designs (the same instance and seed across methods).
* ≥ 30 instances per regime; sample sizes fixed by a pilot power analysis.
* Bootstrap confidence intervals for cost ratios.
* Exact binomial confidence intervals for false-certification rates against δ.
* Pre-registered kill criteria (table above).

---

# AD. DATASET / SIMULATION / HARDWARE REQUIREMENTS

| Item | Requirement | Notes |
|---|---|---|
| GMTKN55 | public; reaction energies and reference values for many methods (S26) | sizes and licence to be checked before use |
| MultiXC-QM9 | public (S25); multi-level DFT energies on QM9 molecules | which levels serve as reference must be verified in the data description |
| FEP benchmark | public set from S8 (Ross et al.) | experimental noise ⇒ the decision ground truth has uncertainty |
| Simulator | Qiskit Aer (statevector + noise models), PySCF for integrals and active spaces | 4–12 qubits, shallow UCC-type or hardware-efficient ansätze; mitigation by ZNE (folding) |
| Hardware | **not required** for the main claims; optional micro-probe of within-epoch cancellation | simulation-only evidence is acceptable for a methods claim if it is labelled as such |
| Compute | CPU cluster for replay; Aer runs are small | — |
| Formal | Lean 4 + Mathlib (this repository) | `lake build` |

---

# AE. CLAIM–EVIDENCE MATRIX

| Claim | Evidence | Closest prior | Exact difference | Confidence | Search limitation |
|---|---|---|---|---|---|
| Under bounded differential bias across several levels, pairwise identifiability is exactly a negative certification distance (shortest path) | LEAN (`certified_iff_negative_chain`) | partial identification; difference-constraint LP (textbook); S2 (single network, statistical) | multi-level worst-case class; exact encoding proved | **HIGH** (math) / MEDIUM (novelty) | textbook LP fact; novelty rests on the model, not the duality |
| Cancellation can certify below DRQR's absolute bias floor | LEAN (`cancellation_beats_absolute_floor`) | DRQR; RBFE practice (informal) | formal separation | HIGH (math) / MEDIUM (novelty: expected by chemists) | — |
| A non-ambiguous bridge evaluation can be necessary for certification | LEAN (`bridge_certifies`, `bridge_necessary`) | LUCB/DRQR refine only ambiguous arms; FEP networks use intermediates for variance | worst-case bias version and its planning consequence | HIGH (math) / MEDIUM (novelty) | FEP intermediates literature not searched in full text |
| Minimum-cost certification planning is NP-hard | LEAN reduction core + HAND polynomiality | set cover / hitting set; design of FEP networks (variance) | the certification model itself | HIGH (math) / MEDIUM (novelty) | no Scholar full-text search for "certification planning NP-hard" |
| No per-candidate routing rule is optimal under cancellation | LEAN (`level_need_is_pairwise`) | DRQR, MF-BAI (per-arm fidelity) | — | HIGH | — |
| Cross-level negative cycles falsify the bias model | LEAN (`data_refute_model`) | cycle-closure checks (S2), which are single-level | cross-level; worst-case | HIGH (math) / MEDIUM (novelty) | — |
| δ-correct anytime certifier (T4) | ingredients LEAN; assembly by hand | Stage 2; LUCB | graph certificates | MEDIUM until assembled | — |
| Similar molecules have much smaller differential than absolute bias at cheap levels (H1) | **none yet** (qualitative literature: S11, S12, RBFE practice) | Δ-ML success (indirect) | quantified envelope | **LOW** until E0 | — |
| Savings over DRQR-S / LUCB / variance-optimal networks | **none** | — | — | **NONE** (no claim allowed) | — |
| Quantum-specific benefit (epoch cancellation) | none | S1 (shared device noise, Gaussian, fixed allocation) | worst-case + scheduling | LOW | hardware drift literature not searched |
| Instance-optimal cost (T6) | none | Poiani 2024; KCG | — | none (open) | — |

---

# AF. HOSTILE REVIEWER ATTACK

**Reviewer 1 — theoretical ML / bandits.**
* *Strongest objection:* "Widening intervals by known bounds is standard; your graph is a
  difference-constraint LP; NP-hardness of a covering problem is unsurprising."
* *Closest prior:* LUCB, Poiani 2024, Mukherjee 2021.
* *Missing theorem:* an instance-dependent lower bound (T6) and any approximation guarantee.
* *Possible fatal flaw:* the adaptive algorithm has no cost guarantee.
* *Required revision:* prove T6 or at least a two-level special case with matching bounds; otherwise
  present the work as a formulation plus hardness plus empirical study.

**Reviewer 2 — quantum computing.**
* *Strongest objection:* "Nothing is quantum; decision-aware QEM already exists (S1)."
* *Missing experiment:* evidence that quantum levels exhibit small within-epoch or matched-active-space
  differential bias.
* *Possible fatal flaw:* quantum used as decoration.
* *Required revision:* present quantum as the application level; run E4; report a negative result if
  cancellation is absent.

**Reviewer 3 — statistics / decision theory.**
* *Strongest objection:* "The bias class is assumed; worst-case certificates are only as good as
  `(B, d)`; you are doing partial identification."
* *Closest prior:* Manski-type partial identification; bias-aware inference (S15); S20/S21.
* *Missing:* a calibration procedure with coverage for `d_m` and robustness to misspecification (R4).
* *Required revision:*
  * a calibration step with held-out coverage;
  * degradation bounds;
  * the MODEL-VIOLATION alarm rate;
  * a comparison with a Bayesian competitor (B5).

**Reviewer 4 — quantum chemistry / molecular science.**
* *Strongest objection:* "Error cancellation between similar molecules is textbook; FEP networks
  already exploit it; what does a chemist gain?"
* *Missing experiment:* a replay on real multi-level data showing more certified decisions per cost,
  and cases where the bridge / expensive-level predictions are right.
* *Possible fatal flaw:* H1 is weak for the levels that matter (e.g. force fields vs experiment).
* *Required revision:* E0 before anything else; state clearly which chemistry tasks are in scope.

**Reviewer 5 — Q1 editor.**
* *Objection:* "Is this a methods paper, a theory paper or a chemistry paper?"
* *Required revision:* choose one primary audience. The recommendation is a methods/statistics venue,
  with chemistry replay as validation and quantum as the forward-looking application. Keep the
  claims proportional (no "first", no advantage claims).

**Revisions adopted into the problem.**
1. The problem is framed as "bound, not identify".
2. The calibration + alarm step (Z.3, T1c) is part of the method, not an afterthought.
3. E0 is a hard gate.
4. T6 is the declared central open theorem, with a fallback: two-level matching bounds.
5. Quantum is demoted to the application layer, with T7a as its only special theorem.

---

# AG. DRQR FATE

**Option C: DRQR's mathematics becomes the foundation of a new research problem.**
* DRQR is exactly the special case `d_m ≡ 2B_m` (no cancellation information) of the certification
  graph. Its converse, anytime wrapper, doubling analysis, shift invariance and Lean base are reused.
* Its *headline* (absolute-bias top-k certification) is not kept as the contribution. Stage 3 showed
  that it is modest, and Stage 4 shows that it is also mis-matched to how chemistry errors behave.
* **Fallback:** if E0 rejects H1, revert to Option A. DRQR would then be a modest, formally verified
  methods note (exact all-levels-biased threshold + negative multi-fidelity result + certifier), with
  no stronger claim.

The choice is not driven by sunk cost. Option D (abandon) was considered; it would discard verified
assets that are exactly the special case needed.

---

# AH. FINAL NOVELTY CLAIM (hedged; to be re-tested after E0 and a full-text search)

> *Among the works we retrieved (arXiv, Crossref-indexed journals and proceedings, Europe PMC; see
> `literature/`), we found none that certifies a selection decision when (i) no fidelity level is
> exact, (ii) systematic errors are only partially shared between candidates evaluated at the same
> level, with a similarity-dependent bound, and (iii) the analyst chooses which candidate–level
> evaluations to perform. For this setting we give:*
> * *an exact characterisation of which pairwise orders are certifiable, as negative shortest-path
>   distances in a certification graph, with a machine-checked proof;*
> * *formal separations showing that cancellation-aware certificates can succeed below the absolute
>   bias floor, and can require evaluating candidates that are not themselves ambiguous (bridges);*
> * *NP-hardness of minimum-cost certification planning, and the non-optimality of any per-candidate
>   fidelity rule;*
> * *a four-state δ-correct certifier that also detects violations of the assumed error model.*
>
> *Whether this changes what can be certified in practice depends on the empirical size of
> differential versus absolute bias, which we test on multi-level quantum-chemistry data and on
> simulated quantum levels.*

We avoid "first", "novel framework" and any quantum-advantage wording.

---

# AI. EXACT EXECUTION PLAN

| Phase | Task | Output | Gate |
|---|---|---|---|
| P0 | **E0 premise test** on GMTKN55 and MultiXC-QM9: empirical differential-bias envelopes against similarity, per level | `analysis/E0_report.md`, figures, fitted `(B_m, L_m)` with held-out coverage | **Kill if `d/(2B)` ≳ 0.7 for near neighbours** |
| P0' | Full-text search: Google Scholar / Scopus for "error cancellation" × "certif*/guarantee" × "ranking/selection"; FEP-network design papers since 2019 in full text; patents (Espacenet/Google Patents) for "multi-fidelity screening certification" | `literature/STAGE5_SEARCH.md` | Kill or narrow AH if a direct precedent appears |
| P1 | Theory: (a) formal T4 assembly in Lean (graph certifier + anytime union bound); (b) T2 probabilistic wrapper for the graph model; (c) attempt T6 in the two-level, k = 1 case; (d) T3b tractable case | Lean files + proofs | G3 passes if (c) or a planning approximation result is obtained |
| P2 | Algorithm spec → implementation of CGC + baselines B0–B6 (only after P0 passes) | code + unit tests against Lean-verified small cases | — |
| P3 | E1 (synthetic), E2 (chemistry replay), E3 (FEP replay) | results with pre-registered analysis | pre-registered kill criteria |
| P4 | E4 (quantum level, simulated), E5 (failure regimes) | RQ3/RQ5 answers, including negative results | — |
| P5 | Writing (abstract/introduction only now) | manuscript | readiness gates |

---

# AJ. EXACT NEXT ACTION

## EXACT NEXT ACTION

Run the E0 premise test: on GMTKN55 and MultiXC-QM9, measure for every cheap level how the empirical differential bias |bᵢ − bₖ| between similar molecules compares with twice the absolute bias bound, and abandon the certification-graph direction if near-neighbour cancellation is weak (ratio ≳ 0.7).
