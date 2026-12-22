# Expansion addendum 2 — batch 2 frozen candidate list (XH2 cohort, continued)

**Frozen:** 2026-12-21 (session clock), commit-timestamped on `thesis/cqn-midterm`,
**before any batch-2 gap is computed.** Governs batch 2 under
`journal/EXPANSION_PROTOCOL.md` + `EXPANSION_ADDENDUM.md` (batch 1).
Batch-1 states/decisions/results are untouched; batch-1 split file
(`results/split_frozen.json`, 7 calibration / 14 evaluation) is retained
as the batch-1 record.

## 1. Mechanical rule (continuation, frozen)

Same construction as batch 1, appended in the listed order (Table B):
each molecule gets exactly three states — even valence count:
`S_bent/T_bent/T_lin`; odd: `D_bent/Q_bent/Q_lin` — CASSCF-optimised
geometries, frozen-core FCI/cc-pVDZ truth, CASCI(k_Q=12) quantum answer,
NEVPT2(k_C) comparator, pilot pipeline imported unedited
(`states_expansion.py`, appended `MOLECULES2` + BH2 block). Every unordered
pattern pair is a decision (3 per molecule), ids continue `D42 ...` in
frozen order. No molecule is added, removed, or reordered after outcomes.

**BH2 special case (documented reuse):** the pilot already computed
`BH2_D_bent/BH2_D_lin` (same pipeline, cas_c (5,6), k_Q=12, in the pilot
results dir). Batch 2 computes only `BH2_Q_bent/BH2_Q_lin` there and reuses
the pilot doublet energies, following the batch-1 decision pattern
(Q_bent–D_bent, Q_bent–Q_lin, Q_lin–D_bent). Analysis loaders fall back to
the pilot states dir for the two D states.

## 2. Table B — frozen molecule order (batch 2)

| Pos | Molecule | Charge | Active e (cas_c) | ncore | States | Spins |
|---|---|---|---|---|---|---|
| 8 | GeH2 | 0 | 6 (6,6) | 14 | S/T_bent, T_lin | 0/2 |
| 9 | PH2 | 0 | 7 (7,6) | 5 | D/Q_bent, Q_lin | 1/3 |
| 10 | NH2 | 0 | 7 (7,6) | 1 | D/Q_bent, Q_lin | 1/3 |
| 11 | SiH2− | −1 | 7 (7,6) | 5 | D/Q_bent, Q_lin | 1/3 |
| 12 | CH2− | −1 | 7 (7,6) | 1 | D/Q_bent, Q_lin | 1/3 |
| 13 | GeH2+ | +1 | 5 (5,6) | 14 | D/Q_bent, Q_lin | 1/3 |
| 14 | PH2− | −1 | 8 (8,6) | 5 | S/T_bent, T_lin | 0/2 |
| 15 | NH2− | −1 | 8 (8,6) | 1 | S/T_bent, T_lin | 0/2 |
| 16 | BeH2+ | +1 | 3 (3,6) | 1 | D/Q_bent, Q_lin | 1/3 |
| 17 | MgH2+ | +1 | 3 (3,6) | 5 | D/Q_bent, Q_lin | 1/3 |
| 18 | CaH2+ | +1 | 3 (3,6) | 9 | D/Q_bent, Q_lin | 1/3 |
| 19 | BH2 | 0 | 5 (5,6) | 1 | D (pilot) + Q_bent, Q_lin (new) | 1/3 |

Initial guesses mirror pilot/batch-1 analogues (R Å / angle°):
GeH2 1.55/95, PH2 1.42/93, NH2 1.03/103, SiH2− 1.50/95, CH2− 1.10/105,
GeH2+ 1.55/95, PH2− 1.42/95, NH2− 1.03/105, BeH2+ 1.33/150, MgH2+ 1.75/150,
CaH2+ 1.95/150, BH2-Q 1.19/153 (linear 1.17). High-spin bent guess = low-spin
angle + 25° (BH2-Q: 128+25). Geometries re-optimised at CASSCF(cas_c).

**Excluded with reasons (recorded at freeze):** CaH2 neutral (linear ground
state — bent/lin decisions would degenerate; CaH2+ retained instead);
Sn/Ge heavy diatomics beyond GeH2 (ECP/basis and FCI-memory risk on the
4 GB machine, batch-1 deviation precedent); vertical variants (pilot
`optimise_geometry` special-cases `CH2_T_at_S` by name — excluded to avoid
editing the pinned pilot pipeline).

## 3. Split v2 (frozen by `scripts/freeze_split_v2.py`)

Expansion decisions sorted by id (D21…D77, batches 1+2): `index % 3 == 0`
→ calibration. Counts: **57 decisions = 19 calibration / 38 evaluation**.
Consequences, stated in advance:

- δ = 0.05 floors become **finite** (19 calibration is the exact minimum:
  ceil(20·0.95) = 19). Split-based flags on evaluation decisions are then
  well-defined.
- The φ < 5% one-sided threshold needs ≥ 59 *evaluation* decisions —
  not met at 38. `census_expansion.py` therefore keeps the label
  `underpowered-exploratory` until batch 3 (further frozen molecules,
  ≥ 89 expansion decisions total for 59 evaluation at the 1/3 rule).
  No confirmatory φ claim is made from batch 2 alone.
- Batch-1 decisions keep their v1 assignments *only* in the retained
  `split_frozen.json` record; v2 supersedes it for joint-cohort analysis
  (assignments of D21…D41 under v2 are recomputed by the same index rule
  over the longer list — the rule, not the batch-1 file, is the frozen
  object; any change in a batch-1 decision's assignment between v1 and v2
  is a mechanical consequence of extending the list and is logged here
  in advance).

Assignment changes v1→v2: **none** for D21…D41 (verified at freeze time:
extending the sorted list appends at the end, so prefix indices and hence
assignments are unchanged; `freeze_split_v2.py` output diffed against
`split_frozen.json` during preparation).

## 4. Compute environment

Desktop/Windows machine as batch 1 (pilot pipeline smoke-tested there,
≤7e-14 Ha agreement). New states: 35 (33 batch-2 molecules × 3, minus
BH2 D-states reused, plus BH2 Q-states ×2 = 35). Heavy-FCI states
(GeH2/GeH2+ full-space) may hit the ~6-active-electron/4 GB limits noted
in batch 1 — failures are logged per state by `run_batch.py` and recorded
in §5, never silently dropped; affected decisions leave the confirmatory
count with reasons.

## 5. Deviations log

- 2026-12-21: Addendum frozen. Batch-2 outcomes not yet computed.
  (Desktop operator: append batch-2 completion/failures, v1→v2 assignment
  diff, and any memory-deferred states here before running
  `census_expansion.py`.)
