# NYC Open Data — Mayor's Office of Immigrant Affairs (MOIA) Datasets

This file covers every NYC Open Data asset whose **Dataset-Information_Agency = "Mayor's Office of Immigrant Affairs (MOIA)"**. The label was verified via the Socrata Discovery API on 2026-12-29: the agency query returns exactly **2** assets, both of type `dataset`. Free-text searches for "immigrant", "interpretation", "language access", "immigration legal", "IDNYC", "ActionNYC", "asylum" and "We Speak NYC" found no other asset under the label, and no file or link (`href`) assets. Rows are sorted by lifetime page views; staleness is measured against 2026-12-29. Machine-readable: [opendata-moia.json](opendata-moia.json).

The pattern is a **corpus that stopped in the pandemic**. Both assets promise **"Annually"**, both are **`Automation: No`**, and neither has been updated since it was first published. Meanwhile MOIA maintains two live tables on nyc.gov as CSV files (the organization directory and the language access coordinators) that are not on Open Data at all. See [crosswalk.md](crosswalk.md).

| Views | ID | Name | Rows | Cols | Covers | Data updated | Days stale | Stated frequency | Automated |
|--:|---|---|--:|--:|---|---|--:|---|---|
| 1,344 | `mcti-yg8i` | MOIA In-person Interpretation Service Requests | 364 | 10 | 2017-07-11 → 2019-06-27 | 2020-02-06 | 2,518 | Annually | No |
| 959 | `pnpe-ubtz` | Citywide Hard to Reach Know Your Rights Engagements | 235 | 11 | 2019-07-23 → 2020-06-30 | 2021-01-08 | 2,181 | Annually | No |

Both are filed under the **Social Services** category. Neither carries an address, BBL, BIN or the geography spine; the only location field is a ZIP code.

## Interpretation requests: `mcti-yg8i`

"MOIA contracts with a vendor to provide in-person interpreters at certain City-sponsored events." The vendor is not named. One row per request **per language**: **226** distinct `requestid`s (`IR-1` …) over **364** rows, so `requestid` is not a row key.

- `type`: Simultaneous 270, Consecutive 94.
- `agency`: `Mayoral Office` 348, `Non Mayoral Office` 16. The requesting office is not named.
- `language`: **27** values. Spanish 168, Chinese - Mandarin 65, Chinese - Cantonese 23, French 21, Bengali 14, Arabic 12, Russian 11, Haitian Creole 10.
- `event`: **160** free-text values, e.g. Town Hall 47, Know Your Rights Forum 18 (plus `KYRF` 7), State of the City 9.
- `numinterp` sums to **653** interpreters. `starttime`/`endtime` are text (`7:00:00 PM`). `zip` is present on every row (83 distinct).
- Rows by year: 2017 63, 2018 190, 2019 111.

## Know Your Rights engagements: `pnpe-ubtz`

"List of all Citywide Hard to Reach Know Your Rights conducted by MOIA partners." There is **no ID column**, no event name and no partner name.

- **235** events, **4,382** attendees, **505** people requesting immigration legal referrals, **250** receiving in-house referrals.
- `borough`: Bronx 74, Brooklyn 66, Queens 58, Manhattan 34, Staten Island 3. `zip_code` is typed **number**, and 3 rows hold 4-digit values (`1126`, `1454`, `1121`).
- `primary_language`: Spanish 114, English 90, French 12, Chinese-Mandarin 7, Mixed 4, then single digits (one null). `list_of_languages` is pipe-delimited (`English|Spanish`), 69 combinations.
- By month the series runs through 2020-06 (49 events that month, the busiest), then stops.

## MOIA-relevant data owned by others

The crawl and catalog searches point to these. None is MOIA's, and MOIA's own LL30 rollup is not among them.

| ID | Name | Owner | Rows / note | Updated |
|---|---|---|---|---|
| `kvhd-5fmu` | NYC Benefits Platform: Benefits and Programs Dataset | NYC Opportunity | 2 MOIA rows: `P119en` MOIA Immigration Legal Support Centers (2026-04-16), `P121en` We Speak NYC (2024-08-21); agency spelled `NYC Mayor's Office of Immigrant Affairs (MOIA)` on one and `Mayor's Office of Immigrant Affairs (MOIA)` on the other | 2026-12-03 |
| `dzvt-6g3v` | 311 Interpreter Wait Time | OTI | 1,070,123 calls (2023-01-01 → 2026-11-30): `call_time`, `language`, `connect_time_sec` | 2026-12-10 |
| `wapz-jfhq` | DCWP Language Line Interpretation Services | DCWP | agency interpretation log | 2026-12-25 |
| `i3s8-fikq` / `n5t6-emde` | NYC Parks Language Access Requests / Telephonic Interpretation Tracker | DPR | agency logs | 2026-12-04 |
| `fydx-dgvr` | Directory of Requests for Telephonic Interpretation | DOHMH | agency log | 2024-11-12 |
| `ajin-gkbp` / `9ji4-nien` | LEP speakers by language / by community district | CEC | population context | 2022-04-25 |
| `rtmc-bhid` | IDNYC Applications and Cards Issued | HRA (see [../hra/](../hra/)) | monthly counts | 2026-12-28 |

Agency interpretation logs are what LL30 asks every covered agency to track; four agencies publish theirs. The citywide totals MOIA compiles from 45 agencies (**>1,632,882** telephonic interpretations in FY26) exist only in the 145-page PDF report.

## Not on Open Data (MOIA-maintained)

| Data | Where | Size | Freshness |
|---|---|---|---|
| Immigrant Serving Organizations directory | `assets/immigrants/data/immigrant-serving-organizations.csv` | 1,792 rows | Last-Modified 2026-12-11 |
| Language Access Coordinators | `assets/immigrants/data/language-access-coordinators.csv` | 50 rows | Last-Modified 2026-01-26 |
| Legal Support Center sites | Canva PDF flyers (55 PDFs) | 33 sites | 2026-01-26 |
| LL30 agency metrics | `FY26-LL30_Final.pdf` | 45 agencies, 145 pages | 2026-12-15 |
| We Speak NYC classes | inline JSON on wespeaknyc.cityofnewyork.us | 75 classes | current (classes start 2027-01) |
