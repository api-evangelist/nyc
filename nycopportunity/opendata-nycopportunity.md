# NYC Open Data — NYC Opportunity Datasets

All NYC Open Data assets whose **Dataset-Information_Agency = "Mayor's Office for Economic Opportunity"** (verified via the Socrata Discovery API, 2026-12-18). **33** assets (32 datasets + 1 href), sorted by lifetime page views. Machine-readable: [opendata-nycopportunity.json](opendata-nycopportunity.json).

The shape of the corpus is the story: **one live product and a lot of history.** The flagship **NYC Benefits Platform: Benefits and Programs Dataset** (`kvhd-5fmu`) is updated **Weekly** (automated) and is the content behind access.nyc.gov, keyed by the same `program_code` (S2R###) the Benefits Screening API returns; its multilingual twin (`yjpx-srhp`) is also fresh. **Every other asset — 31 of 33 — was last updated more than a year before 2026-12-18.** The **NYCgov Poverty Measure** microdata ends at data year **2018** (14 yearly files, all last touched July 2021); EquityNYC (`8ek7-jxw6`) is labeled *Annually* but last updated 2023-01; workforce metrics (`r2np-vamf`) are labeled *Quarterly* but last updated 2022-02. The superseded **Benefits and Programs API (Historical)** (`2j8u-wtju`, 2019) is still the second most-viewed asset. The office's real API appears only as an **href** (`qcqw-kzj6`). See [crosswalk.md](crosswalk.md).

## All assets (33)

| Views | Type | ID | Name | Cols | Freq (label) | Data updated | >1 yr? |
|--:|---|---|---|--:|---|---|---|
| 16,862 | dataset | `kvhd-5fmu` | NYC Benefits Platform: Benefits and Programs Dataset | 34 | Weekly | 2026-12-03 | **fresh** |
| 10,163 | dataset | `2j8u-wtju` | Benefits and Programs API (Historical) | 34 | Historical data | 2019-05-16 | **stale** |
| 8,265 | dataset | `8ek7-jxw6` | EquityNYC Data (Previously Social Indicator Report Data) | 11 | Annually | 2023-01-11 | **stale** |
| 7,548 | dataset | `cts7-vksw` | NYCgov Poverty Measure Data (2018) | 61 | Historical data | 2021-07-27 | **stale** |
| 3,524 | dataset | `yjpx-srhp` | NYC Benefits Platform: Benefits and Programs Multilingual Dataset | 34 | As needed | 2026-12-03 | **fresh** |
| 2,698 | dataset | `aqqw-n6ec` | NYCgov Poverty Measure Data (2014) | 61 | Historical data | 2021-07-27 | **stale** |
| 2,427 | dataset | `r2np-vamf` | Performance Metrics for Workforce Development Programs | 7 | Quarterly | 2022-02-18 | **stale** |
| 1,898 | dataset | `c5up-ki6j` | Verified Locations for NYC City-Funded Social Service Contracts FY2018 (Contract) | 10 | Historical data | 2019-05-09 | **stale** |
| 1,862 | href | `qcqw-kzj6` | NYC Benefits Screening API | — | As needed | 2019-04-19 | **stale** |
| 1,534 | dataset | `29km-avyc` | Verified Locations for NYC City-Funded Social Service Contracts FY2018 (Location) | 11 | Historical data | 2019-05-09 | **stale** |
| 1,333 | dataset | `xaa3-fatk` | Verified Locations for NYC City-Funded Social Service Contracts (Address Verification) | 6 | Historical data | 2019-05-09 | **stale** |
| 1,259 | dataset | `qb86-fg8z` | Verified Locations for NYC City-Funded Social Service Contracts FY2018 (Organization) | 3 | Historical data | 2019-05-09 | **stale** |
| 1,203 | dataset | `y9si-s7ab` | Verified Locations for NYC City-Funded Social Service Contracts - Sites | 40 | Annually | 2021-05-13 | **stale** |
| 1,186 | dataset | `922w-z7da` | Verified Locations for NYC City-Funded Social Service Contracts FY2018 (Physical Address) | 21 | Historical data | 2019-05-09 | **stale** |
| 1,097 | dataset | `2bvn-ky2h` | Verified Locations for NYC City-Funded Social Service Contracts - Contracts | 10 | As needed | 2021-05-13 | **stale** |
| 1,063 | dataset | `a6kg-wufg` | Verified Locations for NYC City-Funded Social Service Contracts (Taxomony) | 4 | Historical data | 2018-03-26 | **stale** |
| 1,059 | dataset | `x882-mwt5` | Verified Locations for NYC City-Funded Social Service Contracts - Providers | 18 | Annually | 2021-05-13 | **stale** |
| 1,028 | dataset | `u4ef-3s9d` | Verified Locations for NYC City-Funded Social Service Contracts FY2018 (Service) | 4 | Historical data | 2019-05-09 | **stale** |
| 1,022 | dataset | `8gr8-ngjc` | Verified Locations for NYC City-Funded Social Service Contracts FY2018 (Service At Location) | 6 | Historical data | 2019-05-09 | **stale** |
| 956 | dataset | `76hw-72td` | NYCgov Poverty Measure Data (2017) | 61 | Historical data | 2021-07-27 | **stale** |
| 911 | dataset | `3t6s-yb67` | Verified Locations for NYC City-Funded Social Service Contracts - Programs | 11 | Annually | 2021-05-13 | **stale** |
| 890 | dataset | `bwhw-9jek` | Verified Locations for NYC City-Funded Social Service Contracts FY2018 (Service Taxomony) | 3 | Historical data | 2019-05-09 | **stale** |
| 829 | dataset | `2ji4-fd5z` | NYCgov Poverty Measure Data (2005) | 61 | Historical data | 2021-07-26 | **stale** |
| 723 | dataset | `ahcp-vck8` | NYCgov Poverty Measure Data (2015) | 61 | Historical data | 2021-07-27 | **stale** |
| 699 | dataset | `ya22-5bh7` | NYCgov Poverty Measure Data (2010) | 61 | Historical data | 2021-07-27 | **stale** |
| 691 | dataset | `tpt8-yikk` | NYCgov Poverty Measure Data (2016) | 61 | Historical data | 2021-07-27 | **stale** |
| 648 | dataset | `i85y-pwpn` | NYCgov Poverty Measure Data (2006) | 61 | Historical data | 2021-07-26 | **stale** |
| 610 | dataset | `kx6j-f3vm` | NYCgov Poverty Measure Data (2007) | 61 | Historical data | 2021-07-27 | **stale** |
| 559 | dataset | `j9we-9a43` | NYCgov Poverty Measure Data (2009) | 61 | Historical data | 2021-07-27 | **stale** |
| 559 | dataset | `yhck-bxbs` | NYCgov Poverty Measure Data (2013) | 61 | Historical data | 2021-07-27 | **stale** |
| 556 | dataset | `ew6u-9hb3` | NYCgov Poverty Measure Data (2012) | 61 | Historical data | 2021-07-27 | **stale** |
| 554 | dataset | `4rz2-mrsh` | NYCgov Poverty Measure Data (2008) | 61 | Historical data | 2021-07-27 | **stale** |
| 548 | dataset | `py32-wyad` | NYCgov Poverty Measure Data (2011) | 61 | Historical data | 2021-07-27 | **stale** |

## Groupings

- **Benefits Platform (live):** `kvhd-5fmu` (Weekly, 34c, 78 rows) + multilingual `yjpx-srhp` — program name/acronym/category, plain-language eligibility, required documents, how-to-apply per channel, get-help per channel, population served, agency. Superseded: `2j8u-wtju` (2019).
- **Screening API pointer:** `qcqw-kzj6` — an href to the NYC Benefits Screening API (no rows).
- **NYCgov Poverty Measure:** 14 yearly microdata files, 2005–2018 (61c each; ACS PUMS augmented with NYCgov income, threshold, poverty status and estimated taxes/benefits/expenses). Latest: `cts7-vksw` (2018).
- **EquityNYC:** `8ek7-jxw6` (11c) — indicator values by domain/dimension/period.
- **Workforce:** `r2np-vamf` (7c) — 13 performance metrics for City-funded workforce programs by subgroup.
- **Verified Locations for City-funded social service contracts:** current-format Sites `y9si-s7ab` (40c, BBL/BIN spine), Providers `x882-mwt5`, Programs `3t6s-yb67`, Contracts `2bvn-ky2h` (all 2021-05) + an FY2018 suite of 8 assets (2019) and a Taxonomy file (2018).

## What is missing

- **No current poverty measure** — nothing after data year 2018 on Open Data, though the Poverty Research Unit still produces the measure and povertyatlas.nyc.gov presents it (a Next.js app, no documented API).
- **No screening data or API on Open Data** — only an href; the API itself is token-gated.
- **No freshness contract** — frequency labels (*Annually*, *Quarterly*) contradict last-updated dates on most assets.
- **No saved-screen / referral surface** — nothing (dataset or API) for the handoff from screen to application.
