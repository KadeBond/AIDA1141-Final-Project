# Evaluation

All numbers come from `courses/AIDA-1141/evidence/` (`evaluation-results-excluded.md` and
`evaluation-results-missing-as-zero.md`) and can be regenerated with the commands in the README.

## Setup

- **Data:** single-well oil batteries, monthly oil rate per operating hour, months 2024-01 to
  2026-10 (34 months, 4,324 batteries). Source and cleaning are in `Kade-data-sources.md`.
- **Test design:** three non-overlapping 3-month windows. Forecast cutoffs are 2025-12, 2026-03
  and 2026-06, predicting the following three months. Each forecast uses only months up to its
  cutoff.
- **Eligible batteries per window:** at least 12 months of data before the cutoff, the last 6
  months present, and a positive recent level. About 2,100 to 2,350 batteries per window.
- **Recent level:** mean rate over the last 3 months before the cutoff.
- **Actual drop:** 1 minus (mean rate over the next 3 months divided by the recent level).
- **Baselines:** `last_month` (repeat the latest rate), `mean_last3` (mean of the last 3
  months), `trend6` (straight line through the last 6 months), and `random` flagging.
- **Candidates:**
  - `dca_exp` (the selected method): a straight line through the log of the last 12 monthly
    rates, with the slope never allowed to be positive. If the fitted slope is positive, the
    forecast is the battery's typical (geometric mean) level over the 12 months. See
    `src/dca_exp.py`.
  - `lstm`: a one-step LSTM (50 hidden units) reading the last 4 months scaled by their mean,
    rolled forward 3 months, trained only on months before 2026 (37,427 training and 9,420
    validation windows, split by battery).
- **Flagging:** in each window the 20% of batteries with the largest predicted drop are
  flagged. A flag is a hit if the battery's actual drop was at least 20%, 30% or 40%.
  `mean_last3` predicts no change, so it is scored on forecast error only.
- **Acceptance target** (set for the main run, written down after the first evaluation run):
  the selected method flags batteries that really dropped at least twice as often as the base
  rate at a 20% drop, and is ahead of every baseline in every test window.
- **Batteries that stop reporting:** the main run excludes batteries with a missing month in
  the test window. The changed-setting run counts missing months as zero output. Between 139
  and 216 batteries per window had missing future months.

## Forecast error (mean over the three windows)

MAE is the mean absolute error of the predicted rate. Relative error is the median error
divided by the recent level. Lower is better.

| Method | MAE (main) | Rel. error (main) | MAE (zero) | Rel. error (zero) |
|---|---|---|---|---|
| last_month | 0.0130 | 0.1265 | 0.0214 | 0.1376 |
| mean_last3 | 0.0117 | 0.1077 | 0.0161 | 0.1200 |
| trend6 | 0.0164 | 0.1682 | 0.0234 | 0.1812 |
| dca_exp | 0.0115 | 0.1152 | 0.0134 | 0.1272 |
| lstm | 0.0140 | 0.1275 | 0.0169 | 0.1332 |

## Flagging: share of flagged batteries that really dropped

Precision, with lift (precision divided by the base rate) in brackets. Flagged per run: 1,284
(main) and 1,388 (changed setting).

**Main run (missing months excluded). Base rates: 15.2%, 7.6%, 3.8%.**

| Method | Drop of 20% or more | 30% or more | 40% or more |
|---|---|---|---|
| random | 0.168 (1.11) | 0.079 (1.04) | 0.037 (0.95) |
| last_month | 0.255 (1.68) | 0.150 (1.96) | 0.090 (2.35) |
| trend6 | 0.143 (0.94) | 0.084 (1.10) | 0.047 (1.21) |
| dca_exp | 0.322 (2.12) | 0.205 (2.68) | 0.121 (3.16) |
| lstm | 0.268 (1.76) | 0.151 (1.98) | 0.081 (2.10) |

![Results, missing months excluded](../courses/AIDA-1141/evidence/results-excluded.png)

## Changed-setting check: batteries that stop reporting

Rerunning with a missing month counted as zero output changes who counts as a large drop, so it
is the main sensitivity check on how missing data is handled.

**Changed setting (missing months counted as zero). Base rates: 19.9%, 12.6%, 8.2%.**

| Method | Drop of 20% or more | 30% or more | 40% or more |
|---|---|---|---|
| random | 0.208 (1.04) | 0.126 (1.00) | 0.079 (0.97) |
| last_month | 0.313 (1.57) | 0.215 (1.72) | 0.155 (1.90) |
| trend6 | 0.202 (1.01) | 0.143 (1.14) | 0.099 (1.22) |
| dca_exp | 0.385 (1.93) | 0.281 (2.24) | 0.197 (2.42) |
| lstm | 0.334 (1.68) | 0.220 (1.75) | 0.146 (1.79) |

