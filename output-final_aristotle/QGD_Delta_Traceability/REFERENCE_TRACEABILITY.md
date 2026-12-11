# QGD-Δ — Reference traceability

> Documentation / provenance audit only. Every value in this file was read from committed evidence files;
> no experiment, model fit, feature computation or statistical test was run, and no manuscript, code,
> configuration or result file was modified.

Every reference of the final manuscript (`## 13. References`, 30 entries) is traced as
REFERENCE → MANUSCRIPT LOCATION(S) → STATEMENT IT SUPPORTS → VERIFICATION RECORD → (where the cited method is
implemented) CODE LOCATION.

* Citation locations were found by parsing the bracketed citation numbers in the manuscript body (numbers 1–30;
  confidence intervals such as `[39, 92]` are excluded) and compared with the 'Cited in' column of
  `QGD_Delta_Manuscript/07_FINAL_REFERENCE_AUDIT.md`.
* Verification records: `QGD_Delta_Reproducibility/results/references/reference_verification.json` (produced earlier by
  `scripts/verify_references.py`; no network access was used by this audit, and no reference was re-checked).
* Status rule: **VERIFIED** = full-text-verified record, citation locations agree with 07, code link (if any) resolves;
  **PARTIALLY TRACEABLE** = metadata-only record (claim not checked against the text); **NOT TRACEABLE** = no
  identifier and no verification evidence; **CONFLICT** = citation locations or code link disagree.

Status counts: VERIFIED: 18, PARTIALLY TRACEABLE: 11, NOT TRACEABLE: 1, CONFLICT: 0.

