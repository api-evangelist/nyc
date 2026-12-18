# NYC Open Data — OMB Datasets

All NYC Open Data assets whose **Dataset-Information_Agency = "Mayor's Office of Management & Budget (OMB)"** (verified via the Socrata Discovery API, 2026-12-18). **79** OMB-labeled assets, all of type `dataset`, sorted by lifetime page views. Machine-readable, with full column lists: [opendata-omb.json](opendata-omb.json).

The shape of the corpus is the story. OMB is one of the **largest publishers** on NYC Open Data, and the bulk budget is genuinely there: the **Expense Budget** (`mwzb-yiwb`, 40,362 views — the most-viewed OMB asset), **Capital Budget** (`46m8-77gv`), **Revenue Budget & Financial Plan** (`ugzk-a6x4`, `vf4p-p8ui`), the **Expense Financial Plan** by release (`x5tk-fa54` Exec, `e4p3-6ecr` Adpt/Prel, `sqmu-2ixd` Qtr1), **Capital Commitment Plan** (`2cmn-uidm`), staffing/headcount, debt, the monthly **Financial Plan Statements** (FPS) series, the NYC **Climate Budgeting** suite, and the **Register of Community Board Budget Requests** (`vn4m-mk4t`).

But it is **publication-shaped, not resource-shaped**:

- **Not automated.** None of the 79 assets reports automated updates; the dominant cadences are `Other` (29) and `Annually` (28) — snapshots loaded per budget release, with a handful `Monthly` (the 6 FPS tables, refreshed 2026-12-10) and `Quarterly` (CDBG-DR).
- **Wide, release-stamped tables.** Rows carry a `Publication Date` and a budget condition (Adopted / Financial Plan / Current Modified) as *columns*, so "the budget for agency X right now" is a query you have to know how to write.
- **The narrative lives in PDFs.** The Financial Plan, Message, Budget Function Analysis, Capital Commitment Plan volumes and FPS reports are PDFs on `nyc.gov/assets/omb/downloads/` — no dataset carries the *explanations*. See [crosswalk.md](crosswalk.md).

## OMB-owned assets (79)

