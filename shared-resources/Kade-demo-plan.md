# Demo plan

About 8 to 10 minutes.

## Before the demo

- Environment active, from `courses/AIDA-1141`: `.venv\Scripts\activate`.
- Outputs already generated so nothing waits on a long run: `data/processed/` filled and both
  `evaluation-results-*.md`, both `results-*.png` and `dca-diagnosis.md` in `evidence/`.
- Open: `evidence/results-excluded.png`, `shared-resources/Kade-evaluation.md`, `src/dca_exp.py`
  and a terminal.

## Running order

1. **Problem and decision (1 min).** Operators cannot review every oil site. The decision is
   which batteries to look at first each quarter. The output informs a person.
2. **The data (1 min).** Public Petrinex monthly production, 34 months, 4,324 single-well oil
   batteries. Show `evidence/coverage-summary.md`.
3. **The test design (1 to 2 min).** Baselines versus candidates. Three non-overlapping 3-month
   windows in 2026, using only earlier months to forecast. Flag the top 20% by predicted drop
   and check what actually happened.
4. **The result (2 min).** Show `evidence/results-excluded.png`. The decline curve flagged
   batteries that dropped more often than any baseline, at 20%, 30% and 40% drops. Random
   matches the base rate. The second figure repeats it with missing months counted as zero.
5. **Trace one result (2 min).** Run:

       python src/trace_battery.py
       python src/trace_battery.py --id ABBT0118542

   The first is a correct flag (rank 1 of 2,140: predicted drop 85.7%, actual 81.9%). The second
   is a miss (rank 26: predicted 63.6%, actual -26.1%). Point to the 12 monthly rates, the
   forecast and what happened.
6. **The method (1 to 2 min).** Open `src/dca_exp.py`. It fits a straight line to the log of the
   last 12 monthly rates, never lets the slope be positive, and forecasts the next three
   months. For a rising battery it forecasts the 12-month typical level. Run
   `python src/diagnose_dca.py` to show that about six in ten flags are declining batteries and
   four in ten are batteries running above their usual level.
7. **Limits and responsible use (1 min).** About two in three flags did not drop 20%. Predicted
   drop sizes are unreliable. It cannot see repairs. A person reviews every flag.
