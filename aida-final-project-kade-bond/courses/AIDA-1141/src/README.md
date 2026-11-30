# src

Use this folder only for the evidence described in the current D2L instructions for this course. Add a short note here when you place files in the folder. Do not add restricted data or credentials.

## Scripts

Run from the repository root, in this order.

| Script | What it does | Reads | Writes |
|---|---|---|---|
| `get_csv.py` | Downloads volumetric data from 2024-01 to 2026-10 from Petrinex | Petrinex | `data/raw/vol/` |
| `load_volumes.py` | Loads monthly Petrinex files, keeps oil production for single-well oil batteries, cleans them, and computes rate per hour | `data/raw/vol/` | `data/processed/oil_single_well_history.csv`, `evidence/coverage-summary.md` |
| `train_lstm.py` | Trains an LSTM forecasting model as a candidate alternative to exponential decline curve forecasting (`dca_exp.py`) | `data/processed/oil_single_well_history.csv` | `data/processed/lstm.pt` |
| `evaluate_methods.py` | Runs a time-based backtest comparing baselines (`random`, `last_month`, `mean_last3`, `trend6`) against candidate methods (`dca_exp`, `lstm`) and scores flagged batteries | `data/processed/oil_single_well_history.csv`, `data/processed/lstm.pt`, `dca_exp.py` | `evidence/evaluation-results-excluded.md`, `evidence/results-excluded.png` (and `-missing-as-zero` variants with `--missing-as-zero`) |

*(Note: `dca_exp.py` can be run standalone and is also imported by `evaluate_methods.py` as the exponential decline-curve forecasting module.)*

## Commands

    python courses/AIDA-1141/src/get_csv.py
    python courses/AIDA-1141/src/load_volumes.py
    python courses/AIDA-1141/src/train_lstm.py
    python courses/AIDA-1141/src/evaluate_methods.py --test-start 2026-01
    python courses/AIDA-1141/src/evaluate_methods.py --missing-as-zero

Raw and processed data are not committed. See `data/README.md` for how to download them.