# STAGE 3 — Literature audit for research-question discovery

## Search record

* **Scripts**
  * `scripts/s3_literature.py`: the main search, 104 queries over the 17 required areas A–Q plus six candidate-specific
    adversarial groups X1–X6. It ran on 2026-09-30 and its output is `results/s3_literature.json`.
  * `scripts/s3_literature_supp.py`: the supplement. It re-ran the arXiv calls that failed in the main run and added
    40 further adversarial queries, written after screening the main results, aimed at disproving the novelty of the
    leading candidates. Its output is `results/s3_literature_supp.json`.
  * The run logs are `results/s3_literature_run.log` and `results/s3_literature_supp_run.log`.
* **Coverage:** 144 distinct queries and 2,610 unique records (title plus year, and abstracts where the source provides
  them).
* **Sources**
  * arXiv API: all-field AND of the query words, relevance-sorted, 20 records per query.
  * OpenAlex: full-text search with reconstructed abstracts, 20 records per query. Used for 83 of the 104 main queries,
    until its free daily budget ran out.
  * Crossref: bibliographic search, 12 records per query. Used for every supplementary query.
* **Gaps in coverage**
  * These queries have no arXiv result even after retry, because of rate limiting:
    * "anytime valid conformal prediction";
    * "mean-field classical simulation quantum dynamics features";
    * "quantum reservoir computing dequantization";
    * "label noise quantum chemistry reference errors machine learning";
    * the three "active feature acquisition" queries.

    Each of these still has OpenAlex or Crossref coverage.
  * Google Scholar, Scopus, Web of Science and patent databases were **not** accessible.
* **Screening.** Titles were screened for all records. Abstracts were screened for about 60 close records using
  regex-based relevance filters followed by manual reading. **No full text was read.** Author lists were not
  re-verified, so papers are identified by arXiv ID or DOI as retrieved.
* **Evidential weight.** arXiv AND-queries return 0 for many specific combinations. A missing hit is therefore **weak**
  evidence of absence. Every novelty statement in the main report is phrased as "within the searched literature".
* **Terminology confound.** In chemistry, "quantum machine learning" often means *classical* ML trained on
  quantum-chemistry data (e.g. 1909.01946 FCHL; 2203.15525). Such hits were coded as classical.

## Coded close records (abstract-level)

Overlap scale, as in Stages 1 and 2:
* 0 unrelated
* 1 conceptual
* 2 shared QML mechanism
* 3 shared molecular task
* 4 shared learning target
* 5 essentially the same method
* 6 experimentally equivalent

