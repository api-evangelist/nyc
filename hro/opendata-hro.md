# NYC Open Data — Mayor's Office of Housing Recovery Operations (HRO) Datasets

This file covers every NYC Open Data asset whose **Dataset-Information_Agency = "Mayor's Office of Housing Recovery Operations (HRO)"**. I verified the label through the Socrata Discovery API domain facets on 2026-12-30: it holds exactly **1** asset. Free-text searches for build it back, sandy, housing recovery, cdbg, disaster recovery, resiliency and hurricane returned no other HRO asset. They did return the CDBG-DR tables, which belong to **OMB**. Staleness is measured against 2026-12-30. Machine-readable: [opendata-hro.json](opendata-hro.json).

The pattern is **finished**. The dataset is accurate and complete for a program that has ended, but its metadata still describes it as a monthly update.

| Views | Downloads | ID | Name | Rows | Data updated | Days stale | Stated frequency | Automated |
|--:|--:|---|---|--:|---|--:|---|---|
| 2,427 | 2,430 | `ru7m-mpyz` | Sandy Funding Tracker - Program Milestones | 408 | 2022-10-14 | 1,538 | Historical data | No |

## Sandy Funding Tracker - Program Milestones: `ru7m-mpyz`

Description: "Monthly update of key program milestones".

- Made public 2017-12-01; last updated 2022-10-14.
- 408 rows, one per `(geo_type, geo_value)` (408 distinct); no single-column ID; **no nulls in any column**.
- `geo_type`: Neighborhood 134, Zip Code 100, City Assembly District 52, City Council District 41, City Community District 41 (as borough digit + district, 101-503), State Senate District 22, Congressional District 13, Borough 5.
- Borough rows: Brooklyn 2,669, Bronx 58, Manhattan 13, Queens 3,597, Staten Island 1,982 homeowners served (8,319 total). Also 6,837 checks issued, $135,177,755.32 reimbursed and 5,244 construction applicants, all started and all completed. The ZIP rows sum to the same 8,319 homeowners and $135,177,755.32.
- `total_population` equals `homeowners_served` on all 408 rows. `total_const` equals `tot_ctm_const_apps`, `const_starts` and `const_comp` on all rows.
- `ctm_const_starts` and `cm_const_comp` are strings: `100%` on 366 rows, `N/A` on the 42 rows with zero construction applicants.
- Smallest geography: 1 homeowner. These are published aggregates.
- HRO's 2026 10-Year Report gives the same 8,319 and borough split, and the same $135,177,755 in reimbursements (to 6,138 homeowners).

## Related datasets other owners publish

| ID | Name | Owner | Rows | Data updated | Notes |
|---|---|---|--:|---|---|
| `js7p-g9f6` | CDBG-DR Program Categories | OMB | 210 | 2026-10-13 | 21 programs × 10 publications (2020-12-31 to 2026-10-01). Allocations $4,213,876,000 in each. 2026-10-01: spending $4,161,506,235, federal reimbursement $4,048,774,041. 23 raw program names (spacing drift). `fisc_yr` 2026 on six publications from 2025-08-01 to 2026-10-01. **Bound.** |
| `38pn-tyf4` | CDBG-DR Reimbursements Over Time | OMB | 274 | 2026-10-13 | 6 publications (2025-09-11 to 2026-10-01); 2026-10-01 covers 2013 Q3-2026 Q3 and sums to $4,048,774,040.71. For 2026-04-01 it sums to $4,044,057,410.85 vs $4,044,337,355 in `js7p-g9f6`. Source switched to HUD DRGR in September 2025. **Bound.** |
| `h5f7-3btz` | Hurricane Sandy Expense and Capital Estimate by Agency | OMB | 23 | 2021-05-04 | 13 agencies (2020-04-16), 10 (2021-04-30); totals $9,952,456,908 and $10,665,866,427. Says "reviewed and updated quarterly". **Bound.** |
| `5xsi-dfpx` | Sandy Inundation Zone | SBS | 492 | 2015-11-09 | Field-verified surge extent; every attribute constant; `id` = 0 on all rows. **Bound.** |
| `fpuh-f5mr`, `k6b6-sdbz`, `pc3j-jk2d`, `it7p-hbtd` | NYC Recovery & Resiliency Projects maps / ORR layers | MOCEJ | — | 2017-11-21 | Former Office of Recovery and Resiliency project layers. Related; not bound. |
| `veqt-eu3t` | Hazard Mitigation Plan - Mitigation Actions Database | NYCEM | 988 | 2025-10-28 | Includes contact name and email columns; related, not bound. See [`../nycem/`](../nycem/). |
| — | Hurricane Ida CDBG-DR | — | — | — | **None found.** The $310,817,000 Ida grant has no Open Data table. |
