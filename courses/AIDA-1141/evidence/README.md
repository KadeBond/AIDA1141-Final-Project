# evidence

Use this folder only for the evidence described in the current D2L instructions for this course. Add a short note here when you place files in the folder. Do not add restricted data or credentials.

## Files

| File | What it shows | Produced by |
|---|---|---|
| `coverage-summary.md` | Months loaded, batteries seen, and how much history each has | `load_volumes.py` |
| `evaluation-results-excluded.md` | All forecast-error and flagging tables, with batteries that stop reporting excluded (main run) | `evaluate_methods.py` |
| `evaluation-results-missing-as-zero.md` | The same tables with missing months counted as zero output (changed-setting check) | `evaluate_methods.py --missing-as-zero` |
| `results-excluded.png` | Flagging results at 20%, 30% and 40% drops, plus forecast error, for the main run | `evaluate_methods.py` |
| `results-missing-as-zero.png` | The same figure for the changed-setting run | `evaluate_methods.py --missing-as-zero` |

Each results file also holds lift per test window and results by battery size.
