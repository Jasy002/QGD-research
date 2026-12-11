> **SUPERSEDED.** This folder holds an earlier version of the paper package. It still contains wording that was later
> corrected (isomer definition, finite-shot calibration features and exchangeability, X1 heavy-atom range, "regenerates
> every number"). The current manuscript is `QGD_Delta_Manuscript/01_FINAL_MANUSCRIPT.md`; see
> `FINAL_TRACEABILITY_REPAIR_REPORT.md` at the project root.

# QGD-Δ — final submission package

> **Superseded for manuscript purposes by `../QGD_Delta_Manuscript/`** (final manuscript package 01–07, restructured
> per the final manuscript brief, with the evidence registry, setup C and the pre-specified Stage-2 low-data, strata and
> instability analyses). This folder is kept as the earlier audit record (code audit, experiment, statistics
> and finite-shot registries, reviewer-attack report); its numbers agree with the final package.

**Final status: PAPER READY WITH QUALIFICATIONS.** No code discrepancy changes a reported scientific result
(06_FINAL_CODE_AUDIT.md: 0 CRITICAL). The manuscript reports the frozen record unchanged and states its limitations.

| File | Content | Source (edit this, then rebuild) |
|---|---|---|
| 01_FINAL_MANUSCRIPT.md | complete manuscript (sections 1–14, Tables 1–7, Figures 1–5, 30 references) | `source/manuscript_template.md` + `../QGD_Delta_Reproducibility/tables/` |
| 02_FINAL_MANUSCRIPT.docx | Word version of 01 (tables and figures embedded) | generated from 01 |
| 03_FINAL_ABSTRACT.md | final abstract; closest stored draft of the conference abstract (verbatim, not verified as submitted); correction table | `source/abstract_template.md` |
| 04_FINAL_CLAIM_EVIDENCE_MAP.md | every major claim → file/script, number, statistics, VERIFIED / QUALIFIED / NOT SUPPORTED | `../QGD_Delta_Reproducibility/docs/CLAIM_EVIDENCE_MAP.md` |
| 05_FINAL_REPRODUCIBILITY_REPORT.md | what was re-derived / re-executed, seeds, limits, reference verification | `docs/REPRODUCIBILITY_REPORT.md` |
| 06_FINAL_CODE_AUDIT.md | audit items A–V with CRITICAL/MAJOR/MINOR/VERIFIED | `docs/CODE_AUDIT.md` |
| 07_FINAL_EXPERIMENT_REGISTRY.md | experiments E1–E13, status, code → output; removed values | `docs/EXPERIMENT_REGISTRY.md` |
| 08_FINAL_STATISTICS_REGISTRY.md | all tests, p-value provenance (exact vs historical) | `docs/STATISTICS_REGISTRY.md` |
| 09_FINAL_FINITE_SHOT_REGISTRY.md | setups A and B, kept separate | `docs/FINITE_SHOT_REGISTRY.md` |
| 10_FINAL_LIMITATIONS.md | 19 limitations with evidence and where disclosed | `docs/LIMITATIONS.md` |
| 11_FINAL_REVIEWER_ATTACK.md | 18 reviewer objections and responses | `docs/REVIEWER_ATTACK.md` |

Rebuild everything (from `../QGD_Delta_Reproducibility/`):

```bash
python scripts/generate_tables.py && python scripts/generate_figures.py
python scripts/build_final_documents.py && python scripts/consistency_audit.py   # expect 65/65 pass
```

Remaining blockers before submission (none is scientific):
1. the exact submitted conference title/abstract text must be supplied by the authors (03 §1–2);
2. author names, affiliations and the repository URL/DOI are placeholders;
3. no software licence has been chosen (`../QGD_Delta_Reproducibility/LICENSE`);
4. Holm (1979) bibliographic details and the 11 metadata-only references should be checked against their full texts by
   the authors.