![Results, missing months counted as zero](../courses/AIDA-1141/evidence/results-missing-as-zero.png)

What changed and what did not:
- The base rates rose (15.2% to 19.9% at a 20% drop) because batteries that vanish from the
  data now count as 100% drops.
- The ordering of methods did not change: `dca_exp` stayed ahead of every baseline and the LSTM
  at all three drop sizes, and `random` stayed at the base rate.
- The decline curve's lift is a little lower (1.93 against 2.12 at 20%), which is expected,
  since a battery that disappears cannot be predicted from its past rates alone.
- Treating a missing month as zero is an assumption. A reporting gap or a reclassification
  would look like a collapse in production, so the main run does not make that assumption.

## Consistency across windows (lift at a 20% drop)

| Cutoff | random | last_month | trend6 | dca_exp | lstm |
|---|---|---|---|---|---|
| 2025-12 (main) | 1.17 | 1.80 | 1.07 | 2.29 | 1.73 |
| 2026-03 (main) | 0.98 | 1.63 | 0.87 | 2.10 | 1.83 |
| 2026-06 (main) | 1.22 | 1.63 | 0.93 | 2.01 | 1.71 |
| 2025-12 (zero) | 1.07 | 1.59 | 1.17 | 2.03 | 1.62 |
| 2026-03 (zero) | 1.06 | 1.63 | 0.92 | 1.99 | 1.78 |
| 2026-06 (zero) | 1.00 | 1.49 | 0.96 | 1.77 | 1.60 |

The decline curve led in every window in both settings. Its lead is smaller in the last window.

## Where it works: by battery size (main run, 20% drop)

Small, medium and large are thirds of batteries by recent rate in each window. Precision, with
lift in brackets.

| Method | Small | Medium | Large |
|---|---|---|---|
| random | 0.158 (1.01) | 0.152 (1.17) | 0.196 (1.16) |
| last_month | 0.245 (1.57) | 0.216 (1.66) | 0.306 (1.81) |
| trend6 | 0.133 (0.85) | 0.104 (0.80) | 0.201 (1.19) |
| dca_exp | 0.297 (1.90) | 0.289 (2.22) | 0.380 (2.25) |
| lstm | 0.251 (1.60) | 0.251 (1.92) | 0.303 (1.79) |

## Other errors and failures found

- **LSTM did not learn beyond repeating last month.** In the recorded training run its validation
  error was 3.14 on the scaled windows against 3.16 for "same as last month", and the loss
  stopped improving after about 20 epochs. Training error (1.22) was far below validation error,
  which suggests a few extreme windows (such as a restart after a near-zero month) dominate the
  squared error. In the test it flagged batteries about as well as repeating last month.
- **Straight-line trend failed.** `trend6` flagged no better than random and had the largest
  forecast errors, probably because a 6-month slope amplifies month-to-month noise.
- **Bugs found and fixed after the peer review** (see `Kade-peer-review-response.md`): the
  base-rate and lift columns in the saved results files were wrong (precision was unaffected),
  and the decline curve mishandled batteries with a rising fitted trend. The fixes changed the
  decline curve's precision at a 20% drop from 0.321 to 0.322 and its mean absolute error from
  0.0127 to 0.0115, and did not change the conclusion.

## What the results show

- **For ranking batteries, the decline curve did best.** In both settings, at all three drop
  sizes, in every window and in every size group, its flagged batteries dropped more often than
  those of any other method, at about two to three times the base rate.
- **The acceptance target was met in the main run:** lift of 2.12 at a 20% drop and ahead of
  every baseline in every window. In the changed setting the overall lift is 1.93, still ahead
  of every baseline in every window.
- **For forecasting the rate itself, the decline curve and the 3-month average were best.** The
  decline curve had the lowest MAE and the 3-month average the lowest relative error. The LSTM
  was no better than repeating last month.
- **The flagged list is still mostly misses in absolute terms.** At a 20% drop, 32% of the
  batteries `dca_exp` flagged (about one in three) really dropped that much, against about one
  in seven by chance.

## Limitations of this evaluation

- Only three test windows, all in 2026, with the same batteries in each, so the windows are not
  independent.
- The decline curve was chosen after seeing the 2026 results, and its fix was checked on the
  same windows, so its advantage may be somewhat optimistic.
- A drop means a lower rate per hour, which cannot separate a real decline from a repair, a
  restart, or reporting changes.
- The size of each predicted drop was not checked against the size of the actual drop, only
  whether the battery dropped at least 20%, 30% or 40%. Use a battery's rank, not its predicted
  size.
- A battery with a missing month might have been shut in, reclassified, or not yet reported.
- The LSTM was trained briefly with a squared-error loss and no tuning, so its result says little
  about what a better-tuned network could do.
- 2026-10 was loaded but not used as a test month, and recent months can be amended later.
