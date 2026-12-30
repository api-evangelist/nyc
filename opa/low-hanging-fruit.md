# Low-Hanging Fruit Index — NYC Office of Payroll Administration (FISA-OPA)

**Agency:** NYC Office of Payroll Administration, which signs its pages FISA-OPA. Its About page says it manages payroll check, pension check and direct deposit distributions to City employees, retirees and vendors; funds and reconciles payrolls; reports wages and tax information; analyzes labor agreements for pay and leave impact; administers commuter benefits; and handles union dues and voluntary political contributions.
**Assessed:** 2026-12-30
**Method:** Outside-in crawl (browser UA, paced). I fetched `nyc.gov/site/opa` (home plus 20 subpages, all 200); `nyc.gov/site/fisa/index.page` returns **404**. I HEAD-checked all 23 PDF links on those pages (22 returned 200, 1 returned 404). I fingerprinted NYCAPS ESS, the Payee Information Portal and the DOE payroll portal from headers and page titles (not logged in, nothing submitted). I checked the Open Data label through the Socrata Discovery API agency facet and searched the catalog for "payroll". I measured both datasets with aggregate SoQL only (counts, sums, null counts, distinct counts) and pulled no name-level rows.

Companion artifacts: [tech-stack.md](tech-stack.md), [apis-observed.md](apis-observed.md), [crosswalk.md](crosswalk.md), [opendata-opa.md](opendata-opa.md).

## Headline findings

1. **Two OPA datasets.** The agency facet lists "Office of Payroll Administration (OPA)" with **2** assets: `k397-673e` Citywide Payroll Data (Fiscal Year) and `8k4x-9mp5` Citywide Auto Fringe Benefits.
2. **Payroll is huge and current.** `k397-673e` has 7,337,410 rows, FY2014-FY2026 (509,525 rows in FY2014, a high of 613,008 in FY2022, 561,580 in FY2026). It was updated 2026-10-29 ("Annually", Automation: No) and has 1,095,378 views.
3. **FY2026 lost its agency names.** All 561,580 FY2026 rows have a blank `agency_name`; FY2025 has none blank. `payroll_number` is present on every FY2026 row.
4. **The agency code has its own gap.** `payroll_number` is blank on every FY2015, FY2016 and FY2017 row and on 60,477 FY2014 rows. Payroll 858 is "DEPT OF INFO TECH & TELECOMM" through FY2022 and "TECHNOLOGY & INNOVATION" from FY2023; 866 is "CONSUMER AFFAIRS" through FY2021 and "CONSUMER AND WORKER PROTECTION" from FY2022.
5. **Other quality issues.** `work_location_borough` mixes cases (MANHATTAN 4,899,286 rows, Manhattan 1,622), uses RICHMOND for Staten Island, and includes OTHER (122,797) and upstate counties; it is blank on 506,236 rows, 506,196 of them in FY2014. `title_description` is blank on 260 rows. `regular_gross_paid` is negative on 16,629 rows. `agency_start_date` runs from 1901-01-01 to 9999-12-31, with 525 rows after 2026-12-30.
6. **Names and redaction.** The table carries last, first and middle names. Its description says NYPD and District Attorney data are redacted under FOIL and that "some of these redactions will appear as XXX in the name columns". `last_name = 'XXX'` on 126 rows across six fiscal years. Police Department rows themselves are present (55,424 in FY2025). I did not look further at name columns.
7. **No aggregates are published.** Agency, title or borough totals have to be computed from the named table.
8. **Auto fringe.** `8k4x-9mp5` has 29,573 rows for calendar 2014-2025 (2025: 1,939 rows, $1,937,207.23). The full name is in `first_name` on every row and `last_name` is empty. It says "Historical data" but was updated 2026-04-17.
9. **Services.** NYCAPS ESS (Oracle PeopleSoft) holds W-2s, direct deposit and commuter enrollment. The W-2 page says 2025 tax forms are available in ESS until October 30, 2026. The home page displays "There was an error - check the logs for details" in its vendor block.

> **Reframe:** HPD = *expose*; MOFP = *complete*; CEC = *tabulate*; MOIA = *publish*; CWI = *revive*; HRO = *closeout*. **OPA = aggregate.** OPA already publishes every employee's annual pay. What is missing is the layer above it: totals by agency, title and year. That layer would answer most questions with no names in it.

## The fruit

| # | Name | Entity | Where the data lives | Open Data twin |
|---|---|---|---|---|
| 1 | Citywide Payroll Data | `PayrollRecord` | SODA | ✅ `k397-673e` (named; bound name-free) |
| 2 | Agency payroll totals | `AgencyPayrollSummary` | — | 🟡 computable from `k397-673e` |
| 3 | Title pay distributions | `TitlePaySummary` | — | 🟡 computable; DCAS `nzjr-3966` for ranges |
| 4 | Auto fringe benefits | `AutoFringeBenefit` | SODA | ✅ `8k4x-9mp5` (named; bound name-free) |
| 5 | Holiday and pay calendars | `PayCalendar` | 6 PDFs | — |
| 6 | Forms | `OpaForm` | PDFs (1 of 23 links 404) | — |
| 7 | Training calendar | `TrainingClass` | PDFs | — |
| 8 | Pay Rate Calculator | — | client-side JavaScript | — |
| 9 | W-2 duplicate | **`W2DuplicateRequest`** | NYCAPS ESS (PeopleSoft) + PDF | ❌ write |
| 10 | Direct deposit | **`DirectDepositEnrollment`** | NYCAPS ESS + F240-009 PDF | ❌ write |
| 11 | Records requests | **`RecordsRequest`** | notarized letter + PDF | ❌ net-new |
| 12 | Payee Information Portal | — | Pi portal | — |
| 13 | Commuter benefits | — | Edenred vendor site | — |

## Prioritized fruit

1. **Fix FY2026 agency names** in `k397-673e` and backfill `payroll_number` for FY2014-FY2017, so one column keys the agency across all years.
2. **Publish aggregates:** an agency × fiscal-year table (rows, regular gross, OT hours and dollars, other pay) and a title × agency × year table with small cells suppressed.
3. **Tidy the payroll table:** normalize borough casing, publish title codes so payroll joins DCAS's `nzjr-3966`, and flag the FY2023 OT-hours break as a column, not only in prose.
4. **Fix the auto fringe columns:** put the name where the dictionary says it is (or drop it), and correct the "Historical data" label.
5. **Publish calendars as data** (pay dates, holidays, leave processing) and repair the 404 form link.
6. **Put an API in front of ESS** for W-2 duplicates and direct deposit, and accept records requests as structured submissions.
