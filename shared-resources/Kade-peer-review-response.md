# Response to peer review (Review 1, 2026-11-30)

The reviewer inspected the README, coverage summary and evaluation outputs. Below is each point
raised, what I did, and where to find it. Numbers changed slightly after I found two bugs while
checking the results (last section).

| Review point | What I did | Evidence |
|---|---|---|
| 1. Intended user and decision need clearer documentation | Named the user and decision owner (production engineer or field consultant), the decision (which batteries to review first each quarter) and the action | `Kade-project-plan.md` (Intended user and decision owner); `Kade-decision-brief.md` |
| 2. Acceptance targets are not shown | Wrote an acceptance target (flagged share at least twice the base rate at a 20% drop, ahead of every baseline in every window) and the outcome against it. The target was written after the first evaluation run, and the documents say so | `Kade-project-plan.md`; `Kade-evaluation.md` |
| 4. Project exclusions need confirmation | Listed exclusions with reasons, and filled in the scope matrix and charter | `Kade-project-plan.md` (Scope and exclusions); `scope-matrix.md`; `project-charter.md` |
| 5, 16. Data authority, permitted use, privacy and risks not established | The data-source document records the AER permission terms, the conditions attached, and how the project meets them. The responsible-use note covers privacy, risks and human oversight. Both are linked from the README | `Kade-data-sources.md`; `Kade-responsible-use.md` |
| 12. No error, failure or changed setting investigated | Added a labelled changed-setting section (missing months counted as zero), and a section on errors and failures found (the LSTM, the straight-line trend, and two bugs) | `Kade-evaluation.md` |
| 14, 15. Link to the decision and a final recommendation | Wrote the decision brief with a bounded recommendation, the evidence for it, and conditions for human review | `Kade-decision-brief.md` |
| 19, 20. No reflection or AI-use disclosure seen | Added both documents | `Kade-retrospective.md`; `Kade-ai-use.md` |
| 21, 22. Demonstration and defence not observed | Wrote a demo plan with a running order and likely questions | `Kade-demo-plan.md` |
| 23. Ten tested functions not shown | Functional requirements register with 17 functions, each with a test, actual result, status and evidence | `Kade-functional-requirements.md` |
| 24, 25. Contribution map not provided | Contribution map for AIDA 1141 (the only course this project counts for) | `Kade-course-contribution-map.md` |

## Reviewer suggestions

- **Make the missing-data assumptions and their effects very clear.** The evaluation now has a
  separate changed-setting section stating what changes (base rates rise, ordering does not) and
  why counting missing months as zero is only an assumption.
- **Explain who will use the results and what they should do.** See the decision brief.
- **Include an example tracing one battery.** Not added. The evaluation shows results by test
  window and by battery size instead.
- **Make the data-source and permitted-use documents easy to find.** The README links to them
  and the data README points to the data-source document.

## Problems I found myself while checking

1. **Wrong base-rate and lift columns.** The saved results files showed a base rate computed from
   the wrong column, so every lift read as 5.0. Precision was correct. Fixed in
   `evaluate_methods.py` and the results files regenerated.
2. **Decline-curve handling of rising batteries.** When a battery's fitted trend was rising, the
   code capped the slope at zero but kept the intercept from the rising fit, which produced
   forecasts near zero for recovering batteries. The fix uses the best non-positive fit (the
   12-month typical level). Effect on results: precision at a 20% drop 0.321 to 0.322, mean
   absolute error 0.0127 to 0.0115, conclusion unchanged.

The reviewer's figures (decline curve precision 0.321 and 0.384, mean absolute error 0.0127)
therefore differ slightly from the current ones (0.322 and 0.385, 0.0115). The LSTM figures did
not change.
