# Project plan

## Problem

Oil production from a site declines over time. Operators have limited time and budget to review
sites for servicing or closer monitoring. Reviewing every site is impractical, but missing a
fast-declining one means lost production.

## Intended user and decision owner

A production engineer or field consultant is the intended user and decision owner. They decide
which single-well oil batteries to review first each quarter. The project informs that
prioritisation. It does not decide what work to do on a site or replace engineering judgment.
Action: put the flagged batteries first in the review queue and check each one before acting.

## Question

Using public monthly production data for Alberta single-well oil batteries, can a forecast
identify the batteries likely to have the largest drop in oil rate over the next three months
better than simple baselines?

## Solution

1. Download and clean the monthly Petrinex volumetric files, keeping oil production for
   single-well oil batteries (`get_csv.py`, `load_volumes.py`).
2. Calculate a monthly oil rate per operating hour for each battery.
3. Define baselines: repeat last month, 3-month average, a straight-line 6-month trend, and
   random flagging.
4. Test candidate methods against them: an exponential decline-curve fit (`dca_exp.py`) and an
   LSTM neural network (`train_lstm.py`).
5. Backtest on three non-overlapping 3-month windows in 2026, using only months before each
   cutoff to forecast.
6. In each window, flag the 20% of batteries with the largest predicted drop and compare with
   what actually happened (`evaluate_methods.py`).
7. Repeat under a changed setting for batteries that stop reporting, and break the results down
   by window and by battery size.

The exponential decline curve was selected because it ranked batteries best. It was chosen after
seeing the 2026 results, which is stated as a limitation.

## Alternatives considered

| Option | Decision and reason |
|---|---|
| Bus transit transfer analysis (Red Deer public schedule data) | Not chosen: public data is schedules only, with no ridership to forecast or test |
| Predicting oil deposit locations from geological survey data | Not chosen: well locations reflect where companies chose to drill, so there is selection bias, and it needs geology expertise |
| Server capacity forecasting from my own game server logs | Not chosen: not enough logged history |
| Single field or township | Not chosen: townships hold at most about 60 single-well oil batteries, too few for a fair test, so all batteries are used |
| Formation and well context as extra inputs | Deferred to future work: wells could not be linked to batteries with the public files in the time available |
| Richer machine-learning model | Tried as an alternative (LSTM). It did not beat the simple decline curve |
| Counting batteries that stop reporting as zero output | Run as a changed-setting check, not the main setting, because a missing month can also mean reclassification or late reporting |

## Scope and exclusions

In scope: oil single-well batteries, monthly oil rate per operating hour, forecasts three months
ahead, months 2024-01 to 2026-10.

Out of scope, with reasons:
- Multiwell batteries and oil sands: production is allocated across wells or is outside the
  conventional files, so numbers are not comparable.
- Formation, drilling type and other well context: deferred (above).
- Reserves, economics, and recommending work on specific sites: outside the data and the
  decision.
- Any data that is private, confidential, or from an employer or client: only public Petrinex
  data is used.

## Data

Petrinex Alberta Public Data, Conventional Volumetric monthly files, filtered to crude oil
single-well batteries. Details, cleaning, and permission notes are in `Kade-data-sources.md`.

## Success measure and acceptance target

Success measure: among the 20% of batteries a method flags as most likely to drop, the share that
really dropped by at least X% over the following 3 months (X tested at 20%, 30%, and 40%),
compared with the share among all batteries (the base rate).

Acceptance target (for the main run, written down after the first evaluation run): the selected
method's flagged share at a 20% drop is at least twice the base rate, and it is ahead of every
baseline in every test window.

## Outcome against the target

Met in the main run: 32.2% of flagged batteries dropped 20% or more against a base rate of
15.2% (lift 2.12), ahead of every baseline in all three windows. In the changed setting the lift
is 1.93, still ahead of every baseline in every window. See `Kade-evaluation.md`.

## Changes made

| Date | Change | Reason |
|---|---|---|
| Early work | Narrowed from comparing several topics to production forecasting for single-well oil batteries | Public data with a clear outcome to test |
| 2026-11-20s | Dropped formation and well context from the main analysis | Wells could not be linked to batteries in the time available |
| 2026-11-29 | Kept the LSTM as a tested alternative; moved the decline curve out of the baselines | The LSTM did not beat the decline curve; clearer roles |
| 2026-12-02 | Fixed the base-rate and lift columns and the decline curve's handling of rising batteries; added a changed-setting section, an acceptance target, and the user and decision | Peer review feedback and checking the results |

## Functional requirements

The functional requirements register is in `Kade-functional-requirements.md`.
