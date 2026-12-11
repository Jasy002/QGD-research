# Risk register - Q1 upgrade

Scale: likelihood (L) and impact (I) are Low / Medium / High.

| ID | Risk | L | I | Mitigation | Owner |
|---|---|---|---|---|---|
| R-01 | The paper is judged "negative result without sufficient novelty" | High | High | Frame around the matched-control evaluation template; cite the field-wide overclaiming problem; consider a methods/benchmark venue | - |
| R-02 | Certification rule recomputation exposes a mismatch between stored `cert` and `dhat`/`bound` | Medium | High | Run Q1-010 first; if mismatches appear, document and correct the manuscript before anything else | - |
| R-03 | Nested draw x split analysis shows the +65 is not stable | High | Medium | Already half-known (calibration bootstrap includes zero); report honestly - it strengthens the negative-result framing | - |
| R-04 | No equivalence margin is defensible for the MF comparison | Medium | Low | Keep "no discernible difference"; never claim equivalence | - |
| R-05 | Upstream QM9/MultiXC data cannot be bundled (licensing) | High | Medium | Full-pipeline re-execution may stay impossible; document the limitation and rely on the self-contained stored-observation package | - |
| R-06 | Author declarations never arrive | Medium | High | Assign an owner and a deadline; submission is impossible without them | authors |
| R-07 | Title decision ("Ordering" vs "Ranking") stays unresolved | Medium | Medium | Decide by Phase 0 exit; default to the working title with a note | authors |
| R-08 | Reference recency cannot reach >50% without padding | Medium | Medium | Add only genuinely relevant recent work; if impossible, choose a venue without that guideline | - |
| R-09 | Venue has an APC the project cannot pay | Medium | Medium | Check APC before choosing; prefer subscription/no-fee or institutional waiver | - |
| R-10 | DOCX -> PDF converter unavailable | High | Low | Install one in the environment; visual check is a gate | - |
| R-11 | The Lean theory line distracts from the empirical paper | Medium | Medium | Keep it in Phase 5; do not mix into the QGD-Delta submission | - |
| R-12 | Time slippage: Phase 1 takes longer than 3 weeks | High | Low | Taskboard is dependency-ordered; drop optional tasks (Q1-014, Q1-017) with a documented limitation first | - |
| R-13 | Reviewer objects to "quantum" framing given classical simulation | Medium | Medium | Keep the verbatim disclaimer and the matched-control framing prominent | - |
| R-14 | Multiple manuscript variants confuse a reviewer or co-author | Medium | Medium | One canonical file; superseded notices; delete or archive the shells | - |