| Views | ID | Name | Cols | Freq | Data updated |
|--:|---|---|--:|---|---|
| 40,362 | `mwzb-yiwb` | Expense Budget | 26 | Other | 2026-07-08 |
| 12,001 | `46m8-77gv` | Capital Budget | 11 | Other | 2026-07-13 |
| 10,473 | `thut-5mdg` | COVID-19 Expenditures Report (Historical) | 20 | Historical data | 2024-03-14 |
| 9,453 | `5hjv-bjbv` | New York City Seasonally Adjusted Employment | 7 | As needed | 2026-12-18 |
| 9,259 | `gzfs-3h4m` | Agency Spending by Budget Function | 15 | Other | 2026-07-08 |
| 8,639 | `ugzk-a6x4` | Revenue Budget & Financial Plan -- Exec\Adpt\Prel | 23 | Other | 2026-07-08 |
| 8,581 | `2cmn-uidm` | Capital Commitment Plan | 13 | Other | 2026-09-28 |
| 8,400 | `2t2c-qih9` | Full-Time And Full-Time Equivalent Staffing Levels | 13 | Other | 2026-11-17 |
| 7,660 | `j3uq-sh95` | New York City Tax Revenue Actuals | 4 | Annually | 2026-05-19 |
| 7,136 | `39g5-gbp3` | Expense Budget Funding - All Source | 31 | Other | 2026-07-08 |
| 6,470 | `vn4m-mk4t` | Register of Community Board Budget Requests | 26 | Other | 2026-07-08 |
| 5,992 | `wa2y-rh4b` | Capital Project Detail Data - Dollars | 30 | Historical data | 2023-10-27 |
| 5,325 | `f4wx-5ve6` | Position Schedule | 12 | Other | 2026-05-19 |
| 5,176 | `dcjb-es8v` | Headcount Actuals By Funding Source | 6 | Annually | 2026-05-19 |
| 4,888 | `hdie-5bdv` | Debt Burden | 9 | Other | 2026-05-19 |
| 4,706 | `84ax-hg3y` | Full-Time and FTE Headcount including Covered Organizations | 8 | Other | 2026-05-15 |
| 4,517 | `wpnz-dpup` | Total City, Transit and Housing Police Force Headcount | 5 | As needed | 2021-10-22 |
| 4,206 | `5mdy-gux8` | New York City Personal Income Tax Collections By Component | 5 | Annually | 2026-05-19 |
| 4,011 | `nsk4-4pvs` | New York City Employment Forecast | 6 | Other | 2026-05-15 |
| 3,937 | `s7yh-frbm` | Capital Project Detail Data - Milestones | 12 | Historical data | 2023-10-27 |
| 3,772 | `c99a-c5ux` | NYC Climate Budgeting Report: Climate Alignment Assessment and Capital Climate Investments | 19 | Annually | 2026-08-11 |
| 3,490 | `e64w-ctmw` | Financial Plan Baseline & Initiatives By Funding | 18 | Other | 2026-11-17 |
| 3,408 | `buv4-at34` | COVID-19 Loan/Grant Report (Historical) | 12 | Historical data | 2020-10-25 |
| 3,138 | `iw4r-p85g` | Expense Budget-Debt Service Agency OTPS Detail | 12 | Other | 2026-07-08 |
| 3,108 | `b37a-3faw` | Ten-Year Capital Strategy | 17 | Every 2 years | 2025-05-06 |
| 3,053 | `qbvv-9nzz` | Revenue Actuals | 6 | Annually | 2026-05-18 |
| 3,041 | `4yay-s2us` | Debt Service Major Indicators | 10 | Other | 2026-05-19 |
| 2,735 | `4ubz-8kkx` | Financial Plan Statements - Cash Flow | 6 | Monthly | 2026-12-10 |
| 2,731 | `fdgu-y9iy` | Expense Budget--Miscellaneous Expense by Category | 10 | Other | 2026-07-08 |
| 2,695 | `vf4p-p8ui` | Revenue Budget & Financial Plan--Qtr1 | 23 | Annually | 2026-11-17 |
| 2,684 | `g2t5-u7v8` | Financial Plan Statements - Revenue | 7 | Monthly | 2026-12-10 |
| 2,641 | `xatq-cxeq` | New York City Forecasts of Selected Economic Indicators | 6 | Other | 2026-05-15 |
| 2,621 | `wusu-mzmq` | CUNY Community College Expenditures By Source | 5 | Annually | 2026-05-15 |
| 2,580 | `x5tk-fa54` | Expense Financial Plan - Exec | 15 | Annually | 2026-05-15 |
| 2,579 | `m46f-nmju` | DOE Funding Sources | 5 | Annually | 2026-05-15 |
| 2,524 | `d33y-i2m7` | Financial Plan Headcount Baseline & Initiatives By Funding | 19 | Other | 2026-11-17 |
| 2,519 | `7yay-m4ae` | Expense Actuals | 7 | As needed | 2017-12-01 |
| 2,447 | `e4p3-6ecr` | Expense Financial Plan - Adpt\Prel | 12 | Other | 2026-07-08 |
| 2,343 | `h59m-jnyu` | Contract Budget by Category | 6 | Annually | 2026-05-19 |
| 2,243 | `7tpn-47kj` | COVID-19 Revenue Report (Historical) | 5 | Historical data | 2023-11-09 |
| 2,228 | `nrik-v7ws` | Expense Actuals By Funding Source | 6 | Annually | 2026-05-19 |
| 2,218 | `d7pv-3qwq` | New York City Settlement Payments | 4 | Annually | 2026-05-19 |
| 2,086 | `f9xn-fiww` | Community Boards Geographic Report | 15 | Other | 2026-07-08 |
| 2,007 | `fpfg-qx2w` | Financial Plan Statements - Revenue and Obligation Forecast | 6 | Monthly | 2026-12-10 |
| 1,950 | `umve-k9rk` | NYC Climate Budgeting Report: Emission Factors | 7 | Annually | 2026-05-15 |
| 1,906 | `5bsb-haw5` | NYC Climate Budgeting Report: Climate Funding Expense Highlights | 6 | Annually | 2026-05-15 |
| 1,903 | `sqmu-2ixd` | Expense Financial Plan - Qtr1 | 11 | Annually | 2026-11-17 |
| 1,896 | `8u85-k342` | Capital Commitment Actuals | 6 | Annually | 2025-12-04 |
| 1,804 | `bd8j-m46a` | Debt Affordability Statement Schedules | 14 | Annually | 2026-05-15 |
| 1,738 | `u42g-qjaj` | Additional Costs Allocation | 9 | Annually | 2026-05-19 |
| 1,731 | `7c9t-ckpj` | NYW Bond Issuance | 9 | Other | 2026-05-19 |
| 1,683 | `95bz-ea2t` | New York City Pension Expenses | 4 | Other | 2026-05-15 |
| 1,648 | `7n9x-tbtd` | NYC Climate Budgeting Report: Resiliency Exposure Forecast - Coastal Flooding | 8 | Annually | 2026-05-19 |
| 1,585 | `4utb-pisg` | Capital Plan Funding Source | 10 | Other | 2026-11-17 |
| 1,568 | `nhtw-fjuj` | Financial Plan Statements - Personal Service Expenditures | 7 | Monthly | 2026-12-10 |
| 1,552 | `vck7-ujai` | State of Good Repair Needs | 14 | Annually | 2025-06-17 |
| 1,532 | `hjjq-k984` | Financial Plan Statements - Obligation | 7 | Monthly | 2026-12-10 |
| 1,513 | `yvbp-zcpt` | NYC Climate Budgeting Report: New Climate Investments And Reallocations In Executive Plan | 7 | Annually | 2026-05-15 |
| 1,503 | `4xfc-mzbg` | Financial Plan Statements - Capital Cashflow | 8 | Monthly | 2026-12-10 |
| 1,474 | `tyv9-j3ti` | Projected Citywide Energy Cost | 4 | Other | 2026-05-19 |
| 1,473 | `qhm5-h46t` | Where the Dollar Comes From and Goes To | 5 | Annually | 2026-05-19 |
| 1,464 | `n5n4-5k5r` | Debt Issuance by Issuer | 7 | Other | 2026-05-19 |
| 1,439 | `exez-mxv4` | Projection of Cash Source and Use | 5 | Other | 2026-11-17 |
| 1,434 | `3z69-v9cd` | NYC Climate Budgeting Report: Forecast of Emissions and PM 2.5 Reductions from City Actions | 10 | Annually | 2026-05-15 |
| 1,430 | `95zn-7w5f` | NYC Climate Budgeting Report: Resiliency Exposure Forecast - Outdoor Heat | 8 | As needed | 2025-05-20 |
| 1,376 | `rsnp-rdyf` | Quarterly Borrowing Schedule | 8 | Other | 2026-11-17 |
| 1,371 | `h5f7-3btz` | Hurricane Sandy Expense and Capital Estimate by Agency | 6 | As needed | 2021-05-04 |
| 1,295 | `js7p-g9f6` | CDBG-DR Program Categories | 7 | Quarterly | 2026-10-13 |
| 1,267 | `czei-7bxd` | NYC Climate Budgeting Report: Forecast of Citywide Emissions | 9 | Annually | 2026-05-15 |
| 1,262 | `77zj-y2i9` | Expense Budget--Debt Service Statement II | 10 | Other | 2026-07-08 |
| 1,173 | `v988-8fd7` | NYC Climate Budgeting Report: Forecasted Avoided Health Events | 5 | As needed | 2025-05-08 |
| 1,157 | `xdzg-dnpg` | Asset Management Executive Summary - Agency Assets by Project Type and Class | 6 | Annually | 2025-10-23 |
| 1,080 | `38pn-tyf4` | CDBG-DR Reimbursements Over Time | 4 | Quarterly | 2026-10-13 |
| 1,066 | `8sea-35e7` | Asset Management Executive Summary - State of Good Repair Needs (Expense) | 9 | Annually | 2025-10-23 |
| 1,041 | `dpq6-sy7w` | NYC Climate Budgeting Report: Resiliency Exposure Inventory | 7 | Annually | 2026-05-19 |
| 1,011 | `wcpw-9chs` | Asset Management Executive Summary - State of Good Repair Needs (Capital Eligible) | 8 | Annually | 2025-10-23 |
| 970 | `ic46-fvh8` | NYC Climate Budgeting Report: Avoided Health Events By NTA (Archived) | 4 | Historical data | 2024-06-06 |
| 935 | `y4pq-zdn5` | NYC Floating Rate Exposure | 4 | Other | 2026-05-19 |
| 686 | `mzcd-fznk` | NYC Climate Budgeting Report: Resiliency Exposure Forecast - Outdoor Heat - Tree Canopy | 5 | As needed | 2026-11-09 |

## Related assets owned elsewhere (not counted)

- **Checkbook NYC** spending/contracts and audits — the NYC Comptroller ([../comptroller.nyc.gov/](../comptroller.nyc.gov/)), the *actuals* side of the budget OMB plans.
- **IBO** fiscal series — the Independent Budget Office's re-analysis of the same budget ([../ibo/](../ibo/)).
