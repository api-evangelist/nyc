# NYC Open Data — Office of Labor Relations (OLR) Datasets

This file covers every NYC Open Data asset whose **Dataset-Information_Agency = "Office of Labor Relations (OLR)"**. I verified the label through the Socrata Discovery API domain facets on 2026-12-30: it holds exactly **1** asset. Free-text searches for "collective bargaining", "bargaining unit", "union", "health benefits", "deferred compensation" and "employee benefits" returned no other OLR asset; "union" and "bargaining unit" surfaced DCAS's Civil Service Titles. Staleness is measured against 2026-12-30. Machine-readable: [opendata-olr.json](opendata-olr.json).

| Views | Downloads | ID | Name | Rows | Data updated | Days stale | Stated frequency | Automated |
|--:|--:|---|---|--:|---|--:|---|---|
| 2,749 | 935 | `w65z-zif5` | NYC Deferred Compensation Plan - Summary of Administrative Revenues and Expenses | 40 | 2025-04-30 | 609 | Annually | No |

## DCP Summary of Administrative Revenues and Expenses: `w65z-zif5`

- Made public 5/23/2025 (metadata); the description points to the DCP Annual Comprehensive Financial Audit on the DCP forms page.
- Columns: year, plan, revenues_1, salaries, communication_expenses, advisory_and_auditing_fees, rent_reimbursement_to_the, administrative_support, recordkeeping_loan_fees_2, custodian_fees, total_expenses (all in thousands of dollars).
- 4 plans × 10 years (2014-2023); year+plan distinct on all 40 rows. No 2024 row.
- Null counts: year, plan, revenues_1, recordkeeping_loan_fees_2, total_expenses 0; the other six columns 10 each (every 401(a) row).
- `total_expenses > revenues_1` on 17 rows.

| Year | Revenues ($k, all plans) | Expenses ($k, all plans) |
|--:|--:|--:|
| 2014 | 15,045 | 14,660 |
| 2015 | 15,582 | 15,202 |
| 2016 | 16,118 | 15,710 |
| 2017 | 17,727 | 16,066 |
| 2018 | 19,537 | 18,039 |
| 2019 | 20,183 | 19,178 |
| 2020 | 24,024 | 20,993 |
| 2021 | 21,945 | 20,484 |
| 2022 | 22,387 | 21,523 |
| 2023 | 27,492 | 22,286 |

## Related assets (not OLR's)

| ID | Name | Owner | Rows | Updated | Use here |
|---|---|---|--:|---|---|
| `nzjr-3966` | NYC Civil Service Titles | DCAS | 3,399 | 2026-12-02 | Bound as `listRepresentedTitles` (`barg_unit != 'N/U'`: 1,626 rows, 131 union codes, 43 units). 268,316 views. |
| `k397-673e` | Citywide Payroll Data (Fiscal Year) | OPA | (see ../opa/) | | Person-level, named; no union column. Not bound here. |

## What is not on Open Data

Collective bargaining agreements, prevailing-rate determinations, bargaining-unit rosters, health plans and premiums, Mayoral Personnel Orders, DCP fees: none found in the catalog searches above.
