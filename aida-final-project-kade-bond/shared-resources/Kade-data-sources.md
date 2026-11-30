# Data sources

## Source

**Petrinex, Alberta Public Data** (petrinex.ca, Public Data section): the
Conventional Volumetric Data Download, one file per month. Petrinex is the system
Alberta operators report production to. The data is public and aggregated by
facility. It contains no personal information.

- Months used: 2024-01 to 2026-10 (34 files).
- Downloaded: 2026-11-25.
- Downloaded with: `courses/AIDA-1141/src/get_csv.py`.

## Permission

The data comes from the Alberta Public Data section of the Petrinex website, which
the Alberta Energy Regulator (AER) provides. The "Copyright and Permission to
Reproduce" notice on that page says the information is non-confidential and has
been posted for personal and public non-commercial (educational) use. It may be
reproduced in whole or in part, by any means, without charge or further
permission from the AER, on these conditions:

- users exercise due diligence to make sure the reproduced material is accurate;
- the source is identified as information provided by the AER; and
- the reproduction is not presented as an official version of the AER material or
  as made in affiliation with, or endorsed by, the AER.

Commercial redistribution of multiple copies of the material is prohibited
without the AER's prior written permission.

**How this project meets the terms**
- **Use:** this is a college coursework project, which I read as non-commercial
  educational use. No data is sold or redistributed commercially.
- **Sharing:** the repository holds code and summary results, not the raw files.
  Anyone can rebuild the data from the public source using the steps in
  `courses/AIDA-1141/data/README.md`.
- **Source:** the README and this document identify the data as information
  provided by the AER through Petrinex Alberta Public Data.
- **Not official:** nothing here is an official AER publication or endorsed by the
  AER.
- **Accuracy:** the AER says it does not warrant that the information is entirely
  accurate and advises users to confirm it before relying on it. This project
  treats the data as unverified, uses it only to compare forecasting methods, and
  does not make claims about any specific site. See `Kade-responsible-use.md`.

No credentials, private data, or restricted data are used. Paid AER data products
were not purchased.

## Fields used

| Field | Meaning  | Used for |
|---|---|---|
| `ProductionMonth` | Month the volume refers to | Time axis |
| `ReportingFacilityID` | Battery identifier | Following a battery over time |
| `ReportingFacilitySubTypeDesc` | Facility type description | Filter: CRUDE OIL SINGLE-WELL BATTERY |
| `ActivityID` | What the row reports | Filter: PROD (production) |
| `ProductID` | Which product | Filter: OIL |
| `Volume` | Reported volume for the month (units not confirmed; probably cubic metres) | Oil rate |
| `Hours` | Hours on production in the month | Oil rate per hour |
| `SubmissionDate` | When the row was submitted | Keeping the latest of duplicate rows |
| `FacilityTownship`, `FacilityRange`, `FacilityMeridian` | Surface location of the facility | Coverage summary by area |

## Preparation

1. Keep only rows with subtype CRUDE OIL SINGLE-WELL BATTERY, activity PROD, and
   product OIL.
2. Convert `Volume` and `Hours` to numbers (anything that cannot be converted
   becomes blank) and parse `ProductionMonth` into a date.
3. Where a battery has two rows for the same month, keep the one with the latest
   `SubmissionDate`. In the January 2026 file this removed 2 of 2,956 rows. The
   extra rows are assumed to be amended submissions; that was not verified.
4. Drop rows with blank `Hours`.
5. Calculate oil rate per operating hour as `Volume / Hours` (blank where hours
   are zero), so that a month with fewer operating hours is not read as a decline.
6. For the models, place each battery on a full month grid so that a skipped
   month is a gap and is never treated as consecutive with the months around it.

## Quality checks

- All 34 months loaded with none missing (`evidence/coverage-summary.md`).
- 4,324 single-well oil batteries appear at some point. 2,667 have at least 24
  months of data, 1,396 have all 34, and the median is 30 months. Batteries start
  and stop, so many have shorter histories.
- A battery's rate is judged only if it has at least 12 months of history and its
  last 6 months present.
- Between 139 and 216 batteries per test window have missing months in the
  forecast period. They are excluded in the main run and counted as zero output
  in the changed-setting run.

## Limitations

- Monthly data hides what happens inside a month, such as the timing of shut-ins.
- A single-well battery approximates one well. A well can be reconnected to a
  different battery over time.
- The data excludes confidential and experimental records, multiwell batteries
  (which cover most of Alberta's oil production), and oil sands. Results describe
  single-well oil batteries only.
- Operators can amend past months, and the most recent months may be incomplete.
- Volume units were not confirmed. Because results use relative change, this does
  not affect the conclusions.
- A missing month can mean a shut-in, a reclassification, or late reporting. The
  data cannot say which.

## Explored but not used

Facility Infrastructure, Well Licence (with formation and drilling type), and the
Formation Codes lookup were downloaded and explored. They were left out because
formation and well context could not be linked to batteries with these public
files in the time available.
