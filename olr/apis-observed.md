# APIs Observed While Crawling — NYC Office of Labor Relations (OLR)

Backend and service APIs that OLR's surfaces call or expose, as observed on 2026-12-30. **OLR's only API is a 40-row Open Data table; its contracts are static PDFs.** No documented API was found for the Voya, TimeTap, LeapFile or TIAA services. Machine-readable index: [fruit.json](fruit.json) `apis_observed`.

| API / endpoint | Type | Owner | Public? | Notes |
|---|---|---|---|---|
| **`data.cityofnewyork.us/resource/w65z-zif5.json`** | Open Data API | OLR | **Yes, open** | DCP administrative revenues and expenses: 40 rows, 2014-2023, rows updated 2025-04-30. |
| **`data.cityofnewyork.us/resource/nzjr-3966.json`** | Open Data API | DCAS | **Yes, open** | Civil Service Titles with `union_cd` and `barg_unit`; 3,399 rows, updated 2026-12-02. |
| `www.nyc.gov/assets/olr/downloads/pdf/*` | Static PDF | OLR | Yes | 173 distinct links on the crawled pages, all 200 (98 on Recent Agreements). |
| `NYCDCP.VOYA.COM` | Vendor portal | Voya | Login | Not logged in. |
| `nycdcpappointments.timetap.com` | Vendor scheduling | TimeTap | Yes | Not assessed. |
| `nycemployeebenefits.leapfile.net` | File transfer | LeapFile | Login | Not assessed. |
| `www.tiaa.org/public/ms/nyvdc/employee` | Vendor site | TIAA | Yes | Not assessed. |

## Takeaways

- **The contracts need a table, not an API first.** A single CSV of the Recent Agreements page would be enough for SODA to serve it.
- **The join key exists.** DCAS's `union_cd` and `barg_unit` could tie each agreement to the titles it covers, and from there to OPA's payroll titles.
- **The one OLR dataset is behind its own schedule.** It says "Annually" and has no 2024 row.
