# Course contribution map

| Course | What this part accomplishes | What I will do | Evidence and outputs | Location |
|---|---|---|---|---|
| 1141 | Identify which single-well oil batteries deserve earlier review, by comparing simple baselines with candidate forecasting methods. | Download and clean public Petrinex production data, define baselines, test a decline-curve forecast and an LSTM against them on time-based windows in 2026, evaluate the flagged batteries, check a changed setting, and break results down by window and battery size. | Prepared-data summary (`coverage-summary.md`), baselines and methods (`evaluate_methods.py`, `dca_exp.py`, `train_lstm.py`), evaluation tables and figures (`evaluation-results-*.md`, `results-*.png`), decision brief, responsible-use note, run package (README and `requirements.txt`), and demo plan. | `courses/AIDA-1141/` and `shared-resources/` |

## How the contributions connect

This project is assessed only in AIDA 1141, so data preparation, analysis, and
evaluation are all part of that one contribution.
