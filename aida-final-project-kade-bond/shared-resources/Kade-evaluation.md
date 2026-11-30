# Evaluation

## Setup

- **Data:** single-well oil batteries, monthly oil rate per operating hour,
  months 2024-01 to 2026-10 (34 months, 4,324 batteries). Source and cleaning
  are in `Kade-data-sources.md`.
- **Test design:** three non-overlapping 3-month windows. Forecast cutoffs are
  2025-12, 2026-03 and 2026-06, predicting 2026-01 to 03, 04 to 06 and 07 to 09.
  Each forecast uses only months up to its cutoff.
- **Eligible batteries per window:** at least 12 months of data before the
  cutoff, the last 6 months present, and a positive recent level. About 2,100
  to 2,350 batteries per window.
- **Recent level:** mean rate over the last 3 months before the cutoff.
- **Actual drop:** 1 minus (mean rate over the next 3 months divided by the
  recent level).
- **Roles:** the baselines are `last_month`, `mean_last3`, `trend6` and
  `random`. The candidates are `dca_exp` (the selected method) and `lstm`.
- **Methods:**
  - `last_month`: repeat the latest rate.
  - `mean_last3`: mean of the last 3 months.
  - `trend6`: straight line through the last 6 months.
  - `dca_exp`: exponential decline curve fitted to the last 12 months (log
    scale), never allowing growth.
  - `lstm`: a one-step LSTM (50 hidden units) that reads the last 4 months,
    scaled by their mean, rolled forward 3 months. Trained only on months
    before 2026 (37,427 training and 9,420 validation windows, split by
    battery).
  - `random`: random flagging as the no-skill reference.
- **Flagging:** in each window the 20% of batteries with the largest predicted
  drop are flagged. A flag is a hit if the battery's actual drop was at least
  20%, 30% or 40%. `mean_last3` predicts no change, so it is scored on forecast
  error only.
- **Batteries that stop reporting:** the primary run excludes batteries with a
  missing month in the test window. The changed-setting run counts missing
  months as zero output. Between 139 and 216 batteries per window had missing
  future months.

## Forecast error (mean over the three windows)

MAE is the mean absolute error of the predicted rate. Relative error is the
median error divided by the recent level.

| Method | MAE (excluded) | Rel. error (excluded) | MAE (missing as zero) | Rel. error (missing as zero) |
|---|---|---|---|---|
| dca_exp | 0.0127 | 0.1296 | 0.0143 | 0.1416 |
| last_month | 0.0130 | 0.1264 | 0.0214 | 0.1376 |
| lstm | 0.0137 | 0.1249 | 0.0175 | 0.1365 |
| mean_last3 | 0.0117 | 0.1076 | 0.0161 | 0.1200 |
| trend6 | 0.0164 | 0.1678 | 0.0234 | 0.1811 |

## Flagging: share of flagged batteries that really dropped

Cells show precision, with lift (precision divided by the base rate) in
brackets. The base rate is the share of all evaluated batteries that dropped
that much. Flagged per run: 1,284 (excluded) and 1,388 (missing as zero).

**Primary run (missing months excluded). Base rates: 15.2%, 7.6%, 3.8%.**

| Method | Drop of 20% or more | 30% or more | 40% or more |
|---|---|---|---|
| dca_exp | 0.320 (2.11) | 0.199 (2.62) | 0.118 (3.11) |
| lstm | 0.276 (1.82) | 0.158 (2.08) | 0.086 (2.26) |
| last_month | 0.255 (1.68) | 0.150 (1.97) | 0.090 (2.37) |
| random | 0.168 (1.11) | 0.079 (1.04) | 0.037 (0.97) |
| trend6 | 0.143 (0.94) | 0.084 (1.11) | 0.047 (1.24) |

![Results, missing months excluded](../courses/AIDA-1141/evidence/results-excluded.png)

**Changed-setting run (missing months counted as zero). Base rates: 19.9%, 12.6%, 8.2%.**

| Method | Drop of 20% or more | 30% or more | 40% or more |
|---|---|---|---|
| dca_exp | 0.383 (1.92) | 0.272 (2.16) | 0.189 (2.30) |
| lstm | 0.333 (1.67) | 0.219 (1.74) | 0.143 (1.74) |
| last_month | 0.313 (1.57) | 0.215 (1.71) | 0.155 (1.89) |
| random | 0.208 (1.05) | 0.126 (1.00) | 0.079 (0.96) |
| trend6 | 0.202 (1.02) | 0.143 (1.13) | 0.099 (1.21) |

