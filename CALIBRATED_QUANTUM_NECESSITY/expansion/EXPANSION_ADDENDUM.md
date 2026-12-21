# Expansion addendum 1 - frozen candidate list (XH2 cohort)

**Frozen:** 2026-12-21, before any expansion gap was computed. Timestamp evidence = the commit
adding this file on `thesis/cqn-midterm`. Governs the confirmatory expansion announced in
`journal/EXPANSION_PROTOCOL.md`; the pilot census (`../census/`) is untouched and stays exploratory.

## 1. Mechanical rule (frozen)

Extend the pilot's XH2 family (`output-final_aristotle/analysis/PILOT_QPE_FLOOR/scripts/states.py`,
pinned at git blob `196e99d`; imported, never edited) to the molecules in Table A, in the listed order.
For each molecule exactly three states are defined, mirroring the pilot construction
(CASSCF-optimised geometries, frozen-core FCI/cc-pVDZ truth, CASCI(k_Q) quantum answer,
NEVPT2(k_C) comparator, k_Q = 12):

- even valence-electron count: `S_bent` (singlet), `T_bent` (triplet), `T_lin` (triplet, linear);
- odd valence-electron count: `D_bent` (doublet), `Q_bent` (quartet), `Q_lin` (quartet, linear).

Every unordered state pair is a decision (3 per molecule):
spin-state (`S`/`T` or `D`/`Q`), barrier-to-linearity (bent vs linear of the high-spin state),
and spin-state at the linear geometry. Decision ids continue `D21 ...` in the frozen order.

No molecule is added, removed or reordered after any outcome is known. Later batches continue
Table A in order; each batch is just execution order, never a re-selection.

## 2. Table A - frozen molecule order

| Pos | Molecule | Charge | Active e (cas_c) | ncore | State set | Spin pair |
|---|---|---|---|---|---|---|
| 1 | BH2+ | +1 | 4 (4,6) | 1 | S_bent, T_bent, T_lin | 0 / 2 |
| 2 | BeH2 | 0 | 4 (4,6) | 1 | S_bent, T_bent, T_lin | 0 / 2 |
| 3 | MgH2 | 0 | 4 (4,6) | 5 | S_bent, T_bent, T_lin | 0 / 2 |
| 4 | CH2+ | +1 | 5 (5,6) | 1 | D_bent, Q_bent, Q_lin | 1 / 3 |
| 5 | AlH2 | 0 | 5 (5,6) | 5 | D_bent, Q_bent, Q_lin | 1 / 3 |
| 6 | SiH2+ | +1 | 5 (5,6) | 5 | D_bent, Q_bent, Q_lin | 1 / 3 |
| 7 | BH2- | -1 | 6 (6,6) | 1 | S_bent, T_bent, T_lin | 0 / 2 |

Geometries: initial guesses (R in Angstrom, angle in degrees) `BH2+` 1.18/126, `BeH2` 1.33/150,
`MgH2` 1.75/150, `CH2+` 1.08/108, `AlH2` 1.55/118, `SiH2+` 1.48/96, `BH2-` 1.20/130;
high-spin bent guesses open by +25 degrees, `*_lin` uses the same R with the linear H-X-H kind,
exactly as the pilot's `CH2_T_lin`. Every geometry is re-optimised at CASSCF(cas_c), so guesses
affect cost, not the definition.

## 3. Split assignment rule (frozen before any expansion gap)

Within the XH2 cohort, decisions sorted by id are assigned `calibration` when `index % 3 == 0`
and `evaluation` otherwise (1/3 calibration). Written to `expansion/results/split_frozen.json`
by `expansion/scripts/freeze_split.py` and never changed afterwards.

**Finite-floor precondition (logged, protocol-consistent):** at delta = 0.05 a split-conformal
floor is finite only when the calibration size is at least 19; at delta = 0.10 it needs at least 9.
The confirmatory phi is therefore computed only on splits that satisfy it. Until the expansion is
large enough, the analysis is labelled `underpowered-exploratory` and no confirmatory claim is made.
The protocol's "n >= 59" target is read as the *evaluation* count (total = calibration + evaluation);
this reading is recorded here for author confirmation because the frozen protocol text is
ambiguous and the Clopper-Pearson bound applies to the evaluation count.

## 4. Compute environment and deviation

The pilot was computed on an 8-core node. This addendum was executed on a 4-core / 4 GB-RAM
Windows machine; the pilot pipeline was smoke-tested there (`BH_X1Sp`: all ladder energies within
7e-14 Ha of the stored record, 63 s). States with more than ~6 active electrons or heavy
full-space FCI are memory-limited on that machine and are deferred to a larger machine; the
batch runner records this per state instead of failing silently. No scientific parameter is
changed by the platform.

## 5. Deviations log

Any deviation (failed state, memory limit, source change) is appended here with date and reason;
affected decisions are excluded from the confirmatory count with the reason recorded.

- 2026-12-22 (batch 1 completed): all 21 states computed (BH2+, BeH2, MgH2, CH2+, AlH2,
  SiH2+, BH2-), no convergence failures. The frozen 7/14 split has 7 calibration decisions,
  below the 19 needed for a finite floor at delta = 0.05 (and below the 9 needed at 0.10), so
  the confirmatory phi is not claimable and `results/confirmatory_analysis.json` is labelled
  `underpowered-exploratory`. Descriptive full-sample floors at cov0.95 (leakage-labelled):
  quantum 8.43, NEVPT2 4.79, CCSD(T) 0.39 kcal/mol; LOO quantum coverage 0.952; eligible set
  empty. The floor ordering therefore persists in the new cohort, but this is supporting
  evidence, not confirmation. A second frozen addendum with further molecules is required
  before the split can become confirmatory.
