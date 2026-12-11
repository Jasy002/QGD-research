# Block 08 Independent Consistency Audit

Audit date: 2026-11-08T15:38:49

Checks passed: 18
Checks failed: 0

## Audit results

| Check | Status | Detail |
|---|---|---|
| phase1_json: file exists | PASS | C:\AristotleProjects\drug000_full\output-final_aristotle\QGD_DELTA_EXTENDED\block08\results\block08_phase1_formula_counts.json |
| phase1_report: file exists | PASS | C:\AristotleProjects\drug000_full\output-final_aristotle\QGD_DELTA_EXTENDED\block08\reports\BLOCK08_PHASE1_REPORT.md |
| phase2_json: file exists | PASS | C:\AristotleProjects\drug000_full\output-final_aristotle\QGD_DELTA_EXTENDED\block08\results\block08_phase2_paired_comparison.json |
| phase2_report: file exists | PASS | C:\AristotleProjects\drug000_full\output-final_aristotle\QGD_DELTA_EXTENDED\block08\reports\BLOCK08_PHASE2_PAIRED_BOOTSTRAP_REPORT.md |
| summary: file exists | PASS | C:\AristotleProjects\drug000_full\output-final_aristotle\QGD_DELTA_EXTENDED\block08\BLOCK08_COMPLETION_SUMMARY.md |
| phase1_json: valid JSON | PASS | Successfully parsed block08_phase1_formula_counts.json |
| phase2_json: valid JSON | PASS | Successfully parsed block08_phase2_paired_comparison.json |
| Phase 1 JSON: expected numerical values | PASS | Expected values found |
| Phase 2 JSON: expected numerical values and settings | PASS | All expected values found |
| Phase 2 JSON: five comparator entries | PASS | Found keys: ['B0', 'B3', 'B4', 'B5MF', 'B5WL'] |
| phase1_report: expected report content | PASS | Expected text found |
| phase2_report: expected report content | PASS | Expected text found |
| summary: expected report content | PASS | Expected text found |
| Phase 2 B0: comparator-specific validation | PASS | Observed mean difference: 0.0035911602209944757 |
| Phase 2 B5MF: comparator-specific validation | PASS | Observed mean difference: 0.0036744716302727345 |
| Phase 2 B5WL: comparator-specific validation | PASS | Observed mean difference: -0.00019950890116636025 |
| Phase 2 B4: comparator-specific validation | PASS | Observed mean difference: 0.00983732351135666 |
| Phase 2 B3: comparator-specific validation | PASS | Observed mean difference: -0.00023020257826887703 |

## Scope and limitations

- This audit checks saved file existence, JSON parsing, expected numerical values, and report consistency.
- It does not independently recompute the original bootstrap from the NPZ observations.
- It does not establish statistical independence, formal conformal validity, or quantum advantage.
- File existence does not prove that historical files were never modified.

**Audit outcome: PASS**
