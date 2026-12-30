# Low-Hanging Fruit Index — NYC Mayor's Office of Housing Recovery Operations (HRO) / CDBG-DR

**Agency:** NYC Mayor's Office of Housing Recovery Operations (HRO): created by Executive Order 175 of 2012 (amended by Executive Order 459 of 2013) to help Sandy-affected homeowners, landlords and tenants. It ran Rapid Repairs and Build It Back. Executive Order 87 of 2021 expanded its mission to housing recovery after any major disaster. Dates are from HRO's own About page. The CDBG-DR grants Build It Back ran on are managed by the Mayor's Office of Management and Budget (OMB) at nyc.gov/site/cdbgdr.
**Assessed:** 2026-12-30
**Method:** Outside-in crawl (browser UA, paced). I fetched `nyc.gov/site/housingrecovery` (home plus 13 subpages, all 200) and `nyc.gov/site/cdbgdr` (home plus 17 subpages, all 200). `nyc.gov/site/builditback/index.page` returns **404**. I parsed `/assets/cdbgdr/js/agencies/documents.js` (87 records, 203 distinct links; a 30-link random sample all returned 200) and HEAD-checked all 15 PDFs linked from HRO pages (all 200). I downloaded and parsed the Build It Back 10-Year Report and the Sandy QPR for Q3 2026. I fingerprinted `backhome.nyc.gov` and `reportdamage.nyc.gov` from headers and markup. I checked the Open Data label through the Socrata Discovery API agency facet and searched the catalog for related feeds, then pulled metadata, counts and all rows of every bound dataset. Nothing was submitted.

Companion artifacts: [tech-stack.md](tech-stack.md), [apis-observed.md](apis-observed.md), [crosswalk.md](crosswalk.md), [opendata-hro.md](opendata-hro.md).

## Headline findings

1. **One HRO dataset, frozen.** The agency facet lists "Mayor's Office of Housing Recovery Operations (HRO)" with **1** asset: `ru7m-mpyz`, Sandy Funding Tracker - Program Milestones. It has 408 rows, was made public 2017-12-01 and was last updated **2022-10-14** (1,538 days). Its update frequency says "Historical data" and its description says "Monthly update of key program milestones". It has 2,427 views and 2,430 downloads.
2. **The table is clean and final.** It has no nulls. `(geo_type, geo_value)` is unique in all 408 rows. Borough rows sum to **8,319** homeowners, 6,837 reimbursement checks, **$135,177,755.32** and 5,244 construction applicants, all started and completed. Those are the 10-Year Report's figures. `total_population` equals `homeowners_served` on every row. The percent columns are strings (`100%` on 366 rows, `N/A` on 42).
3. **The money is OMB's and current.** `js7p-g9f6` has 21 programs × 10 publications (2020-12-31 to 2026-10-01). Allocations total $4,213,876,000 in every publication. Housing is $2,997,832,882.28, and Build It Back's four programs are $2,680,832,882.28 of that. `38pn-tyf4` holds 274 quarterly reimbursement rows across 6 publications. Its 2026-10-01 total of $4,048,774,040.71 equals `js7p-g9f6`'s federal reimbursement for the same date. For 2026-04-01 the two differ ($4,044,057,410.85 vs $4,044,337,355).
4. **Small quality issues in OMB's tables.** Two Rebuild by Design program names carry a double space in some publications (23 raw names for 21 programs). `fisc_yr` reads 2026 for all six publications from 2025-08-01 to 2026-10-01. `h5f7-3btz` (Sandy costs by agency) says "reviewed and updated quarterly" and was last updated 2021-05-04.
5. **The document list is a JavaScript array.** `documents.js` holds 87 records: 56 QPR entries (2013-2026) and 31 Action Plan amendments. The newest is Amendment 27 (Non-Substantial) - Program Reallocations. Its header row orders the date columns Approved, Submitted, Acknowledged, while `quarterly-filter.js` treats column 6 as acknowledged and column 7 as submitted (read from the code; we did not check how the page displays it). QPRs are HUD DRGR exports: the Q3 2026 Sandy QPR is 47 pages and shows $4,049,104,384.36 in program funds drawn down and a contract end date of 09/29/2029.
6. **Ida is PDF-only.** HUD awarded the City $310,817,000 for Hurricane Ida. The grant has 12 QPR PDFs (Q4 2023 to Q3 2026) and an Action Plan whose Substantial Amendment 6 was open for comment from 2026-09-15 to 2026-10-16. No Open Data table covers it.
7. **The live services are Dynamics portals.** `backhome.nyc.gov` (Back Home Unit intake for tenants displaced by fire or vacate order) and `reportdamage.nyc.gov` (with NYC Emergency Management) both set `Dynamics365PortalAnalytics` and ASP.NET/ARR-affinity cookies and serve Power Pages markup.

