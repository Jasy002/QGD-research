# Q1-022 - Abstract aligned with the venue limit

**Date:** 2026-12-11
**Status:** PASS - abstract shortened from 375 to **247 words**, inside the Quantum Machine Intelligence 150-250 limit, with every required qualification kept.
**Files changed:** `QGD_Delta_Manuscript/source/manuscript_template.md` (abstract), `source/abstract_template.md` (structure check).

## Constraint

The primary venue (QMI) allows 150-250 words. The previous abstract was 353 words (original) / 375 after the Q1-021 coverage-gate fix.

## Method

Rewrote the abstract by compressing the method description and merging the problem framing, while preserving each required element: dataset scale, primary result, matched-control result, statistical evidence, classical baselines with caveats, training-draw dependence, the coverage-gate invalidation, finite-shot failure, the B3LYP/TZP reversal and the conclusion.

## Verification

- Build reports **247 words** (counter: whitespace split, same as the venue-independent local count).
- Programmatic check of required elements in the regenerated `01_FINAL_MANUSCRIPT.md`: 287, 352, +65, [39, 92], 4.39,
  358, -6, [-26, 14], 0.622, 0.85, 523, 505, 615, 257.5, 5/20, 382.9, 377.9, 0.922, 0.95 gate, 1,000 shots, -24,
  finite-shot - **none missing**.
- The DOCX abstract is byte-for-byte the same text (247 words) as the Markdown abstract.
- `manuscript_consistency_audit.py`: **73 / 73 pass**.
