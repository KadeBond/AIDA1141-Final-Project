# Responsible use

## Permissions and privacy

- **Source:** public data from Petrinex Alberta Public Data, provided by the AER for
  non-commercial educational use without further permission, on conditions of
  attribution, due diligence on accuracy, and not presenting it as official. See
  `Kade-data-sources.md`.
- **Personal information:** none. The data is aggregated by facility. It names
  operators and locations of facilities, which are already public.
- **What is shared:** the repository holds code and results, not the raw data.
  No credentials, private connection details, or restricted data are included.

## What the method can and cannot do

- It ranks batteries by how much their production is likely to fall, using only
  past monthly production.
- It cannot explain why a battery is falling and cannot see repairs, equipment
  changes, pressure, prices, or operating decisions.
- It is not accurate enough to confirm a problem. In testing, about two in three
  flagged batteries did not drop by 20%.
- It applies only to single-well oil batteries and was tested only on 2026.

## Risks and how they are handled

| Risk | Why it matters | Mitigation |
|---|---|---|
| False flags | A reviewer's time is spent on batteries that are fine | The list is a review order, not a verdict. About two in three flags are expected to be misses |
| Missed problems | A battery that falls without being flagged goes unreviewed | The list does not replace routine monitoring or field knowledge |
| Treating a flag as a decision | Cutting spending or shutting in a site because of a number | A person must review a flag and its context before any action |
| Shut-ins read as decline | A temporary outage looks like a falling battery | Check operating hours and recent site records before concluding anything |
| Batteries that vanish | A missing month may mean shut-in, reclassification, or late reporting | Results were tested both ways; flagged batteries with missing months need a manual check |
| Data revisions | Operators amend past months, and recent months may be incomplete | Re-run on fresh data; do not rely on the latest month alone |
| Over-trust in a method chosen after the fact | The decline curve was picked after seeing the test results | Re-test on new months before relying on it again |
| Use outside its scope | Multiwell batteries, oil sands, other periods | Do not apply the results there without testing |

## Human oversight

- A production engineer reviews every flagged battery. No action is taken on a
  flag alone.
- The reviewer checks the battery's recent hours, any known repairs or changes,
  and operator records, and records whether the flag was a real decline.
- The method is re-run and re-checked on newer months before each use. If the
  share of flags that turn out to be real falls toward chance (about 15% for a
  20% drop), stop using the list until it is reviewed.

## Use of AI in this project

AI assistance was used, and how is recorded in `Kade-ai-use.md`.
