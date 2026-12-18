# NYC Open Data — DOP Datasets

All NYC Open Data assets whose **Dataset-Information_Agency = "Department of Probation (DOP)"** (verified via the Socrata Discovery API, 2026-12-18). **18** assets, all datasets, sorted by lifetime page views. **14** had data updated since July 2026 (2026-09-18 or 2026-10-30). Machine-readable: [opendata-dop.json](opendata-dop.json).

The shape of the corpus is the story. DOP's **performance numbers are open and fresh** — monthly caseload, closings, investigations and rearrest rates for adults and juveniles, plus twice-yearly annual summaries. Its **"where do I go" data is frozen**: the most-viewed asset, the office directory, was last updated in 2017. Everything is **aggregate**; DOP publishes no individual-level records.

## DOP assets (18)

| Views | Type | ID | Name | Cols | Freq | Data updated |
|--:|---|---|---|--:|---|---|
| 3,347 | dataset | `tfbb-gszk` | Directory Of DOP Office Locations | 12 | Annually | **2017-09-16** |
| 2,142 | dataset | `c87b-2j3i` | DOP Juvenile Rearrest Rate (Monthly Average) | 4 | Monthly | 2026-10-30 |
| 2,100 | dataset | `5dfs-vnre` | Department of Probation (DOP) Annual Juvenile Cases | 16 | Annually | 2026-09-18 |
| 1,995 | dataset | `c49b-3kmd` | DOP Juvenile Case Count By Type | 5 | Monthly | 2026-10-30 |
| 1,939 | dataset | `arhf-esqb` | DOP Adult Probationers Rearrested As A Percentage Of NYPD Arrest Report (Monthly Average) | 4 | Monthly | 2026-10-30 |
| 1,924 | dataset | `vk9f-gvzq` | DOP Juvenile Investigations Assigned | 5 | Monthly | 2026-10-30 |
| 1,913 | dataset | `tngj-drbu` | Target Community District | 5 | As needed | **2013-06-21** |
| 1,909 | dataset | `7m8q-jgtg` | DOP Juvenile Probationers Rearrested As A Percentage Of NYPD Arrest Report (Monthly Average) | 4 | Monthly | 2026-10-30 |
| 1,792 | dataset | `u6p4-fsey` | DOP Adult Case Closings By Reason | 5 | Monthly | 2026-10-30 |
| 1,783 | dataset | `kkwv-djnk` | DOP Adult Investigations Ordered | 5 | Monthly | 2026-10-30 |
| 1,660 | dataset | `gk9u-c3tv` | DOP Adult Rearrest Rate (Monthly Average) | 4 | Monthly | 2026-10-30 |
| 1,631 | dataset | `xsj8-452q` | Department of Probation (DOP) Annual Adult Cases | 18 | As Needed | 2026-09-18 |
| 1,616 | dataset | `y3gq-zv28` | DOP Adult Case Count By Type | 5 | Monthly | 2026-10-30 |
| 1,457 | dataset | `su6u-afcg` | Family & Adult Court Contact Information | 2 | As needed | **2017-07-12** |
| 1,455 | dataset | `jign-uhe6` | Arches Organization Information | 13 | Annually | **2017-09-16** |
| 1,377 | dataset | `sefr-5pmx` | DOP Juvenile Case Closings By Type | 5 | Monthly | 2026-10-30 |
| 1,327 | dataset | `wha7-46h5` | DOP Juvenile Case Closings By Reason | 5 | Monthly | 2026-10-30 |
| 1,161 | dataset | `k72f-2ytm` | DOP Adult Case Closings By Type | 5 | Monthly | 2026-10-30 |

## Groupings

- **Monthly supervision metrics (8):** caseload by type (`y3gq-zv28`, `c49b-3kmd`), closings by reason/type (`u6p4-fsey`, `k72f-2ytm`, `wha7-46h5`, `sefr-5pmx`), investigations (`kkwv-djnk`, `vk9f-gvzq`) — near-identical 5-column shapes (Region, Year, Month, category, count).
- **Rearrest indicators (4):** `gk9u-c3tv`, `c87b-2j3i`, `arhf-esqb`, `7m8q-jgtg` — 4 columns (Region, Year, Month, Rate).
- **Annual summaries (2):** `xsj8-452q` (adult, 205 rows), `5dfs-vnre` (juvenile) — calendar and fiscal year by borough.
- **Places & contacts (4, stale):** `tfbb-gszk`, `jign-uhe6`, `su6u-afcg`, `tngj-drbu`.

## Observed quality issues (SODA spot queries)

- Display column **Region** is SODA field **`borough`** (querying `region` returns `no-such-column`); values include `Citywide`.
- Monthly tables include **empty rows** (`{}` returned by `y3gq-zv28` and `kkwv-djnk`).
- `xsj8-452q` exposes `early_discharge_requests` and `early_discharge_requests_1` for "Requests Approved"/"Requests Disapproved" — the API field names lose the meaning.

## What is missing

- **No live directory** of offices, NeON sites, Nutrition Kitchens or Clothing Closets with hours — the web pages carry it as prose and a PDF flyer.
- **No intake** for the NeON Volunteer/Donate page — the net-new write.
- **No API** over any of it beyond per-dataset SODA endpoints.