| ID (as retrieved) | Year | Topic | Relevant to | Overlap with that candidate |
|---|---|---|---|---|
| 10.1063/5.0336022 (J. Chem. Phys.) | 2026 | Quantum-kernel Δ-learning of PM7 barrier heights | A, C7 | 4 (C7) |
| 2608.17750 | 2026 | Transverse-field Ising dynamics features for graph learning; graph-pair Transformer (QDAGer) | D, C12, frozen representation | 3–4 (representation family); 3 (C12) |
| 2412.06758; 2609.11071 | 2024; 2026 | Quantum reservoirs for molecular property prediction | F, C8 | 2–3 |
| 2405.05205; 2408.03427 | 2024 | Hybrid and quantum GNNs for molecules | D | 1–2 |
| 2206.11740; 2506.09425; 2604.25631 | 2022–26 | Classical surrogates of QML models | E, C4 | 3 (C4) |
| 2307.06937; 2309.11647; 2505.15902; 2503.23931 | 2023–25 | Tensor-network and random-Fourier-feature dequantization | E, C4 | 2–3 |
| 2608.08433 | 2026 | Input-loading cost as a bottleneck for QML on classical data | E, C5 | 1 |
| 2403.07059 | 2024 | "Better than classical?" benchmarking of QML models | E, all | 1 (methodological) |
| 2608.18155 | 2026 | Calibration- and noise-aware attribution audit of QML (network intrusion) | E, H | 2 (attribution methodology) |
| 2304.03398 (also 10.1109/tqe.2023.3333224) | 2023 | Quantum conformal prediction using shot randomness | H, C1 | 3 (C1) |
| 2511.18225 | 2025 | Adaptive conformal prediction under time-varying QPU noise | H, C1 | 2–3 |
| 2501.10414 | 2025 | Quantum-enhanced conformal methods, multi-output | H | 1–2 |
| 2609.02781 | 2026 | Anytime-valid, fail-closed auditing of finite-shot QML classifiers | H, C1, C2 | 2 |
| **2605.14672 (AQKA)** | 2026 | Shot allocation over quantum-kernel entries weighted by downstream task sensitivity | X1, **C1** | **4 (C1)** |
| **2606.28833** | 2026 | The same for GP regression | X1, **C1** | **4 (C1)** |
| 2608.24891 | 2026 | Samples-vs-shots budget allocation with finite-shot generalisation bounds | X1, C1 | 3 |
| 2210.06971 | 2022 | Shot-frugal, robust quantum-kernel classifiers | X1, C1 | 3 |
| 2407.15776 | 2024 | Estimating the number of shots for quantum kernel methods | X1, C1 | 2 |
| 10.2139/ssrn.936445 and other Crossref records | — | Active feature-value acquisition (classical) | C1 | 2 (generic costly-feature acquisition) |
| 2311.12618 | 2023 | Limitations of measure-first protocols in QML | C1, C5 | 1–2 |
| 2007.08697 | 2020 | Energy differences by robust phase estimation | X2, **C2** | 3 |
| 2307.09825 | 2023 | Projective quantum phase-difference estimation of energy gaps | X2, **C2** | 3 |
| **2509.14917** | 2025 | Best-arm identification to reduce measurements in adaptive VQE | X2, **C2** | **3** (same statistical device, different decision) |
| 2103.06876 | 2021 | Benzyne isomer splittings on a quantum computer | K, C2 | 3 (task) |
| 2408.13244 | 2024 | Stability of the cyclic ozone isomer; prospects for quantum computation | K, C2 | 2 |
| 2104.14706; 2605.04915 | 2021; 2026 | Sequential quantum hypothesis testing | X2, C2 | 1–2 |
| 2512.13123 | 2025 | Anytime-valid confidence sequences as stopping rules | X2, C2 | 1–2 |
| 2209.11809; 2304.02377; 10.1109/wsc.2008.4736082 | — | Ranking & selection, OCBA, knowledge-gradient stopping | C2 | 2 (classical statistics of C2) |
| 2408.09537 | 2024 | Budget allocation for large-scale virtual screening (R&S) | C2 | 2 |
| 2202.01244 | 2022 | Cytochrome P450: classical vs quantum resource assessment | Q, C2, C3 | 1–2 |
| 2205.02879 | 2022 | ML of multireference character for screening | X3, C3 | 3 |
| 2002.12925; 2412.09423 | 2020; 2024 | QML predicting excited-state properties from ground-state wavefunctions | L, C5, C6 | 3 |
| 2410.18910; 2402.12708; 2401.15565 | 2024 | Conical intersections on quantum hardware and simulators | L, C6 | 3 |
| 2009.11417; 2109.04576 | 2020–21 | SA-OO-VQE; non-adiabatic couplings | L, C6 | 2–3 |
| 2504.07077 | 2025 | ML approach to quantum error mitigation for molecular energetics | C5 | 2 |
| 2208.02289 | 2022 | Classical ML correction of semiempirical barriers | M, C7 | 3 |
| 2410.11391; 10.1088/2632-2153/ad2cef; 2407.17087 | 2024 | Classical Δ-ML and multi-fidelity ML for quantum chemistry | A, J | 3 (paradigm) |
| 10.1038/s43588-025-00833-6; 2409.07190; 2410.00544 | 2024–25 | Multi-fidelity Bayesian optimisation guidelines for molecules | J, P | 1–2 |
| 10.1039/d0sc06805e | 2021 | Pool-based active learning for virtual screening | I, P | 1–2 |
| 10.1038/s41467-022-32550-3 | 2022 | Generalisation in QML from few training data | O, C8 | 2 |
| 2310.12033 (from Stage 2) | 2023 | Conformal drug-property prediction under covariate shift | N, C9 | 3 (C9) |
| 2110.09192; 2506.06599 (from Stage 2) | 2021; 2025 | Conformal training | G, C11 | 3–4 (C11) |

## What the audit changes relative to Stage 2

1. **Additional close work on the QGD representation family: 2608.17750.** It uses Ising-dynamics features for graph
   (pair) learning. This does not affect the frozen claims, which never assert representational novelty. It is a
   related-work citation obligation.
2. **Decision-sensitive shot allocation is published (2605.14672, 2606.28833).** Any finite-shot extension of QGD-Δ
   (candidate C1) must be framed as a narrow application, not as a new method.
3. **No retrieved work combines certified ML triage with anytime-valid stopping of quantum energy-difference
   estimation (candidate C2).** The individual components are established: gap estimation, best-arm identification for
   measurement cost, sequential testing, and ranking & selection.

## Limits

Abstract-level coding only. There was no access to Scholar, Scopus, Web of Science or patents, and some queries have no
arXiv coverage because of rate limiting. Preprints from 2026 were not checked for peer-review status. None of the
negative statements ("no study identified") should be read as a claim that no such work exists.
