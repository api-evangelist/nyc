# APIs Observed While Crawling — NYC Mayor's Office of Housing Recovery Operations (HRO) / CDBG-DR

This file lists the backend and service APIs that HRO's and the CDBG-DR program's surfaces call or expose, as observed on 2026-12-30. **HRO's only API is one Open Data table, frozen in 2022. OMB keeps two Sandy CDBG-DR tables current. The Sandy document list is a JavaScript array.** No documented API was found for the two Dynamics portals. Machine-readable index: [fruit.json](fruit.json) `apis_observed`.

| API / endpoint | Type | Owner | Public? | Notes |
|---|---|---|---|---|
| **`data.cityofnewyork.us` (SODA): `ru7m-mpyz`** | Open Data API | HRO | **Yes, open** | Sandy Funding Tracker - Program Milestones: 408 rows, updated 2022-10-14, "Historical data". The only asset under the HRO label. |
| **`data.cityofnewyork.us/resource/js7p-g9f6.json`** | Open Data API | **OMB** | Yes | CDBG-DR Program Categories: 210 rows, 10 publications, updated 2026-10-13, quarterly. |
| **`data.cityofnewyork.us/resource/38pn-tyf4.json`** | Open Data API | **OMB** | Yes | CDBG-DR Reimbursements Over Time: 274 rows, 6 publications, updated 2026-10-13; DRGR-sourced since September 2025. |
| `data.cityofnewyork.us/resource/h5f7-3btz.json` | Open Data API | **OMB** | Yes | Hurricane Sandy Expense and Capital Estimate by Agency: 23 rows, updated 2021-05-04. |
| `data.cityofnewyork.us/resource/5xsi-dfpx.json` | Open Data API | **SBS** | Yes | Sandy Inundation Zone: 492 multipolygons, 2015. |
| **`www.nyc.gov/assets/cdbgdr/js/agencies/documents.js`** | JavaScript array | OMB | **Yes, undocumented** | `documents[documents.length]=[…]` rows: a header plus 87 records (type, grant, amendment type, year, title, three dates, title/URL pairs per language); 203 distinct file links. Read by `quarterly-filter.js` (20 results per page, year filter). |
| `www.nyc.gov/assets/cdbgdr/documents/QPR/*.pdf` | Static PDF | OMB (HUD DRGR export) | Yes | Sandy, NDR and Ida QPRs. |
| `www.nyc.gov/assets/housingrecovery/downloads/pdf/*` | Static PDF | HRO | Yes | 13 PDFs linked from HRO pages, all 200. |
| `backhome.nyc.gov` | Dynamics 365 / Power Pages | HRO | Portal | Back Home intake. Not logged in; not submitted. |
| `reportdamage.nyc.gov` | Dynamics 365 / Power Pages | HRO with NYCEM | Portal | Report Damage. Not submitted. |
| `experience.arcgis.com/…`, `arcgis.com/apps/webappviewer/…` | ArcGIS Online | MOCEJ | Yes | Maps linked from the Resilient Acquisitions page. Not assessed. |

## Takeaways

- **The Sandy money already has an API, owned by OMB.** The reimbursements table now comes from HUD's DRGR, the same system that produces the QPRs. That pipeline could produce the same two tables for Ida.
- **`documents.js` is data published as code.** It is already a typed list of 87 documents. Saving it as JSON, or as an Open Data table, would give every Action Plan amendment and QPR a URL, a date and a type with no new system.
- **HRO's dataset is finished and should say so.** It is accurate (it matches the 10-Year Report), but its description still says it is updated monthly.
- **Both HRO write paths are Dynamics portals.** An API in front of them would let 311, Red Cross and partner agencies file a damage report or Back Home intake directly and see its status.
