# NYC Open Data — Community Boards Datasets

There is **no** NYC Open Data agency label for any community board. Every asset about the 59 boards is published by **another office**: the Mayor's Community Affairs Unit (CAU), OMB, DCP, the Borough Presidents, the Council. Found with the Socrata Discovery API (queries: `community board`, `community boards`, `community district`, `budget request`, `ULURP`) on 2026-12-18. The **19** assets below are the board-relevant ones, sorted by lifetime page views. Row counts come from SODA `count(*)` calls. "Updated" is the catalog `updatedAt` metadata date. Machine-readable version: [opendata-communityboards.json](opendata-communityboards.json).

The corpus has a clear shape. The **budget conversation** is open and deep: OMB's Register of Community Board Budget Requests (`vn4m-mk4t`) holds **95,389** rows across **26** publications. **Geography** is open and current (DCP boundaries, refreshed quarterly). The **directory** is a single CAU table of **59** rows (`ruf7-3wgc`). **People** data is split by borough and mostly stale. **Meetings, the boards' ULURP votes, and membership applications have no dataset at all.** See [crosswalk.md](crosswalk.md).

| Views | Type | ID | Name | Publisher | Cols | Freq | Updated |
|--:|---|---|---|---|--:|---|---|
| 69,559 | dataset | `xi7c-iiu2` | New York City Population By Community Districts | Department of City Planning (DCP) | 8 | Historical data | 2024-11-12 |
| 17,605 | dataset | `wwhr-5ven` | Participatory Budgeting Projects | City Council (NYCC) | 20 | As needed | 2020-02-08 |
| 14,107 | dataset | `ruf7-3wgc` | NYC Community Boards | Mayor's Community Affairs Unit (CAU) | 30 | As needed | 2025-12-26 |
| 12,716 | dataset | `hgx4-8ukb` | Zoning Application Portal (ZAP) - Project Data | Department of City Planning (DCP) | 35 | Monthly | 2026-11-05 |
| 9,824 | dataset | `5crt-au7u` | Community Districts | Department of City Planning (DCP) | 4 | Quarterly | 2026-11-02 |
| 8,334 | map | `mzpm-a6vd` | Community Districts (Water Areas Included) | Department of City Planning (DCP) | 0 | Quarterly | 2026-11-02 |
| 6,470 | dataset | `vn4m-mk4t` | Register of Community Board Budget Requests | Mayor's Office of Management & Budget (OMB) | 26 | Other | 2026-07-08 |
| 6,422 | dataset | `xn3r-zk6y` | 2020 Community District Tabulation Areas (CDTAs) | Department of City Planning (DCP) | 9 | Quarterly | 2026-11-02 |
| 6,286 | dataset | `dbdt-5s7j` | Housing Database by Community District | Department of City Planning (DCP) | 28 | Every 6 months | 2026-09-30 |
| 5,314 | dataset | `dy27-rrad` | Community Board Contact List | Brooklyn Borough President (BPBK) | 16 | Annually | 2019-12-02 |
| 3,436 | map | `xrfd-bjik` | 2020 Community District Tabulation Areas (CDTAs) - Mapped | Department of City Planning (DCP) | 0 | Quarterly | 2026-11-02 |
| 3,374 | dataset | `3gkd-ddzn` | Community Board Leadership | Manhattan Borough President (MBPO) | 26 | Annually | 2018-09-10 |
| 2,613 | dataset | `4j6i-9rmr` | Uniform Land Use Review Procedure (ULURP) Recommendations | Brooklyn Borough President (BPBK) | 6 | Annually | 2021-06-29 |
| 2,086 | dataset | `f9xn-fiww` | Community Boards Geographic Report | Mayor's Office of Management & Budget (OMB) | 15 | Other | 2026-07-08 |
| 1,842 | dataset | `rps4-dwwk` | Queens Community Board Members | Queens Borough President (QBP) | 4 | Annually | 2019-01-08 |
| 1,827 | dataset | `wbau-xy7g` | Bronx Community Boards | Bronx Borough President (BPBX) | 7 | Annually | 2024-12-10 |
| 1,798 | dataset | `6ak9-vek3` | Community Districts (Water areas included) | Department of City Planning (DCP) | 4 | Quarterly | 2026-11-02 |
| 1,763 | dataset | `8z5h-tzdr` | Queens Community Board District Managers and Chairs | Queens Borough President (QBP) | 20 | Annually | 2019-01-08 |
| 1,675 | dataset | `gt5i-dmde` | ULURP Recommendations | Manhattan Borough President (MBPO) | 4 | Annually | 2019-02-12 |

## Notes

- `vn4m-mk4t` has a `publication` value of **20270217**, a future date, as observed on 2026-12-18. The other 25 publications run from 20180426 to 20260630.
- `5crt-au7u` has **71** features for **59** boards because the boundary file includes joint-interest areas such as parks and airports. The codes above 18 are 164, 226, 227, 228, 355, 356, 480, 481, 482, 483, 484, 595.
- No Staten Island member or leadership roster was found.
- Related, but not board data: the 311 Service Requests dataset tags every complaint with its community board. It is left out here; see [../nyc311/](../nyc311/).
