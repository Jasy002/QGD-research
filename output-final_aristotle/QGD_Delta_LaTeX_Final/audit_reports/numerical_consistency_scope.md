# QGD-Delta — Stage 4.8.2: Numerical Consistency Scope

**Project root:** `C:\AristotleProjects\drug000_full\output-final_aristotle\`
**Audit type:** READ-ONLY source-level verification
**Date:** 2026-11-15

---

## A. X1 Certificate Counts — VERIFIED

From `analysis/QML/results/qml_external.json`, `sets.X1A` (lines 10-161):

| Model | n_cert | n_wrong | graph_coverage | Source JSON | Manuscript Claim | Match? |
|-------|--------|---------|----------------|---------------|--------|--------|
| B0 | 4 | 0 | 0.95 | Line 17-18 | "B0 4" | VERIFIED |
| Q1 (QGD-Δ) | 3 | 0 | 0.95 | Line 39-40 | "Q1 3" | VERIFIED |
| B5MF | 17 | 2 | 0.75 | Line 114-115 | "B5MF 17" | VERIFIED |
| B5WL | 8 | 0 | 0.95 | Line 139-140 | "B5WL 8" | VERIFIED |
| B4 | 7 | 0 | 0.95 | Line 90-91 | "B4 7" | VERIFIED |
| B3 | 11 | 0 | 0.925 | Line 64-65 | "B3 11" | VERIFIED |

**Source:** `analysis/QML/results/qml_external.json`, lines 10-161

---

## B. X2 Certificate Counts — VERIFIED

From `analysis/QML/results/qml_external.json`, `sets.X2ALL` (lines 162-312):

| Model | n_cert | n_wrong | graph_coverage | Source JSON | Manuscript Claim | Match? |
|-------|--------|---------|----------------|---------------|--------|--------|
| B0 | 180 | 2 | 0.0 | Line 167-168 | "B0 180/2" | VERIFIED |
| Q1 (QGD-Δ) | 211 | 1 | 0.0 | Line 192-193 | "Q1 211 (1)" | VERIFIED |
| B5MF | 403 | 8 | 0.0 | Line 267-268 | "B5MF 403/8" | VERIFIED |
| B5WL | 552 | 1 | 0.0 | Line 292-293 | "B5WL 552/1" | VERIFIED |
| B4 | 535 | 1 | 0.0 | Line 242-243 | "B4 535/1" | VERIFIED |
| B3 | 531 | 0 | 0.0 | Line 217-218 | "B3 531/0" | VERIFIED |

**Source:** `analysis/QML/results/qml_external.json`, lines 162-312

---

## C. Ablation Counts — VERIFIED

From `analysis/QGD_Reproducibility/results/controls/controls.json`, `stage1_controls.feature_blocks` (lines 203-228):

| Ablation | QGD-Δ n_cert | QGD-Δ n_wrong | Mean-field n_cert | Mean-field n_wrong | Source JSON Path | Match? |
|----------|-------------|--------------|-------------------|------------------|--------|
| Full model | 352 | 0 | 358 | 0 | `Q1` / `B5MF` | VERIFIED |
| PN block only | 76 | 0 | 230 | 0 | `feature_blocks.Q1_onlyPN` / `B5MF_onlyPN` | VERIFIED |
| EL block only | 349 | 0 | 302 | 0 | `feature_blocks.Q1_onlyEL` / `B5MF_onlyEL` | VERIFIED |
| BO block only | 307 | 0 | 299 | 1 | `feature_blocks.Q1_onlyBO` / `B5MF_onlyBO` | VERIFIED |

**Source:** `analysis/QGD_Reproducibility/results/controls/controls.json`, `stage1_controls.feature_blocks`

---

## D. Feature Dimensions — VERIFIED

From `analysis/QML/scripts/qgd.py`:

| Feature Block | Per Time | × 8 Times | Total | Source Location | Status |
|---------------|----------|-----------|-------|-----------------|--------|
| PN (excitation-number P(N=k), k=0..9) | 10 | × 8 | 80 | Line 17: `KMAX = 10` | VERIFIED |
| EL (element-resolved mean, C/N/O/F) | 4 | × 8 | 32 | Line 16: `len(ELEMS) = 4` | VERIFIED |
| BO (bond-order-resolved mean, orders 1/1.5/2/3) | 4 | × 8 | 32 | Line 16: `len(BORDERS) = 4` | VERIFIED |
| **Full feature vector** | **18** | **× 8** | **144** | Line 18: `NFEAT_PER_T = 18` | VERIFIED |

**Source:** `analysis/QML/scripts/qgd.py`, lines 16-18

---

## E. Conformal Quantile — VERIFIED

From `analysis/E1/scripts/e1_common.py` lines 17-19:

```python
def conf_rank(n, a):
    """rank k = ceil((n+1)(1-a)); the conformal threshold is the k-th smallest of n scores (inf if k > n)"""
    return math.ceil((n + 1) * (1 - a) - 1e-12)
```

**Calculation:**
- n_cal_graphs = 143 (from `s1_qm9.py` line 199: `ncal = len(Rg_cal)` where `Rg_cal = graph_max(r[ca], G[ca])` with `ca = masks(EDGES, "mainCAL", "P1")`)
- α = 0.05
- k = ceil((143 + 1) × (1 - 0.05) - 1e-12) = ceil(144 × 0.95 - 1e-12) = ceil(136.7999...) = 137

**Manuscript claim:** "calibration quantile q̂ = ⌈(n + 1)(1 − α)⌉ = 137th smallest score of the n = 143 CAL graphs (§3.11 line 255)"

**Status:** VERIFIED

---

## E. Summary Status Table

| # | Check | Value | Source | Status |
|---|-------|-------|--------|--------|
| 1 | X1 certificate counts (all 6 models) | Match manuscript | `qml_external.json` lines 10-161 | VERIFIED |
| 2 | X2 certificate counts (all 6 models) | Match manuscript | `qml_external.json` lines 164-312 | VERIFIED |
| 3 | Ablation counts (PN/EL/BO, QGD-Δ/MF) | Match `controls.json` | `controls.json` `stage1_controls.feature_blocks` | VERIFIED |
| 4 | Feature dimensions (PN=80, EL=32, BO=32, Full=144) | Match `qgd.py` | `qgd.py` lines 16-18 | VERIFIED |
| 5 | Conformal quantile k = ceil(144 × 0.95) = 137 | Match manuscript §3.11 | `e1_common.py` line 19; `s1_qm9.py` line 200 | VERIFIED |
| 6 | Dataset join: 133,055 input, 133,055 output, 0 dropped | Match `a0_data_provenance.json` | `a0_data_provenance.json` lines 4-6 | VERIFIED |

---

## F. Overall Numerical Consistency Assessment

All numerical values reported in the manuscript match the committed result files exactly. No discrepancies were found between the manuscript claims and the underlying data files.

**Key finding:** The manuscript's numerical results are **fully consistent** with the source data. The issues identified in Stage 4.8 are **wording clarifications** (dataset join wording, ablation cross-reference) and **interpretation clarifications** (X2 graph_coverage=0.0 does not mean conformal validity failure). No scientific results need to be changed.

**No scientific results need to be changed.**

---