| # | Key | DOI / arXiv | Verification record | Cited in (parsed) | Matches 07 | Statement supported | Implementation link | Status |
|---|---|---|---|---|---|---|---|---|
| 1 | `bannwarth2019` | doi:10.1021/acs.jctc.8b01176 | METADATA VERIFIED; claim NOT full-text verified | §1, §2, §3.4 | yes | Definition of the GFN2-xTB tight-binding method. | `analysis/E0/scripts/prep_qm9.py:14` | PARTIALLY TRACEABLE |
| 2 | `vovk2005` | doi:10.1007/b106715 | METADATA VERIFIED; claim NOT full-text verified | §1, §2 | yes | Conformal prediction (monograph). | — (cited for context, not implemented) | PARTIALLY TRACEABLE |
| 3 | `papadopoulos2002` | doi:10.1007/3-540-36755-1_29 | METADATA VERIFIED; claim NOT full-text verified | §1, §2 | yes | Inductive (split) conformal prediction for regression. | `QGD_Delta_Reproducibility/src/certification.py:27`; `analysis/E1/scripts/e1_common.py:22` | PARTIALLY TRACEABLE |
| 4 | `lei2018` | doi:10.1080/01621459.2017.1307116; arXiv:1604.04173 | FULL-TEXT VERIFIED (arXiv version; claim phrases found) | §1, §2, §3.11 | yes | Split conformal prediction gives finite-sample marginal coverage at least 1-α under exchangeability. | `QGD_Delta_Reproducibility/src/certification.py:27`; `analysis/E1/scripts/e1_common.py:17` | VERIFIED |
| 5 | `angelopoulos2023` | doi:10.1561/2200000101; arXiv:2107.07511 | FULL-TEXT VERIFIED (arXiv version; claim phrases found) | §1, §2, §3.11 | yes | Tutorial reference for split conformal; quantile at rank ceil((n+1)(1-α)). | `analysis/E1/scripts/e1_common.py:17` | VERIFIED |
| 6 | `ramakrishnan2015` | doi:10.1021/acs.jctc.5b00099; arXiv:1503.04987 | FULL-TEXT VERIFIED (arXiv version; claim phrases found) | §1, §2 | yes | Δ-learning: a model learns the difference between a low-level and a high-level quantum-chemical property. | `analysis/QML/scripts/qml_main.py:33` | VERIFIED |
| 7 | `henry2021qek` | doi:10.1103/PhysRevA.104.032416; arXiv:2107.03247 | FULL-TEXT VERIFIED (arXiv version; claim phrases found) | §1, §2 | yes | Graph-dependent Hamiltonian time evolution with measured observables used to build a graph kernel. | `analysis/QML/scripts/qgd.py:70` | VERIFIED |
| 8 | `albrecht2023` | doi:10.1103/PhysRevA.107.042615; arXiv:2211.16337 | FULL-TEXT VERIFIED (arXiv version; claim phrases found) | §1, §2 | yes | Graph-encoded Hamiltonian dynamics run on a neutral-atom processor as a graph feature map. | — (cited for context, not implemented) | VERIFIED |
| 9 | `huang2021power` | doi:10.1038/s41467-021-22539-9; arXiv:2011.01938 | FULL-TEXT VERIFIED (arXiv version; claim phrases found) | §1, §2 | yes | Classical models trained on data can match quantum models; projected quantum kernels; advantage requires specific conditions. | — (cited for context, not implemented) | VERIFIED |
| 10 | `thanasilp2024` | arXiv:2208.11060 | FULL-TEXT VERIFIED (arXiv version; claim phrases found) | §1, §2 | yes | Quantum kernel values can concentrate exponentially, limiting trainability with finite shots. | — (cited for context, not implemented) | VERIFIED |
| 11 | `bowles2024` | arXiv:2403.07059 | FULL-TEXT VERIFIED (arXiv version; claim phrases found) | §1, §2 | yes | Large-scale QML benchmarks: tuned classical baselines are generally not outperformed. | — (cited for context, not implemented) | VERIFIED |
| 12 | `ramakrishnan2014` | doi:10.1038/sdata.2014.22 | FULL-TEXT VERIFIED (open publisher full text; claim phrases found) | §2 | yes | QM9: ~134k small organic molecules with up to nine heavy atoms (C, N, O, F). | `analysis/E0/data/qm9_molecules.csv` | VERIFIED |
| 13 | `narayanan2019chemsci` | doi:10.1039/c9sc02834j | METADATA VERIFIED; claim NOT full-text verified | §2, §3.1, §3.3 | yes | G4(MP2) energies for the QM9 molecules. | `analysis/E0/scripts/prep_qm9.py:21` | PARTIALLY TRACEABLE |
| 14 | `curtiss2007g4mp2` | doi:10.1063/1.2770701 | METADATA VERIFIED; claim NOT full-text verified | §2, §3.3 | yes | Definition of the G4(MP2) composite method. | `analysis/E0/scripts/prep_qm9.py:21` | PARTIALLY TRACEABLE |
| 15 | `nandi2023` | doi:10.1038/s41597-023-02690-2 | FULL-TEXT VERIFIED (open publisher full text; claim phrases found) | §2, §3.1 | yes | MultiXC-QM9: QM9 energies at many approximate levels including GFN2-xTB and DFT functional/basis combinations. | `analysis/E0/scripts/prep_qm9.py` | VERIFIED |
| 16 | `hirschfeld2020` | doi:10.1021/acs.jcim.0c00502; arXiv:2005.10036 | FULL-TEXT VERIFIED (arXiv version; claim phrases found) | §2 | yes | Uncertainty quantification for molecular property prediction. | — (cited for context, not implemented) | VERIFIED |
| 17 | `pernot2022` | doi:10.1063/5.0084302; arXiv:2201.01511 | FULL-TEXT VERIFIED (arXiv version; claim phrases found) | §2 | yes | Calibration of prediction uncertainty in computational chemistry. | — (cited for context, not implemented) | VERIFIED |
| 18 | `dunn2023` | doi:10.1080/01621459.2022.2060112 | METADATA VERIFIED; claim NOT full-text verified | §2 | yes | Conformal prediction with grouped / hierarchical data (exchangeability at the group level). | — (cited for context, not implemented) | PARTIALLY TRACEABLE |
| 19 | `rydbergattr2025` | arXiv:2509.09421 | FULL-TEXT VERIFIED (arXiv version; claim phrases found) | §2 | yes | Quantum evolution kernel with node attributes as local detunings and observables from multiple times. | — (cited for context, not implemented) | VERIFIED |
| 20 | `qrc2024` | arXiv:2412.06758 | FULL-TEXT VERIFIED (arXiv version; claim phrases found) | §2 | yes | Fixed quantum (reservoir) dynamics used as a molecular representation with a classical readout. | — (cited for context, not implemented) | VERIFIED |
| 21 | `schuld2019` | doi:10.1103/PhysRevLett.122.040504; arXiv:1803.07128 | FULL-TEXT VERIFIED (arXiv version; claim phrases found) | §2 | yes | Quantum states as feature maps for kernel methods. | — (cited for context, not implemented) | VERIFIED |
| 22 | `havlicek2019` | doi:10.1038/s41586-019-0980-2; arXiv:1804.11326 | FULL-TEXT VERIFIED (arXiv version; claim phrases found) | §2 | yes | Quantum-enhanced feature spaces / quantum kernel estimation. | — (cited for context, not implemented) | VERIFIED |
| 23 | `kautish2026` | doi:10.1063/5.0336022 | METADATA VERIFIED; claim NOT full-text verified | §2 | yes | Quantum-kernel Δ-learning has been used to correct a semiempirical method (PM7 reaction barrier heights). | — (cited for context, not implemented) | PARTIALLY TRACEABLE |
| 24 | `karton2012c8h8` | doi:10.1080/00268976.2012.698316 | METADATA VERIFIED; claim NOT full-text verified | §3.3 | yes | W1-F12 reference energies for C8H8 isomers (external set X2). | `analysis/QML/results/qml_external.json` | PARTIALLY TRACEABLE |
| 25 | `karton2012w1f12` | doi:10.1063/1.3697678 | METADATA VERIFIED; claim NOT full-text verified | §3.3 | yes | W1-F12 composite method. | `analysis/QML/results/qml_external.json` | PARTIALLY TRACEABLE |
| 26 | `shervashidze2011` | — | FULL-TEXT VERIFIED (open publisher full text; claim phrases found) | §3.10 | yes | Weisfeiler-Lehman subtree graph kernel. | `analysis/QML/scripts/compute_features.py:37` | VERIFIED |
| 27 | `rogers2010` | doi:10.1021/ci100050t | METADATA VERIFIED; claim NOT full-text verified | §3.10 | yes | Extended-connectivity (Morgan) fingerprints. | `analysis/QML/scripts/compute_features.py:57` | PARTIALLY TRACEABLE |
| 28 | `pedregosa2011` | arXiv:1201.0490 | FULL-TEXT VERIFIED (arXiv version; claim phrases found) | §3.10 | yes | scikit-learn library. | `analysis/QML/scripts/qml_main.py:56` | VERIFIED |
| 29 | `clopper1934` | doi:10.1093/biomet/26.4.404 | METADATA VERIFIED; claim NOT full-text verified | §3.11 | yes | Exact (Clopper-Pearson) binomial confidence interval. | `analysis/E1/scripts/e1_common.py:28` | PARTIALLY TRACEABLE |
| 30 | `holm1979` | — | NOT VERIFIED | §3.14 | yes | Holm step-down adjustment for multiple comparisons. | `QGD_Delta_Reproducibility/src/statistics.py:53`; `analysis/QML/scripts/qml_eval.py:73` | NOT TRACEABLE |

Notes

* Holm (1979) has no DOI/arXiv identifier; its bibliographic details could not be verified by the registry check and
  must be checked by the authors. The procedure itself is implemented in `src/statistics.py::holm` (verbatim logic of
  `analysis/QML/scripts/qml_eval.py::holm`).
* Metadata-only references are used for definitional or bibliographic statements (methods, data sets, standard
  statistics); their cited statements were not checked against the full text.
* FULL-TEXT VERIFIED means an automated keyword check of an openly available version (usually arXiv), not a reading of
  the published version.
