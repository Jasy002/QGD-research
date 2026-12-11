# Q1 upgrade plan - roadmap

**Horizon:** about 6-8 weeks of focused work for one person (Phases 0-4), with the DRQR theory paper as a
parallel track (Phase 5). Timelines are estimates, not commitments.

## Guiding decisions

1. **One paper at a time.** The QGD-Delta empirical study is the only line with completed experiments; make it the
   first Q1 submission. The DRQR theory is a separate paper. Do not mix them.
2. **The contribution is the evaluation, not the advantage.** The evidence supports a methodological contribution
   (matched-control, decision-level evaluation with an unchanged certification layer) plus a negative attribution
   result. Every claim in the paper must be at most "Supported" in `CLAIM_EVIDENCE_MATRIX.md`.
3. **Evidence before prose.** No manuscript polish until Phase 1 closes the Class-A gaps.
4. **Everything must be reproducible from the pushed repo.** The reviewer must be able to rerun the headline
   numbers from a clean checkout.

## Phase 0 - Decide the paper (days 1-2)

- Choose the target line: (A) QGD-Delta negative-result/methods paper (recommended first), (B) DRQR formal
  theory paper, (C) Calibrated Quantum Necessity (requires new experiments; not Q1-ready now).
- Nominate **one canonical manuscript**: `QGD_Delta_Manuscript/01_FINAL_MANUSCRIPT.md` as source of truth,
  rebuilt to `02_FINAL_MANUSCRIPT.docx`. Every other variant gets a "superseded" notice.
- Shortlist three venues and open `VENUE_STRATEGY.md` with their current requirements.

**Exit criteria:** a one-page decision memo (target paper, venue shortlist, canonical file).

## Phase 1 - Evidence hardening (weeks 1-3)

The scientific core. Detailed tasks in `EVIDENCE_HARDENING.md`.

1. Recompute certification indicators from `dhat`, `bound` and the conformal threshold.
2. Nested draw x split analysis for the +65 result; report the calibration-bootstrap interval honestly.
3. Mean-field comparison: pre-specified equivalence margin + equivalence test, or finalize "no discernible
   difference" wording.
4. Coverage audit: quantify the B4 (0.906) and decision-aligned (MF coverage 0.9218) effects.
5. Data-matched baseline: gradient boosting at 8,000 training molecules, or an explicit limitation framing.
6. Self-contained reproducibility package (relative paths, per-edge CSV/`.npz`, tests, logs, run guide).
7. Zenodo archive DOI + data-availability statement (QM9/MultiXC-QM9 licensing).

**Exit criteria:** every headline number Class A; package reproduces the headline numbers on a clean checkout;
DOI registered.

## Phase 2 - Manuscript upgrade (weeks 3-5)

Detailed tasks in `MANUSCRIPT_REVISION.md`.

- Consolidate to one manuscript; apply the five `SCIENTIFIC_QUALITY_REVIEW.md` fixes.
- Rewrite abstract/introduction around the methodological contribution and negative attribution.
- Repair the reference list: recency >50%, `https://doi.org/` format, missing DOIs, 11 metadata-only checks,
  Holm (1979), the 9 uncited entries.
- Complete the 7 author declarations; choose a licence; resolve the title ("Ordering" vs "Ranking").
- Single table/figure numbering scheme; captions and alt text; DOCX -> PDF visual check.

**Exit criteria:** zero placeholders; references pass; manuscript internally consistent.

## Phase 3 - Red-team review (week 5)

- Independent reviewer simulation, extending `QGD_Delta_Reproducibility/docs/REVIEWER_ATTACK.md`.
- Line-by-line statistical review of every p-value, CI and multiplicity claim.
- Claims-vs-evidence scan; title clearance; similarity check.
- Fix everything the red team marks as rejection-level.

**Exit criteria:** no outstanding rejection-level issue in the red-team log.

## Phase 4 - Submission package (week 6)

- Cover letter, highlights, graphical abstract, repository DOI, licence files, venue checklist.
- Submit, and pre-write the response-to-reviewers strategy.

**Exit criteria:** submitted, or submission-ready package signed off in `GATES.md`.

## Phase 5 - DRQR theory paper (parallel track)

- Add an algorithm-level lower bound (instance-dependent) or explicitly scope the claim as upper-bound only.
- Position honestly against LUCB / racing / best-arm identification literature.
- Decide whether any experiment is feasible; if not, submit as a formal theory paper with no empirical claims.

**Exit criteria:** theorem map updated; paper draft with a stated novelty position.
