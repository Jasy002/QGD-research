# Q1-025 - Reference usage check

**Date:** 2026-12-11
**Status:** PASS - every reference 1-30 is cited in the canonical manuscript. The "9 uncited entries" finding was a regex artifact.

## The earlier finding

`submission_audit.txt` (and `QGD_Delta_Traceability/TRACEABILITY_SUMMARY.md` by reference) reported that entries
[3, 4, 5, 16, 17, 21, 22, 24, 25] were never cited. The check behind it matched only single-number brackets
`\[(\d+)\]`, so grouped citations such as `[2, 3, 4, 5]`, `[16, 17]` and `[21, 22]` were invisible to it.

## Independent re-check

Method: extract every bracketed numeric group from the manuscript body (before the reference list), expand
ranges (`3-5`, `13-15`), and discard groups containing any number > 30 (those are confidence intervals such as
[39, 92], not citations).

Result: cited = {1, 2, ..., 30}; **never cited = none**. Citation groups containing the disputed numbers include
`[2, 3, 4, 5]`, `[16, 17]`, `[3, 4, 5]`, `[21, 22]`.

The template confirms it: the references are cited by key, e.g. `[@hirschfeld2020; @pernot2022]` (references
16, 17) and `[@karton2012c8h8; @karton2012w1f12]` (references 24, 25).

## Consequence

- No reference needs to be cited or removed; the ">= 25 cited references" requirement is satisfied (30/30).
- The reference-recency issue (12/30 from 2021-2026) is unaffected and still needs author decisions (Q1-023).
- The old audit tool should not be trusted for citation coverage until its regex is fixed.
