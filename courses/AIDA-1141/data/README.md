# Data

Raw and processed data are **not committed**. This page explains how to rebuild
them. Terms of use are recorded in `shared-resources/Kade-data-sources.md`.

## Source

Petrinex, Alberta Public Data (Public Data section of petrinex.ca): the
Conventional Volumetric Data Download, one file per month.

## What is used

| File | Where | Saved as |
|---|---|---|
| Conventional Volumetric monthly files, 2024-01 to 2026-10 (34 months) | Conventional Volumetric Data Download on the Petrinex Alberta Public Data page | `data/raw/vol/` |

`python src/get_csv.py` downloads these files and unzips them so `load_volumes.py` can read them.

To download by hand instead: on the Petrinex page, tick one month at a time in
the Conventional Volumetric Data Download section, download, unzip, and save each
file in `data/raw/vol/`. The month is read from inside each file, so file names
only need to be different from each other.

## What is not used

Facility Infrastructure, Well Licence, and the Formation Codes lookup were
downloaded and explored. They were left out of the final analysis because
formation and well context could not be linked to batteries in the time
available (see the project plan).

## Rebuild steps

1. Put the monthly files in `data/raw/vol/`.
2. Run `python src/load_volumes.py`. It writes `data/processed/oil_single_well_history.csv`
   and `evidence/coverage-summary.md`.
3. Optional: run `python src/train_lstm.py`, which writes `data/processed/lstm.pt`.

## Not committed (see .gitignore)

- `data/raw/`
- `data/processed/`
