# Crosswalk — Website/System Fruit ↔ APIs ↔ NYC Open Data (OMB)

Maps the fruit on **nyc.gov/content/omb** and its downloads to (a) existing APIs (Socrata SODA; the NYC.gov Content API) and (b) the **79 OMB datasets**. Built 2026-12-18 from [fruit.json](fruit.json) × [opendata-omb.json](opendata-omb.json).

## The reframe

- **Comptroller** ([../comptroller.nyc.gov/](../comptroller.nyc.gov/)): the *actuals* — spending, contracts, audits (Checkbook NYC).
- **IBO** ([../ibo/](../ibo/)): the independent re-analysis — **formalize** its content API + tables.
- **OMB:** the *plan of record* — abundant data, but delivered as PDFs plus manually loaded, release-stamped tables → **structure** it into resources keyed on fiscal year × budget condition × agency × unit of appropriation.

Coverage: ✅ open twin · 🟡 partial · ❌ gap.

## Entity crosswalk

| Entity | Website / System | API today | Open Data | Cov. |
|---|---|---|---|---|
| `BudgetPublication` | Publications pages (FY 2015–2027) | Content API (HTML blob) | — | ❌ no structured record |
| `ExpenseBudgetLine` | Expense Budget PDFs | SODA | `mwzb-yiwb` (26c), `39g5-gbp3` (31c), `gzfs-3h4m`, `f9xn-fiww`, `iw4r-p85g`, `fdgu-y9iy`, `77zj-y2i9` | ✅ snapshot |
| `FinancialPlanLine` | Financial Plan PDFs/XLSX | SODA | `sqmu-2ixd` (11c, thousands), `x5tk-fa54`, `e4p3-6ecr`, `e64w-ctmw`, `d33y-i2m7`, FPS ×6 | ✅ snapshot, one table per release |
| `RevenueBudgetLine` | Revenue PDFs + tax methodology PDF | SODA | `ugzk-a6x4` (23c), `vf4p-p8ui`, `qbvv-9nzz`, `j3uq-sh95`, `5mdy-gux8` | ✅ |
| `CapitalBudgetLine` | Capital Commitment Plan (4 PDF vols + XLSX) | SODA | `46m8-77gv`, `2cmn-uidm`, `4utb-pisg`, `b37a-3faw`, `8u85-k342` | 🟡 tables open, narrative PDF |
| `CommunityBoardBudgetRequest` (read) | Budget FAQ | SODA | `vn4m-mk4t` (26c, BBL/BIN + geography) | ✅ |
| `CommunityBoardBudgetRequest` (write) | — | **none** | — | ❌ **net-new** |

## Fruit → Open Data

| Fruit | Open Data match | Verdict |
|---|---|---|
| Budget Publications | none (Content API + PDFs) | ❌ structure as `BudgetPublication` linking PDFs and dataset ids |
| Expense Budget | `mwzb-yiwb` | ✅ wrap; resolve condition |
| Expense Financial Plan | `sqmu-2ixd`, `x5tk-fa54`, `e4p3-6ecr` | ✅ merge into one resource with `condition` |
| Revenue | `ugzk-a6x4`, `vf4p-p8ui`, `qbvv-9nzz` | ✅ |
| Capital | `46m8-77gv`, `2cmn-uidm` | 🟡 |
| CB Budget Request register | `vn4m-mk4t` | ✅ |
| Submit CB Budget Request | — | ❌ net-new |
| FPS (monthly) | `4ubz-8kkx`, `g2t5-u7v8`, `fpfg-qx2w`, `nhtw-fjuj`, `hjjq-k984`, `4xfc-mzbg` | ✅ only Monthly tables |
| Headcount | `2t2c-qih9`, `84ax-hg3y`, `d33y-i2m7`, `dcjb-es8v`, `f4wx-5ve6` | ✅ |
| Debt | `hdie-5bdv`, `4yay-s2us`, `bd8j-m46a`, `n5n4-5k5r`, `7c9t-ckpj`, `rsnp-rdyf`, `y4pq-zdn5` | ✅ |
| Climate Budgeting | 12 tables (e.g. `c99a-c5ux`) | ✅ |

## Boundary notes

- Spending **actuals** and contracts → Comptroller/Checkbook NYC, not OMB. OMB's `7yay-m4ae` Expense Actuals stopped updating 2017-12-01.
- **Historical** COVID-19 and Hurricane Sandy tables (`thut-5mdg`, `buv4-at34`, `7tpn-47kj`, `h5f7-3btz`) are archive, not fruit.
