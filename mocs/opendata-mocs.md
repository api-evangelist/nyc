# NYC Open Data — MOCS Datasets

All NYC Open Data assets whose **Dataset-Information_Agency = "Mayor's Office of Contract Services (MOCS)"** (verified via the Socrata Discovery API, 2026-12-18). **47** MOCS-labeled assets (33 datasets, 8 files, 5 external links, 1 filtered view), sorted by lifetime page views, plus the **DCAS-owned** City Record Online dataset that is *related but not MOCS's*. Machine-readable: [opendata-mocs.json](opendata-mocs.json).

The shape of the corpus is the story. MOCS runs the City's procurement system of record — **PASSPort** — yet its Open Data shelf is almost entirely **annual report exhibits and frozen snapshots**. Measured by each asset's `data_updated_at`, **45 of 47** assets have not had data updated in over a year (cutoff 2025-12-18); many date from 2014–2016, and 13 are `file`/`href` assets with no columns at all. Only the two **Doing Business** accountability tables (`72mk-a8z7`, `2sps-j9st`, Monthly, both refreshed 2026-12-15) are live. The live procurement data — solicitations, vendors, contracts — is **not on Open Data**: it ships daily from **PASSPort Public** (`a0333-passportpublic.nyc.gov`) as three large JavaScript arrays. See [apis-observed.md](apis-observed.md) and [crosswalk.md](crosswalk.md).

> Note: the brief for this assessment cited "31 not updated in over a year". That figure was **not reproduced** — by `data_updated_at` (and by metadata `updatedAt`) the count is **45**. The 31 may come from a different staleness measure on the portal facet; treat it as unverified.

## MOCS-owned assets (47)

| Views | Type | ID | Name | Cols | Freq | Data last updated |
|--:|---|---|---|--:|---|---|
| 18,063 | dataset | `irs3-wn2g` | Vendor List by Commodity | 3 | Annually | 2020-05-05 |
| 13,627 | dataset | `72mk-a8z7` | Doing Business Search - Entities | 4 | Monthly | **2026-12-15** |
| 9,609 | dataset | `ujre-m2tj` | Discretionary Award Tracker | 7 | As needed | 2021-06-30 |
| 8,228 | dataset | `9k82-ys7w` | Bid Tabulations (Historical) | 11 | Historical data | 2023-09-16 |
| 5,318 | dataset | `iwdd-99mu` | Construction Pipeline (Historical) | 23 | As needed | 2016-04-22 |
| 4,806 | filter | `uyiw-98i7` | HHS Accelerator Prequalified Providers | 9 | Monthly | 2024-09-01 |
| 4,471 | dataset | `2sps-j9st` | Doing Business Search - People | 9 | Monthly | **2026-12-15** |
| 3,463 | dataset | `xt4f-xvjw` | P-Card Purchase | 3 | Annually | 2021-06-07 |
| 3,315 | href | `824w-7c8u` | Local Law 63 Plan | — | As needed | 2015-02-18 |
| 3,024 | dataset | `7pza-ynkh` | MOCS 15 Largest Contracts | 5 | Annually | 2021-06-07 |
| 2,935 | dataset | `nd82-bi9f` | Procurement By Industry | 9 | Annually | 2014-10-23 |
| 2,748 | dataset | `a2w2-wg79` | Change Orders Cycle Time and Volume | 8 | Annually | 2021-06-07 |
| 2,660 | dataset | `rqvv-d722` | Largest Requirements Contracts | 5 | Annually | 2021-06-07 |
| 2,408 | dataset | `7bjc-nmt5` | Annual Concession Report (FCRC Report) | 8 | Annually | 2021-06-07 |
| 2,276 | dataset | `npe5-sakb` | Palantir Contract List (January 2011 to June 2017) | 7 | Historical data | 2020-06-22 |
| 2,231 | href | `64vf-hxyb` | Construction Pipeline | — | Annually | 2015-02-18 |
| 2,136 | dataset | `ws4c-4g69` | HHS Accelerator Past Procurements | 5 | As needed | 2014-11-26 |
| 2,126 | dataset | `d6di-qmzq` | Competitive Sealed Bid Cycle Time by Agency and Fiscal Year | 4 | Annually | 2021-06-07 |
| 2,117 | dataset | `6w36-zfn5` | Project Labor Agreements and Apprenticeship Directive | 8 | Annually | 2021-06-07 |
| 2,113 | dataset | `5w2t-dbac` | Local Law 76 of 2020 - COVID-19 Contracts | 19 | Quarterly | 2022-10-14 |
| 1,822 | dataset | `7kc8-z939` | FCRC Annual Concession Plan | 18 | Annually | 2016-04-22 |
| 1,808 | dataset | `rbvx-jqnh` | FCRC Annual Concession Plan Franchises | 18 | Annually | 2016-04-22 |
| 1,772 | dataset | `2rd2-9uwy` | Local Law 50 New York State Food Purchasing FY15 | 4 | Annually | 2015-12-17 |
| 1,649 | dataset | `bj6m-ydtj` | MWBE Waivers | 5 | As needed | 2014-10-26 |
| 1,648 | href | `egea-b8r5` | LL63 of 2011 Plan | — | Annually | 2017-07-12 |
| 1,634 | dataset | `ewmy-2fww` | Procurements by Size | 10 | Annually | 2014-10-23 |
| 1,553 | file | `nzih-r6xb` | Procurement By Method | — | As needed | 2014-10-24 |
| 1,446 | dataset | `3ups-txji` | Small Purchase Report | 8 | Quarterly | 2016-04-22 |
| 1,367 | dataset | `qt4e-9a97` | Prompt Payment Interest Rates | 4 | Annually | 2015-12-17 |
| 1,242 | file | `twim-r7xp` | Franchise and Concession Review Committee | — | As needed | 2014-10-24 |
| 1,146 | dataset | `mfz4-pj9t` | RFP Summary by Agency and Fiscal Year | 4 | Annually | 2021-06-30 |
| 1,109 | href | `29wz-ciej` | Local Law 1 Plan | — | Annually | 2017-07-12 |
| 1,017 | file | `qiwn-t99b` | Annual Procurement Indicator Report FY15 | — | Annually | 2015-12-17 |
| 1,012 | file | `u2m4-wh3s` | Local Law 1 City Council Report FY 2015 | — | Quarterly | 2015-12-17 |
| 985 | dataset | `73qb-dcc3` | Persons Removed from Doing Business Database | 8 | As needed | 2021-06-30 |
| 928 | dataset | `rdjw-z878` | CBO Expense Report | 6 | Annually | 2020-04-25 |
| 925 | dataset | `aejp-3ws7` | Local Law 22 of 2015 Worker Cooperative Reports | 6 | Annually | 2020-04-25 |
| 921 | file | `s7k9-vr5b` | Fiscal 2013 Appendices | — | As needed | 2014-10-26 |
| 901 | file | `5rx8-ct65` | Competitiveness | — | As needed | 2014-10-24 |
| 871 | dataset | `p2q7-at72` | Environmentally Preferable Purchasing FY15 - Construction | 6 | Annually | 2015-12-17 |
| 849 | dataset | `tdhn-vze8` | HHS Invoice Cycle Time | 4 | Annually | 2021-06-30 |
| 818 | dataset | `5jwd-xj5z` | Preferred Source Procurements FY15 | 2 | Annually | 2015-12-17 |
| 792 | file | `294z-97kb` | Environmentally Preferable Procurements | — | As needed | 2014-10-24 |
| 703 | href | `2p3a-y7d4` | Human Services Annual Plan | — | Annually | 2015-02-18 |
| 661 | file | `9rim-7u4b` | Human Services Plan | — | Annually | 2017-07-13 |
| 648 | dataset | `hpp2-afag` | Top 5 Responsibility Determination Cycle Time | 4 | Annually | 2021-06-30 |
| 576 | dataset | `jt9i-9gxr` | Environmentally Preferable Purchasing  FY15 - Goods | 5 | Annually | 2015-12-17 |

