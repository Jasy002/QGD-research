# QGD-Δ — Figure traceability

> Documentation / provenance audit only. Every value in this file was read from committed evidence files;
> no experiment, model fit, feature computation or statistical test was run, and no manuscript, code,
> configuration or result file was modified.

For Figures 1–5 the audit traces the generating script, the input files and the output artefact, and lists every
value typed by hand in the generator. Each typed value is compared with its evidence source. Plotted data points are
read from the result files listed under Input. The figures were **not** re-rendered: matplotlib is not available in
the audit environment, and figures are not modified.

**Figure 5 provenance note.** The manuscript embeds `fig5_finite_shot_three_setups.png`, written by
`generate_manuscript_supplement.py` (README step 13). `generate_figures.py` (README step 8, 'Figures 1–5') also writes
`fig5_finite_shot.png`, a two-panel figure with setups A and B only, which the final manuscript does **not** use. The
README step-8 description is therefore inaccurate for Figure 5 (gap G-07).

The docstring of `generate_figures.py` ("No scientific number is typed by hand") is not literally accurate for
Figures 1 and 3. Two scientific values per figure are hand-typed into the generator script; all typed values have been
verified against the underlying evidence and match exactly. All other figure elements (data plots, axis labels, bar
annotations, etc.) are generated automatically from the reproduction package. The partial traceability status reflects
the hand-typed nature of these specific values, not any inaccuracy in the figures themselves.


| Figure | Generation Script | Input Data | Output Artifact | Scientific Values | Manuscript Section | Status |
|---|---|---|---|---|---|---|
| Figure 1 | `generate_figures.py` | none (schematic) | `figures/fig1_workflow.png` (+ .pdf) | workflow schematic; no data-derived value except the typed ones | §3 (overview); Figure 1 caption | PARTIALLY TRACEABLE (2 hand-typed scientific value(s), matching evidence) |
| Figure 2 | `generate_figures.py` | `main_results.json` → dataset; `results/main_results/test_edge_certificates.csv` (model Q1) | `figures/fig2_split_certification.png` (+ .pdf) | (a) TRAIN/CAL/TEST molecules, formulas, graphs, pairs from dataset.*; (b) 1,534 QGD-Δ test pairs, 352 certified, 0 wrong (recounted from the CSV) | §3.11, §3.12 | VERIFIED |
| Figure 3 | `generate_figures.py` | `controls.json` → frozen_draw, caveats; `main_tests.json`; `main_results.json` | `figures/fig3_main_certificates.png` (+ .pdf) | bars: B0 287, QGD-Δ 352, MF 358, WL 523, FP 505, GB 615; bracket +65 [39.0, 92.0], exact Holm p 4.4e-06 | §4.1–§4.3 | PARTIALLY TRACEABLE (2 hand-typed scientific value(s), matching evidence) |
| Figure 4 | `generate_figures.py` | `stage2_summary.json` → representations.{Q,MF,C11}.{MSE,PD}.per_draw; `main_results.json` (B0, Q1) | `figures/fig4_stage2_draws.png` (+ .pdf) | per-draw certificates (20 per box), means/SDs, B0 = 287, frozen QGD-Δ = 352; jitter uses default_rng(0) for display only | §5 | VERIFIED |
| Figure 5 | `generate_manuscript_supplement.py` | `finite_shot_setupA.json`, `finite_shot_setupB.json`, `stage2_supplementary.json` → FS2, `main_results.json` | `figures/fig5_finite_shot_three_setups.png` (+ .pdf) | (a) setup A 10 runs; (b) setup B 20 + 10 runs; (c) setup C 2 × 20 draws; reference lines B0 = 287 and noiseless = 352 | §6 | VERIFIED |

## Details

### Figure 1 — PARTIALLY TRACEABLE

* Embedded in the manuscript as `../QGD_Delta_Reproducibility/figures/fig1_workflow.png`: **yes**; PNG and PDF present: **yes**; produced by `QGD_Delta_Reproducibility/scripts/generate_figures.py`: **yes**.
* Scientific values displayed: workflow schematic; no data-derived value except the typed ones.