![Results, missing months counted as zero](../courses/AIDA-1141/evidence/results-missing-as-zero.png)

## Consistency across windows

Lift at a 20% drop, per window (cutoff month shown).

| Cutoff | dca_exp | lstm | last_month | random | trend6 |
|---|---|---|---|---|---|
| 2025-12 (excluded) | 2.39 | 1.75 | 1.80 | 1.17 | 1.07 |
| 2026-03 (excluded) | 2.01 | 1.90 | 1.63 | 0.98 | 0.87 |
| 2026-06 (excluded) | 2.00 | 1.78 | 1.63 | 1.22 | 0.94 |
| 2025-12 (missing as zero) | 2.06 | 1.59 | 1.59 | 1.07 | 1.17 |
| 2026-03 (missing as zero) | 1.90 | 1.77 | 1.63 | 1.06 | 0.92 |
| 2026-06 (missing as zero) | 1.82 | 1.63 | 1.49 | 1.00 | 0.97 |

## Where it works: by battery size (primary run, 20% drop)

Small, medium and large are thirds of batteries by recent rate in each window.
Precision, with lift in brackets.

| Method | Small | Medium | Large |
|---|---|---|---|
| dca_exp | 0.318 (2.04) | 0.280 (2.15) | 0.359 (2.12) |
| lstm | 0.254 (1.63) | 0.260 (2.00) | 0.314 (1.86) |
| last_month | 0.245 (1.57) | 0.216 (1.66) | 0.306 (1.81) |
| random | 0.158 (1.01) | 0.152 (1.17) | 0.196 (1.16) |
| trend6 | 0.133 (0.85) | 0.104 (0.80) | 0.201 (1.19) |

The changed-setting run gives the same ordering in every size group.

## LSTM training

- Validation RMSE on the scaled windows was 3.14, against 3.16 for "same as last
  month" on the same windows, and the loss stopped improving after about 20
  epochs. The training RMSE (1.22) was far below the validation RMSE, which
  suggests a small number of extreme windows (for example a restart after a
  near-zero month) dominate the squared error.
- The network learned very little beyond repeating the latest value.

## What the results show

- **For ranking batteries, the decline curve did best.** In both runs, at all
  three drop sizes, in every window and in every size group, the batteries
  `dca_exp` flagged dropped more often than those flagged by any other method.
  It found two to three times as many large drops as random review, and its
  lead over the last-month rule appears in every window.
- **The LSTM was about as good as the last-month rule.** It was slightly ahead
  at a 20% drop, about level at 30%, and slightly behind at 40%. The gaps are
  small (for example 203 against 192 hits at 30% in the primary run) and are
  roughly the size of the random variation expected from this many batteries,
  so this does not show that it beats last month.
- **The straight-line trend did not help.** `trend6` was close to random and
  had the largest forecast errors, probably because a 6-month slope amplifies
  month-to-month noise.
- **For forecasting the rate itself, no method beat a simple 3-month
  average.** `dca_exp`, `last_month` and `lstm` were within a few percent of
  each other. Ranking batteries needs the direction of change, not an accurate
  level, which may be why the decline curve ranks well without forecasting
  more accurately.
- **The flagged list is still mostly misses in absolute terms.** At a 20% drop,
  32% of the batteries `dca_exp` flagged (about one in three) really dropped
  that much, against about one in seven by chance. It is a way to review the
  more likely cases first, not a confirmation that a battery is in trouble.
- **The conclusion holds under the changed setting.** Counting batteries that
  stop reporting as zero output raised the base rates and the precision
  figures, but the ordering of methods did not change.

## Limitations of this evaluation

- Only three test windows, all in 2026, and the same batteries appear in each,
  so the windows are not independent. Results may differ in other periods.
- A drop here means a lower rate per hour, which cannot separate a real decline
  from a repair, a restart, or reporting changes.
- A battery with a missing month might have been shut in, reclassified, or not
  yet reported. Treating missing months as zero is an assumption.
- The LSTM was trained briefly with a squared-error loss and no tuning, so its
  result says little about what a better-tuned network could do.
- 2026-10 was loaded but not used as a test month, and recent months can be
  amended later.
