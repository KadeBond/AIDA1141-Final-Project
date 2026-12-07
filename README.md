# Flagging Alberta oil batteries for review using production forecasts

AIDA 1141 Final Professional Project. Kade Bond. Last updated 2026-12-02.

## Purpose

Operators have limited time to review oil sites for servicing or monitoring. This project uses
public Alberta production data to forecast monthly oil rates for single-well oil batteries, and
tests whether a forecast can pick out the batteries most likely to drop over the next three
months better than simple baselines. The output informs a human reviewer, a production engineer
or field consultant, who decides which batteries to review first. It does not decide what work
to do on any site.

## Main result

Using public monthly data from 2024-01 to 2026-10, an exponential decline curve ranked batteries
better than every baseline. Of the batteries it flagged (the 20% with the largest predicted
drop), 32% dropped by 20% or more over the next three months, against 15% of all batteries and
17% for random flagging. The ordering held in every test window, in every battery-size group,
and when batteries that stop reporting were counted as zero output. An LSTM tested as an
alternative did not beat the decline curve. About two in three flagged batteries still did not
drop that much, so the list is for prioritising review, not for diagnosis. See
`shared-resources/Kade-decision-brief.md` and `shared-resources/Kade-evaluation.md`.

## Where to find things

| Looking for | File |
|---|---|
| Problem, user, decision, scope, success target | `shared-resources/Kade-project-plan.md` |
| Data source, permission, cleaning, limits | `shared-resources/Kade-data-sources.md` |
| Results, baselines and the changed-setting check | `shared-resources/Kade-evaluation.md` |
| Recommendation and conditions for human review | `shared-resources/Kade-decision-brief.md` |
| Privacy, risks, human oversight | `shared-resources/Kade-responsible-use.md` |
| AI use and verification | `shared-resources/Kade-ai-use.md` |
| Functional requirements with tests and evidence | `shared-resources/Kade-functional-requirements.md` |
| Contribution map | `shared-resources/Kade-course-contribution-map.md` |
| Response to peer review | `shared-resources/Kade-peer-review-response.md` |
| Retrospective and demo plan | `shared-resources/Kade-retrospective.md`, `shared-resources/Kade-demo-plan.md` |
| Scripts and how to run them | `courses/AIDA-1141/src/README.md` |
| Result files and figures | `courses/AIDA-1141/evidence/README.md` |
| How to rebuild the data | `courses/AIDA-1141/data/README.md` |

## Enrolled courses

AIDA 1141 only. All analysis, baselines, candidate methods and evidence are in this
repository's `courses/AIDA-1141/` folder.

## Setup

Tested with Python 3.14 on Windows. From `courses/AIDA-1141`:

    python -m venv .venv
    .venv\Scripts\activate
    pip install -r requirements.txt

`requirements.txt` includes `torch` and `scikit-learn`, which only `train_lstm.py` needs.

## How to run

From `courses/AIDA-1141`, with the environment active:

    python src/get_csv.py
    python src/load_volumes.py
    python src/train_lstm.py
    python src/evaluate_methods.py
    python src/evaluate_methods.py --missing-as-zero

`train_lstm.py` is optional: without its weights, `evaluate_methods.py` leaves the LSTM out.

## How to inspect without running

Read `courses/AIDA-1141/evidence/coverage-summary.md`, then `shared-resources/Kade-evaluation.md`
(with the figures in `courses/AIDA-1141/evidence/`), then `shared-resources/Kade-decision-brief.md`.

## Data and permissions

Source: information provided by the Alberta Energy Regulator (AER) through Petrinex Alberta
Public Data. This project is not an official version of the AER material and is not endorsed by
the AER. Permission and cleaning notes are in `shared-resources/Kade-data-sources.md`. Raw and
processed data are not committed. No credentials, private data, or restricted data are included.

## Known limits

Three test windows in 2026, one data source, the decline curve chosen after seeing the results,
and a drop defined as a lower rate per hour. Details are in the evaluation and responsible-use
documents.