Hand-typed entries in the generator:

| Generator line | Typed value | Meaning | Kind | Check against evidence |
|---|---|---|---|---|
| `QGD_Delta_Reproducibility/scripts/generate_figures.py:56` | 143 | CAL graphs | scientific count | matches evidence (143) |
| `QGD_Delta_Reproducibility/scripts/generate_figures.py:65` | 1–9 | qubit range | scientific count | matches evidence (1–9) |
| `QGD_Delta_Reproducibility/scripts/generate_figures.py:56` | 10 | pair descriptors (= len(FEATURES) in s1_qm9.py) | design constant | matches evidence (10) |
| `QGD_Delta_Reproducibility/scripts/generate_figures.py:56` | 0.05 | α | design constant | design constant |

### Figure 2 — VERIFIED

* Embedded in the manuscript as `../QGD_Delta_Reproducibility/figures/fig2_split_certification.png`: **yes**; PNG and PDF present: **yes**; produced by `QGD_Delta_Reproducibility/scripts/generate_figures.py`: **yes**.
* Scientific values displayed: (a) TRAIN/CAL/TEST molecules, formulas, graphs, pairs from dataset.*; (b) 1,534 QGD-Δ test pairs, 352 certified, 0 wrong (recounted from the CSV).

### Figure 3 — PARTIALLY TRACEABLE

* Embedded in the manuscript as `../QGD_Delta_Reproducibility/figures/fig3_main_certificates.png`: **yes**; PNG and PDF present: **yes**; produced by `QGD_Delta_Reproducibility/scripts/generate_figures.py`: **yes**.
* Scientific values displayed: bars: B0 287, QGD-Δ 352, MF 358, WL 523, FP 505, GB 615; bracket +65 [39.0, 92.0], exact Holm p 4.4e-06.

Hand-typed entries in the generator:

| Generator line | Typed value | Meaning | Kind | Check against evidence |
|---|---|---|---|---|
| `QGD_Delta_Reproducibility/scripts/generate_figures.py:111` | 181 / 1,534 | title: TEST graphs / pairs | scientific count | matches evidence (181 / 1,534) |
| `QGD_Delta_Reproducibility/scripts/generate_figures.py:103` | 1,534 | axis label | scientific count | matches evidence (1,534) |
| `QGD_Delta_Reproducibility/scripts/generate_figures.py:109` | 8,000 | footnote | design constant | matches evidence (8,000) |

### Figure 4 — VERIFIED

* Embedded in the manuscript as `../QGD_Delta_Reproducibility/figures/fig4_stage2_draws.png`: **yes**; PNG and PDF present: **yes**; produced by `QGD_Delta_Reproducibility/scripts/generate_figures.py`: **yes**.
* Scientific values displayed: per-draw certificates (20 per box), means/SDs, B0 = 287, frozen QGD-Δ = 352; jitter uses default_rng(0) for display only.

Hand-typed entries in the generator:

| Generator line | Typed value | Meaning | Kind | Check against evidence |
|---|---|---|---|---|
| `QGD_Delta_Reproducibility/scripts/generate_figures.py:124` | 20 | number of draws | design constant | matches evidence (20) |

### Figure 5 — VERIFIED

* Embedded in the manuscript as `../QGD_Delta_Reproducibility/figures/fig5_finite_shot_three_setups.png`: **yes**; PNG and PDF present: **yes**; produced by `QGD_Delta_Reproducibility/scripts/generate_manuscript_supplement.py`: **yes**.
* Scientific values displayed: (a) setup A 10 runs; (b) setup B 20 + 10 runs; (c) setup C 2 × 20 draws; reference lines B0 = 287 and noiseless = 352.

Hand-typed entries in the generator:

| Generator line | Typed value | Meaning | Kind | Check against evidence |
|---|---|---|---|---|
| `QGD_Delta_Reproducibility/scripts/generate_manuscript_supplement.py:84` | 1,000 | panel (c) title: shots | design constant | matches evidence (1000) |
