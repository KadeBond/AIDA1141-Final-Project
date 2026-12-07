# Shared data provenance and permissions

| Input | Source/owner | Permission/licence | Retrieved/versioned | Record grain and fields | Preparation | Limitations |
|---|---|---|---|---|---|---|
| Conventional Volumetric monthly files | Alberta Energy Regulator (AER), published through Petrinex Alberta Public Data. Public | AER "Copyright and Permission to Reproduce" notice: non-commercial (educational) use and reproduction allowed without charge or further permission, if the source is identified, accuracy is checked, and it is not presented as official or endorsed by the AER | 2026-11-25; months 2024-01 to 2026-10 | One row per facility, activity and product per month; fields used: month, facility ID, facility subtype, activity, product, volume, hours, submission date, township, range, meridian | Filter to crude oil single-well batteries and oil production; drop blank-hours rows; keep the latest of duplicate submissions; rate per hour | AER does not warrant accuracy; data can be amended; recent months may be incomplete; single-well batteries only |

The data is public, aggregated by facility, and contains no personal information. The raw files are not committed. Full notes are in `Kade-data-sources.md`.
