# src

Use this folder only for the evidence described in the current D2L instructions for this course. Add a short note here when you place files in the folder. Do not add restricted data or credentials.

## Scripts

Run from `courses/AIDA-1141` with the environment active, in this order.

| Script | What it does | Reads | Writes |
|---|---|---|---|
| `get_csv.py` | Downloads volumetric data from 2024-01 to 2026-10 from Petrinex | Petrinex | `data/raw/vol/` |
| `load_volumes.py` | Loads monthly Petrinex files, keeps oil production for single-well oil batteries, cleans them, and computes rate per hour | `data/raw/vol/` | `data/processed/oil_single_well_history.csv`, `evidence/coverage-summary.md` |
| `train_lstm.py` | Trains an LSTM forecasting model as a candidate alternative to the exponential decline curve | `data/processed/oil_single_well_history.csv` | `data/processed/lstm.pt` |
| `evaluate_methods.py` | Runs a time-based backtest comparing baselines (`random`, `last_month`, `mean_last3`, `trend6`) against candidate methods (`dca_exp`, `lstm`) and scores flagged batteries | `data/processed/oil_single_well_history.csv`, `data/processed/lstm.pt` (optional) | `evidence/evaluation-results-excluded.md`, `evidence/results-excluded.png` (and the `-missing-as-zero` versions with `--missing-as-zero`) |

`dca_exp.py` is not run directly. It holds the exponential decline-curve forecast, which

## Commands

    python src/get_csv.py
    python src/load_volumes.py
    python src/train_lstm.py
    python src/evaluate_methods.py
    python src/evaluate_methods.py --missing-as-zero

Raw and processed data are not committed. See `data/README.md` for how to download them.