> **Reframe:** HPD = *expose*; MOFP = *complete*; CEC = *tabulate*; MOIA = *publish*; CWI = *revive*. **HRO = closeout.** The housing program is done and its data stopped. That is fine if it is labelled as final. The grant behind it is open until 2029, and a second grant (Ida) is being spent with no dataset. Closeout means marking the Build It Back table final, keeping OMB's tables going through 2029, and publishing Ida the way Sandy is published.

## The fruit

| # | Name | Entity | Where the data lives | Open Data twin |
|---|---|---|---|---|
| 1 | Build It Back milestones | `BuildItBackMilestone` | SODA | ✅ `ru7m-mpyz` (final, 2022) |
| 2 | 10-Year Report | `HroReport` | PDF | 🟡 matches `ru7m-mpyz` |
| 3 | Sandy CDBG-DR program allocations | `CdbgDrProgramAllocation` | SODA | ✅ `js7p-g9f6` (OMB) |
| 4 | Sandy CDBG-DR reimbursements | `CdbgDrReimbursement` | SODA | ✅ `38pn-tyf4` (OMB) |
| 5 | Sandy costs by agency | `SandyAgencyCost` | SODA | 🟡 `h5f7-3btz` (OMB, 2021) |
| 6 | Sandy inundation zone | `SandyInundationArea` | SODA | ✅ `5xsi-dfpx` (SBS, 2015) |
| 7 | Sandy Action Plan amendments | `CdbgDrDocument` | documents.js + PDF | — |
| 8 | Sandy and NDR QPRs | `CdbgDrDocument` | documents.js + PDF | — |
| 9 | Ida QPRs | `CdbgDrDocument` | PDF | — |
| 10 | Ida Action Plan and programs | `IdaProgramBudget` | HTML + PDF | — |
| 11 | HRO progress reports 2013-2017, attrition study | `HroReport` | PDF | — |
| 12 | Back Home Tenant Resource Guide | `HroReport` | PDF (English, Spanish) | — |
| 13 | Report Damage Portal | **`DamageReport`** | Dynamics 365 portal | ❌ write |
| 14 | Back Home Portal | **`BackHomeIntake`** | Dynamics 365 portal | ❌ write |
| 15 | Action Plan comments | **`ActionPlanComment`** | email / mail / voicemail | ❌ net-new |
| 16 | Resilient Acquisitions (Jewel Streets) | — | HTML + ArcGIS (MOCEJ-led) | — |

## Prioritized fruit

1. **Mark `ru7m-mpyz` final** in its description (not "Monthly update"), add the 10-Year Report's elevation, rebuild, repair and acquisition counts, and convert the percent strings to numbers.
2. **Publish Ida like Sandy:** an Ida program-categories table and an Ida reimbursements table, from the same DRGR source OMB already uses for Sandy.
3. **Publish `documents.js` as data:** the 87 records are already structured. A JSON file or an Open Data table would make Action Plan amendments and QPRs searchable without a browser.
4. **Reconcile and tidy OMB's tables:** normalize program names, fix `fisc_yr`, explain the 2026-04-01 difference, and refresh or retire `h5f7-3btz`.
5. **Put an API in front of the two Dynamics portals** so damage reports and Back Home intakes can come from 311, partners and agents, with status back to the resident.
