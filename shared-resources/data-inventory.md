# Shared data inventory

This project counts only for AIDA 1141, so no input is shared between courses. The inputs are
listed here for completeness.

| Input | Source | Permission | Retrieval and version | Limits |
|---|---|---|---|---|
| Conventional Volumetric monthly files, 2024-01 to 2026-10 (34 files) | Petrinex Alberta Public Data, provided by the AER | Non-commercial educational use permitted without further permission, with conditions (see `Kade-data-sources.md`) | Downloaded 2026-11-25 with `courses/AIDA-1141/src/get_csv.py`; not committed | Monthly facility-level data; excludes confidential records, multiwell batteries and oil sands |
| Facility Infrastructure, Well Licence, Formation Codes | Petrinex Alberta Public Data | Same | Downloaded and explored; not used in the final analysis | Wells could not be linked to batteries in the time available |