## Related but NOT MOCS-owned

| Views | Type | ID | Name | Owner |
|--:|---|---|---|---|
| 378,913 | dataset | `dg92-zbpx` | City Record Online (37 cols, Daily) | **Department of Citywide Administrative Services (DCAS)** |

The City Record Online site (`a856-cityrecord.nyc.gov`) links this dataset directly. It is where procurement notices are published, but the Open Data publisher of record is DCAS, not MOCS.

## Groupings

- **Vendor accountability (live):** Doing Business Search — Entities (`72mk-a8z7`) and People (`2sps-j9st`), Monthly; Persons Removed from Doing Business Database (`73qb-dcc3`).
- **Vendors / providers (stale):** Vendor List by Commodity (`irs3-wn2g`, data 2020), HHS Accelerator Prequalified Providers (`uyiw-98i7`, filter view, 2024).
- **Solicitations & bids (historical):** Bid Tabulations (Historical) (`9k82-ys7w`, 11 cols), HHS Accelerator Past Procurements (`ws4c-4g69`), RFP Summary by Agency (`mfz4-pj9t`).
- **Awards & contracts (snapshots):** Discretionary Award Tracker (`ujre-m2tj`, 2021), MOCS 15 Largest Contracts, Largest Requirements Contracts, Local Law 76 COVID-19 Contracts (`5w2t-dbac`, 19 cols, 2022), Palantir Contract List (2011–2017).
- **Procurement Indicators exhibits (annual, mostly 2014–2021):** cycle times, change orders, small purchases, P-Card, procurement by industry/size/method, M/WBE waivers, prompt-payment rates, PLA/apprenticeship, CBO expense, worker co-op, environmentally preferable purchasing.
- **Franchises & concessions:** FCRC Annual Concession Plan / Franchises / Report.
- **Plans (links/files, no columns):** Local Law 63 / Local Law 1 plans, Human Services plans, Fiscal 2013 Appendices.

## What is missing

- **Live solicitations (RFx)** — 12,772 rows on PASSPort Public, none on Open Data.
- **The PASSPort vendor roster** — 37,813 rows with status (e.g. `Filed`), certification and business category on PASSPort Public; Open Data has only a 2020 commodity list.
- **Contracts and their lifecycle status** — 64,369 rows on PASSPort Public; spend lives in Checkbook NYC (Comptroller), not here.
- **Any write**: vendor enrollment and bid/proposal submission happen only inside the PASSPort (Ivalua) application.
