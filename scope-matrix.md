# Project scope matrix — Kade Bond

| Course | Course outcome or project component | User and decision | Bounded question | Data and permission/source | Method or tool | Evidence/output | How success or quality will be checked | Main limits/risks | Course folder and D2L submission |
|---|---|---|---|---|---|---|---|---|---|
| AIDA 1141 | Decision-focused analysis comparing simple baselines with candidate forecasting methods | Production engineer or field consultant deciding which single-well oil batteries to review first | Can a forecast identify the batteries likely to have the largest drop in oil rate over the next three months better than simple baselines? | Petrinex Alberta Public Data (AER), public, non-commercial educational use permitted; see `shared-resources/Kade-data-sources.md` | Python: baselines, exponential decline curve, LSTM; time-based backtest | `courses/AIDA-1141/evidence/` (results tables and figures); `shared-resources/Kade-evaluation.md` | Share of flagged batteries that really dropped, against the base rate and every baseline, in three 2026 windows and under a changed setting | Three test windows; a drop is a lower rate per hour; method chosen after seeing results; cannot see repairs or causes | `courses/AIDA-1141/`; the current D2L final-project assignment |

## Shared project context

- **Working project title:** Flagging Alberta oil batteries for review using production forecasts
- **Shared practical problem:** Not applicable. This is a single-course project.
- **Project boundary:** Single-well oil batteries, 2024-01 to 2026-10.
- **What is outside scope:** Multiwell batteries, oil sands, well and formation context.
- **Shared inputs:** None.
- **Integration point:** Not applicable.
- **Completion by end of Week 15:** Final package submitted to D2L by December 7, 2026, and the
  in-class presentation.

## Feedback and changes

| Date | Course | Feedback received | What I will do next |
|---|---|---|---|
| 2026-11-30 | AIDA 1141 | Peer review: intended user and decision unclear, no acceptance target, no battery traced, permitted use and risks not found, no recommendation, reflection or AI disclosure seen | Documented user and decision, added an acceptance target, a changed-setting section, the decision brief and the other documents. See `shared-resources/Kade-peer-review-response.md` |
| 2026-12-02 | AIDA 1141 | Found two bugs while checking results (base-rate columns and the decline curve's handling of rising batteries) | Fixed both, reran the evaluation, updated the documents |
