# Final presentation and demo notes

- **Problem and intended user:** Operators cannot review every oil site. A production engineer
  or field consultant decides which single-well oil batteries to review first each quarter.
- **Working workflow or output to demonstrate:** `src/load_volumes.py` (clean data) and
  `src/evaluate_methods.py` (backtest), then the results files in `courses/AIDA-1141/evidence/`.
- **Evidence supporting the main finding:** `courses/AIDA-1141/evidence/results-excluded.png`
  and `shared-resources/Kade-evaluation.md`. Of the decline curve's flagged batteries, 32.2%
  dropped 20% or more, against a 15.2% base rate and 16.8% for random flagging.
- **Important limitation:** About two in three flags did not drop 20%, and the model cannot see repairs or
  causes.
- **Next responsible step:** Test more windows and years, add well context, and track how often
  flags turn out to be real before relying on the list.
- **Course connections:** None. This project counts only for AIDA 1141.
- **Presentation questions to prepare for:** See `shared-resources/Kade-demo-plan.md`.
