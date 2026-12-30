# Changelog

All notable work on the NYC — API & Agent Exploration project. Newest first. Dates are absolute.

The format is loosely [Keep a Changelog](https://keepachangelog.com/). This project began as research and was activated into the [api-evangelist/nyc](https://github.com/api-evangelist/nyc) repository.

## 2026-12-30 — Office of Labor Relations (OLR): the 90th domain, assessed in full

- The Office of Labor Relations is assessed with the full method (`olr/`: 8 schemas, a 9-operation OpenAPI, MCP, bindings). Verb: **index**.
- Findings, spot-checked by hand: OLR's only Open Data set is the Deferred Compensation Plan's administrative revenues and expenses (`w65z-zif5`, 40 rows, 2014–2023 × 4 plans). It is labelled annual but has no 2024 row, and expenses exceed revenue on 17 of 40 plan-years. Labor agreements are 98 PDF links (47 bargaining-unit agreements, 47 prevailing-rate determinations, and the Citywide Agreement) with no index, ID or dataset; term years exist only in link text. Mayoral Personnel Orders list only 2015, the OLR Bulletin ends in 2017, and Bargaining Updates end in 2016. Health plans are summary PDFs with no premium table found. Services run through vendors (Voya, TIAA, TimeTap, LeapFile, Mailchimp).
- Live: 2 read operations at `/olr` (represented titles from DCAS's civil service titles, 1,626 of 3,399 in a bargaining unit; DCP finances), 5 with no source, 2 writes (FSA enrollment, health enrollment change). Contract test: 2 of 2 pass on the first run.
- Found in passing: `dcas/` declares `title` as the key on `nzjr-3966`, but only 2,643 of 3,399 titles are distinct, so `getCivilServiceTitle` is not unique. Not fixed yet.

## 2026-12-30 — Office of Payroll Administration (OPA): the 89th domain, assessed in full

- The Office of Payroll Administration is assessed with the full method (`opa/`: schemas, a 10-operation OpenAPI, MCP, bindings). Verb: **aggregate**.
- Findings, spot-checked by hand: Citywide Payroll (`k397-673e`, 7,337,410 rows, FY2014–FY2026, updated 2026-10-29) has a blank agency name on all 561,580 FY2026 rows, and payroll number is blank on every FY2015–FY2017 row, so no one column names the agency across all 13 years. OPA publishes no totals; aggregate queries give FY2026 regular gross pay of $30.94B and overtime of $3.02B. Only 567 of 1,557 FY2026 payroll titles match a DCAS title exactly (payroll has no title code). In the Auto Fringe table (`8k4x-9mp5`, 29,573 rows) the full name sits in `first_name` and `last_name` is empty on every row. Employee services are login portals (NYCAPS ESS on PeopleSoft, the Payee Information Portal, Edenred commuter benefits). The OPA home page shows "There was an error - check the logs for details"; `nyc.gov/site/fisa` returns 404.
- Privacy: both sources name individual employees. No name field and no agency start date is bound, and there are no item routes. The payroll route returns name-free person-year rows, because the binding language has no GROUP BY. Agency and title summaries are modelled but have no source until a summary view exists.
- Live: 2 read operations at `/opa` (payroll records, auto fringe), 5 with no source, 3 writes (duplicate W-2 request, direct deposit enrollment, records request). Contract test: 2 of 2 pass on the first run.

## 2026-12-30 — Housing Recovery Operations (HRO): the 88th domain, assessed in full

- The Mayor's Office of Housing Recovery Operations is assessed with the full method (`hro/`: 12 schemas, an 11-operation OpenAPI, MCP, bindings). Verb: **closeout**. HRO still exists (EO 175 of 2012, widened to any disaster by EO 87 of 2021) and runs the Back Home Unit and Report Damage portals; `nyc.gov/site/builditback` returns 404. OMB manages the CDBG-DR grants.
- Findings, spot-checked by hand: HRO's one Open Data set, the Sandy Funding Tracker milestones (`ru7m-mpyz`, 408 rows), was last updated 2022-10-14 but still says "Monthly update"; its borough rows match the 2026 Build It Back 10-Year Report (8,319 homeowners, $135,177,755.32). OMB's CDBG-DR tables are current (`js7p-g9f6` 210 rows, `38pn-tyf4` 274 rows, updated 2026-10-13): $4,213,876,000 allocated, $4,161,506,235 spent as of 2026-10-01. The two tables agree to the cent for that date but not for 2026-04-01. Program names drift in spacing between publications. `h5f7-3btz` (23 rows) says quarterly and was last touched in 2021. The Sandy amendment and QPR lists render from a JavaScript array (87 records). The $310.8M Ida grant has PDFs but no dataset. The CDBG-DR home page shows "There was an error - check the logs for details". The portals run on Microsoft Dynamics 365 / Power Pages.
- Live: 5 read operations at `/hro` (HRO milestones, OMB programs and reimbursements, OMB agency costs, SBS Sandy inundation zone (492 rows)), 3 with no source, and 3 writes (damage report and Back Home intake, mirroring the portals, plus a net-new Action Plan comment). Contract test: 4 of 5 passed on the first run. The inundation zone geometry is served as WKT text, not GeoJSON, so the schema now declares a string; after that, 5 of 5 pass. NYCEM's hazard mitigation set (`veqt-eu3t`) is deliberately not bound because it carries contact names and emails.

## 2026-12-30 — Women's Issues / Gender Equity (CWI→CGE): the 87th domain, assessed in full

- The Commission on Women's Issues (CWI, Executive Order 29 of 2002) was replaced by the Commission on Gender Equity (Executive Order 10 of 2015); `nyc.gov/site/cwi` returns 404. `cwi/` assesses CGE as the successor with the full method (schemas, OpenAPI, MCP, bindings). Verb: **revive**.
- Findings, spot-checked by hand: CWI's only Open Data set, the NYC Women's Resource Network (`pqg4-dm6b`, 1,147 rows), was last updated 2018-11-07, sits under the defunct CWI label, and isn't linked from CGE's site. It has no ID column, 376 rows with no borough, and its `women_s_groups` column is empty in every row. CGE has no Open Data label at all. Its site is served from an undocumented JSON content API that returns HTML fragments. Everything it produces is a PDF (202 linked), including the 2024 street harassment survey. City pay by gender is OTI's Local Law 18 table (`423i-ukqr`, 96,168 rows, data years 2018–2022, 77.7% of rows suppressed as `<5`). We found no public intake for the private-employer pay data Local Law 173 of 2025 requires.
- Live: 5 read operations at `/cwi` (the resource directory, OTI pay bands, SBS women-owned businesses (6,433 WBE of 11,703) with an item route, DOHMH pregnancy-associated mortality (328 rows)), 5 with no source, and 2 writes (a workshop request that mirrors CGE's Microsoft Form, and a net-new Local Law 173 pay data report). Contract test: 3 of 5 passed on the first run. `borough` and `employees` were marked required, but the source leaves them blank or suppressed, so they are now nullable; after that, 5 of 5 pass.

## 2026-12-29 — Civic Engagement Commission (CEC): the 86th domain, assessed in full

- The Civic Engagement Commission is assessed with the full method (`cec/`: 17 schemas, a 20-operation OpenAPI, MCP, bindings). Verb: **tabulate**.
- Findings, spot-checked by hand: the CEC's 2 Open Data sets (`ajin-gkbp`, 8,024 rows; `9ji4-nien`, 59 rows) are 2015–2019 language estimates last updated 2022-04-25, not linked from its site, though its own method moved to 2019–2023 data. The poll sites that get interpreters (1,559 voters served in November 2025) are published only as images in the Annual Report. The People's Money runs on Decidim at participate.nyc.gov, with an undocumented public GraphQL API (15,106 ideas and projects across 5 cycles). Ballot totals (134,418 in 2026) are page and report text. Per-item vote counts are not published as data: the linked vendor breakdown is a script-rendered page. The voting-site map reads a 292-record Airtable feed. The CEC's own report gives two different workshop counts.
- Live: 7 read operations at `/cec` (5 bound, 2 partial: LEP estimates, CFB turnout, BOE poll sites from 2018, the Council's 2012–2017 PB ballots), 11 with no source, and 2 net-new writes (a PB idea submission and a language assistance request). Contract test: 7 of 7 pass on the first run. Registry: 948 operations (315 bound, 218 partial, 309 no-source, 106 write).

## 2026-12-29 — Citywide Event Coordination (CECM): the 85th domain, assessed in full

- The Office of Citywide Event Coordination and Management is assessed with the full method (`cecm/`: 11 schemas, a 17-operation OpenAPI, MCP, bindings). Verb: **convene**.
- Findings, spot-checked by hand: CECM's own permit system (CEMS, ASP.NET at nyceventpermits.nyc.gov) feeds 2 Open Data sets automatically. `tvpp-9vvx` has 5,737 current occurrences and is updated daily; `bkfu-528j` has 2,906,868 historical rows since 2008. The two barely overlap, and the historical set was last refreshed 2026-07-28: Sep–Nov 2026 has 1,086 rows, against 83,248 for Sep–Nov 2025, so recent past events are in neither dataset. `event_id` isn't a key (one row per day or time slot), so the API keys occurrences on event id + start time. Nothing before approval is public: not applications, community board recommendations, appeals or complaints. 311's only event category, "Street Fair Vendor", goes to DCWP with no event id. CECM's plaza page lists 52 plazas, its own CSV 90, and DOT's dataset 93. CEMS also has an undocumented JSON event search.
- Live: 7 read operations at `/cecm` (6 bound, 1 partial), 6 with no source, and 4 net-new writes (a permit application, a community board recommendation, an applicant response or appeal, and an event concern tied to the permit). Contract test: 7 of 7 pass on the first run. Registry: 928 operations (310 bound, 216 partial, 298 no-source, 104 write).

## 2026-12-29 — Ethnic and Community Media (MOECM): the 84th domain, assessed in full

- The Mayor's Office of Ethnic and Community Media is assessed with the full method (`moecm/`: 8 schemas, a 9-operation OpenAPI, MCP, bindings). Verb: **flag**.
- Findings, spot-checked by hand: MOECM has exactly 3 Open Data sets. `n56u-3hzv` lists 23,680 City ad placements (FY2023–FY2025, updated 2025-12-31), and its yearly totals match MOECM's own dashboards to within $830. But no dataset says which placements went to ethnic and community media, the one fact Local Law 83's 50% goal turns on, so compliance can only be read from PDFs. From those PDFs' own columns, 19 of 29 agencies reached 50% in FY2025, with a 57% citywide share (self-reported, excluding waived spend). The FY2023 annual dashboard prints 62% in the compliance column for 23 agencies whose own figures give 0% to 59% (checked against the PDF: DOC $28,509 of $88,387 in scope shows 62%; DEP with no ECM spend shows 62%). Waivers are posted as names only, although the law asks for explanations. The directory application is closed until spring 2027.
- Live: 5 read operations at `/moecm` (3 bound, 2 partial), 2 with no source, and 2 net-new writes (a directory application and a quarterly ad placement report that carries the ECM flag). Contract test: 5 of 5 pass on the first run. Registry: 911 operations (304 bound, 215 partial, 292 no-source, 100 write).

## 2026-12-29 — Food Policy (MOFP): the 83rd domain, assessed in full

- The Mayor's Office of Food Policy is assessed with the full method (`mofp/`: 13 schemas, a 15-operation OpenAPI, MCP, bindings). Verb: **complete**.
- Findings, spot-checked by hand: MOFP has exactly 2 Open Data sets, and both are current: `usrf-za7k` Good Food Purchasing (54,340 rows, FY2019–FY2025, updated 2026-10-29) and `4kc9-zrs2` Emergency Food Supply Gap (786 rows, updated 2026-01-02). The procurement dataset matches the rows of MOFP's own download workbook but drops its Origin Detail column and its "Spend Reported by Vendor" sheet ($341.6M in FY25). The supply gap mixes 2010 and 2020 neighborhood codes across years. The food-help list behind Food Help NYC is an ArcGIS layer (531 sites) plus an HRA PDF (580 programs), with no Open Data equivalent. Vendor and agency reporting runs on Excel templates; the output is Canva PDFs. `programs/buying-selling.page` is linked from the home page and returns 404.
- Live: 7 read operations at `/mofp` (6 bound on MOFP, DSS, HRA and DOHMH data, 1 partial), 6 with no source, and 2 net-new writes (the quarterly Good Food Purchasing vendor report and the annual Food Standards compliance report). Contract test: 7 of 7 pass on the first run. Registry: 902 operations (301 bound, 213 partial, 290 no-source, 98 write). The home page's search index and data figures were rebuilt with it.

## 2026-12-29 — Home page: search everything, and how much data is here

- A search box on the home page covers 7,295 resources: 82 domains, 776 live and 418 designed API operations, 2,434 mirrored Open Data datasets, 3,160 agency-file tables, 418 schemas and the blog. It runs in the browser on `data/search-index.json`, which loads when the box is first focused (about 170 KB compressed). Results can be filtered by type, and `?q=` links to a search.
- A new "How much is here" section shows 7.39B rows mirrored weekly, a treemap of the mirror by category (rows or datasets), a catalog-to-API layer chart and the largest tables, all read from `data/wealth.json`. The hero's live-operations figure now comes from the same file (776, up from a hard-coded 487).
- New script `scripts/build-search-index.py` writes both files; run it after build-mirror-list and build-schemas.

## 2026-12-29 — Immigrant Affairs (MOIA): the 82nd domain, assessed in full

- The Mayor's Office of Immigrant Affairs is assessed with the full method (`moia/`: 11 schemas, a 13-operation OpenAPI, MCP, bindings). Verb: **publish**. MOIA keeps two datasets current, but neither is on Open Data.
- Findings, spot-checked by hand: the organization directory search reads `www.nyc.gov/assets/immigrants/data/immigrant-serving-organizations.csv` (1,792 rows, Last-Modified 2026-12-11, no ID column), and the coordinator search reads `language-access-coordinators.csv` (50 rows, 2026-01-26). Both are public, but plain clients get a 403 and only browser user agents are served. MOIA's two Open Data sets have been frozen for years: `mcti-yg8i` (364 interpretation-request rows, last updated 2020-02-06) and `pnpe-ubtz` (235 Know Your Rights events, 2021-01-08). The legal support centers are listed only in PDF flyers, the citywide Local Law 30 language-access figures only in a 145-page PDF, and We Speak NYC classes only as JSON embedded in a WordPress page. `/site/asylumseekers/` returns 404 but is still linked.
- Live: 5 read operations at `/moia` (3 bound, 2 partial), 6 with no source, and 2 net-new writes: a legal screening request (it has no field for status, country of origin or A-number) and an outreach event request. Contract test: 5 of 5 pass on the first run. Registry: 887 operations (295 bound, 212 partial, 284 no-source, 96 write).

## 2026-12-29 — Special Enforcement (OSE): the 81st domain, assessed in full

- The Mayor's Office of Special Enforcement is assessed with the full method (`ose/`: 7 schemas, an 11-operation OpenAPI, MCP, bindings). Verb: **expose**. The city already runs a registration check that Airbnb and Booking.com call before every booking; the public gets a monthly spreadsheet.
- Findings, spot-checked by hand: the booking-platform verification software OSE built with the platforms has no public endpoint or documentation. Registration runs on a Salesforce Experience Cloud portal (`strr-portal.ose.nyc.gov`) behind NYC.ID ($145 fee). OSE's three Open Data sets are current (2026-11-17) but updated by hand, with automation promised for early 2027: 4,644 listing rows over 3,861 registrations (3,459 Registered; a fourth status, Revoked, that the data dictionary doesn't list, on 22), the 76,425-row Prohibited Buildings List and 6,361 Class B dwellings. OSE takes no complaints itself. 311 routes illegal-rental reports to DOB: 14,672 since 2020, 1,984 in 2026.
- Live: 8 read operations at `/ose` (4 bound, 4 partial), 1 with no source, and 2 net-new writes (a registration application and an illegal-rental complaint). `/ose/complaints` reads 311 filtered by descriptor, in about 6.4 s. Registry: 874 operations (292 bound, 210 partial, 278 no-source, 94 write).
- Contract-tested, both domains: OSE 8 of 8 and NYC Service 7 of 7 pass, after fixing bindings that returned address as a string where the shared nyc-commons Address is an object (now house number and street name split out, plus borough, ZIP, BBL and BIN). Class B `Y`/`P` now maps to `entire`/`partial`, and a verification's `outcome` is derived from registration status.

## 2026-12-29 — NYC Service: the 80th domain, assessed in full

- NYC Service (the Mayor's Office's volunteer service office) is assessed in full, using the same method and artifacts as every other domain: fruit, tech stack, APIs observed, Open Data crosswalk, 7 JSON Schemas, a 10-operation OpenAPI, an MCP design and bindings. Verb: **reclaim**. The city's volunteer matching runs live inside a rented Salesforce package, and the city's own published copy stopped in 2019.
- Findings, spot-checked by hand: `nyc.gov/site/nycservice` returns 404 and redirects to www.nycservice.org, which runs on HandsOn Connect (a Salesforce managed package, `LLSHOC__`). Live listings (204 occurrences in the vendor's undocumented search JSON) reach no Open Data dataset. All 6 Open Data assets are frozen and none is automated: the volunteer listings were last updated in 2018 and 2019, the volunteer counts in 2021, and only the 2024 Survey of Volunteerism (94,800 rows) is recent. The public registration forms expose 43 Salesforce `Contact` fields and 39 `Account` fields.
- Live: 7 read operations at `/nycservice` (4 bound, 3 partial, every gap stated in `meta.partial`), 2 with no source, and 1 net-new write (`createVolunteerSignup`). Registry: 863 operations (288 bound, 206 partial, 277 no-source, 92 write). Gateway rebuilt so the new routes are metered.
- Fixed: a route with a literal segment now wins over a `{parameter}`. `/nycservice/opportunities/historical` had been matched as `/opportunities/{opportunityId}`. Routes are tried with the fewest parameters first.

## 2026-12-29 — The trip records sorted by time, and filterable by date

- 42 more large datasets got a sort column, so 89 of the 92 over 10M rows now have one. All the yellow, green, FHV and high-volume FHV trip tables are sorted by pickup time. EMS Incident Dispatch is sorted by incident time, Distribution Water Quality by sample time, EZ Pass Readers 2026 by its timestamp, and LinkNYC Kiosk Status (Historical) by `generated_on`. Left without one: the two Weigh in Motion tables (date split into year, month and day numbers) and the DOF Open Balance Summary.
- Date filters: on a date column (or a sorted time column), `field=2016-03-05` matches the whole day, `2016-03` the month and `2016-03-05T08` the hour, and `from..to` is a range, both ends inclusive. These are string ranges on ISO text, so a sorted file skips every row group outside them. Everything else stays exact-match. Documented in `api/datasets.yaml`.
- Weigh in Motion (the "from 2025" and historical tables, about 160M truck weighings) stores time as six numbers with a 2-digit year. A sort key can now declare a derived column (`derive` in `data/sort-keys.json`, a SQL expression). The sync builds `measured_at` (ISO, e.g. `2023-01-01T09:00:41`) when it writes or re-sorts the file, types it as a timestamp so the date filters apply, and sorts on it. Tested on 2,000 real rows: correct, no nulls. Both tables are re-sorting as one-off tasks. That leaves the DOF Open Balance Summary as the only one of the 92 large tables without a sort column.
- Re-sorting 37 loaded tables now as 6 one-off tasks (about 575M rows each). The 5 tables still loading get sorted on the Jan 3 run.

## 2026-12-29 — Phase 7b loaded; first full weekly run clean; 5 big tables found missing

- Phase 7b (the datasets over 10M rows) finished its first load. Every table it was given loaded, and 2016 Yellow Taxi (uacg-pexx) came in whole on the Dec 27 run after the paging fix (131,165,043 rows).
- The first full Sunday run (Dec 27 06:01 UTC to Dec 28 14:29 UTC, about 32 hours): 5,583 datasets, 246 loaded, 5,302 unchanged, 35 re-sorted on their new sort column, 0 failed, 0 held. The 311 geo copy was rebuilt on the new snapshot. The comptroller.nyc.gov datasets all came back unchanged, and none needed the relay copy, which ran 10 of 10 on Dec 26. The mirror is 174.0 GB in 11,590 objects.
- A Monday check of the Sunday run: `scripts/check-weekly-run.py` (launchd `net.kinlane.nyc-weekly-check`, Mondays 13:17 and again Tuesdays 09:17 local, since this run took 32.5 hours). It reports the run's counts and hours. It flags failed or held datasets, list entries the run never touched, datasets with no current.json, live Open Data datasets missing from the mirror list, relay use, and a weekly log older than 3 days. The report goes to `~/Library/Logs/nyc-weekly-check/<date>.md`, with a macOS notification. Run against Dec 27, it flags exactly the 5 tables below.
- Found: 5 large tables had never loaded. Their row count timed out when the catalog was built on Dec 21, and the mirror list skips a dataset with no count: 2017 Yellow Taxi (113.5M rows), the 2021 and 2022 High Volume FHV trips (174.6M and 212.4M), EZ Pass Readers 2026 (155.9M) and LinkNYC Kiosk Status Historical (65.7M), about 722M rows in all. All 5 count fine now. The catalog builder gives a slow count a second, 600-second try, and one-off loads for the 5 started today.

## 2026-12-23 — Comptroller files relayed past a bot wall

- comptroller.nyc.gov sits behind Imperva, which answers 403 to every request from the sync's ECS task. The first request of the Dec 22 run was refused, and fetches 7 minutes apart were too, so it's a block on AWS's network, not rate limiting. 19 datasets from 10 files had stopped updating (their last copies stayed live). `scripts/relay-blocked-sources.py` now fetches those files from Kin's Mac every Saturday (launchd `net.kinlane.nyc-relay`, 18:17 and 23:17 local) into `_relay/fruit/<sha1(url)>`. When the host answers 403, the sync uses a relay copy under 8 days old and records `relay` on the run log. First relay: 10 of 10 files.

- The datasets without an agency page, reviewed by hand. One fits a page that exists: the Civil Service Commission, which is housed in DCAS. The other 35 stay unassigned on purpose, with the reason recorded in `scripts/build-mirror-list.py`: mayoral offices with no page of their own (NYC Service, OSE, MOECM, MOFP, MOIA, CECM, CEC, CWI, HRO), OPA and OLR (not in the assessment), MTA layers (a state agency) and the 2018 Squirrel Census.

- Paging fix: the row-by-row pull stopped on the first short page from Socrata. 2016 Yellow Taxi (uacg-pexx) ended at 44.0M of 131.2M rows (7.3 GB downloaded) with no error, and the row-count check held it. Paging now runs until a page comes back empty, and drops a row cut off at the end of a response.

## 2026-12-22 — DOF assessment rolls out of Microsoft Access

- The zip reader exports Access databases (`.mdb`, `.accdb`) table by table with mdbtools, now installed in the sync image. DOF's three assessment-roll zips give 6 datasets, about 2.1M rows: the 2010/11 roll (1,070,995 lots), Tax Class 1 (708,101) and Tax Classes 2–4 (362,894), each with its code table. Loading as a one-off task. Fixed-width text now reads too when its record layout is published: DCP's Street Name Dictionary (layout from `SND_metadata.pdf`) gives 121,069 street names with their 5-digit street codes (the copy inside pad.zip is marked superseded). DCP's Roadbed Pointer List reads too (layout from `rpl_filelayout.pdf`): 29,181 generic-to-roadbed segment pointers with their node IDs. Zip findings left: the LION Differences File (fixed-width, 101-character records; DCP's layout PDFs for it return 404) and the 2010 School Survey file (404).

## 2026-12-22 — Open Data's JSON links: Parks directories and the tree map feeds

- The "128 JSON/XML endpoints" in the Phase 9 scope were 64 links on 36 Open Data assets, nearly all NYC Parks feeds (`/bigapps/` directories published as JSON and XML, the street tree map feeds) plus Brooklyn Public Library branches. The fruit reader now has a `json` kind (a list of records, or an object holding lists; nested values kept as JSON text), and `build-opendata-files.py` takes the JSON twin of each.
- **30 datasets, about 1.04M rows**, among them every Parks facility directory (pools, courts, dog runs, eateries, recreation centers, hiking trails, …), BPL branches, and the street tree map's eco-benefits per tree (995,622 trees: stormwater intercepted, energy conserved, pollutants removed; 347 MB, so `.json` gets the 1 GB read cap). 4 directories are 10 rows or fewer. Load on the Sunday Dec 27 run. Fruit: 3,152 tables.

## 2026-12-22 — Phase 9, step 3: near and bbox on 311, under a second warm

- A large point dataset can carry a second copy ordered by latitude (`geo.parquet` in the same snapshot, `geoSort` in [data/sort-keys.json](data/sort-keys.json)), while the main file keeps its own sort. For 311 that keeps `unique_key` for the lookup by request number and adds a copy for places. Every New York latitude reads "40.", so text order is numeric order and the row-group statistics skip everything outside the band a `near`/`bbox` query touches.
- The API uses the copy only when it belongs to the current snapshot; otherwise the query guard still refuses spatial filters on datasets over 10M rows. The weekly sync rebuilds the copy whenever 311 changes (`geo_copy` in `infra/sync/sync.py`). Built Dec 22 by a one-off task (2 h 39 m, including a fresh 15.4 GB download of 311): the 2026-12-22 snapshot has 23,563,779 rows and its copy 23,126,668 (rows with a New York latitude and longitude), 806 MB.
- Measured live from the Empire State Building: `near` within 200 m answers 9,920 requests, nearest 32.1 m, in 3.8 s cold and 0.76 s warm. A Midtown `bbox` answers 61,931 in 0.85 s. Before this, both were refused by the query guard.

## 2026-12-22 — Phase 9, step 2: Open Data's zip files, every layer a dataset

- The fruit pipeline reads zip archives (`infra/sync/fruit.py`): shapefiles and file geodatabases through pyogrio (which also turns LION's curved street segments into lines), delimited text through DuckDB (sniffing the whole file when a sample is not enough, and re-encoding from Windows-1252 when needed), workbooks through the existing parser. Every member or layer is its own dataset, named by its path in the archive. Geometry is reprojected to WGS84 and stored as WKT in `the_geom`, so the API serves GeoJSON and `bbox`/`near` work on it.
- A map layer counts with one shape (the future floodplains are one polygon per year and return period); tables still need more than 10 rows.
- `scripts/build-opendata-files.py` now lists Open Data's zips too, except rasters (about 414 GB of orthoimagery, elevation and land cover). **72 zips; 62 read: 1,590 datasets, about 11.8M rows**, among them PAD (1.33M addresses, 874K BBLs), LION (243,706 street segments, nodes, alternate names), the DOF Digital Tax Map (858,151 tax lot polygons, 294,779 condo units), MS4 storm sewers, the future floodplains and high tides, WalkNYC base maps, school point locations and DOF calendar sales.
- Not read: three DOF assessment rolls (Microsoft Access `.mdb`), PAD's street name dictionary, LION differences and the roadbed pointer list (fixed-width text), and a 404 (2010 NYC School Survey).
- Loaded Dec 22 by a one-off fruit-only task (`FRUIT_ONLY_RUN=1`, new; the sync image installs pyogrio and pyarrow): 3,115 fruit datasets in 4 h 22 m, **2,000 written (13.3M rows), 1,096 unchanged, 19 failed**. All 19 failures are comptroller.nyc.gov answering 403 to the task; every one was mirrored the day before and that snapshot stays live. Every zip layer named above landed, including all 11 Digital Tax Map layers (858,151 tax lot polygons, 3,657,883 tax lot faces, 294,779 condo units), LION (243,706), PAD addresses (1,325,025) and the 10 floodplain layers.

## 2026-12-22 — Phase 9, step 1: spatial filters

- `/datasets/<id>` takes `bbox=minLon,minLat,maxLon,maxLat` and `near=lat,lon&radius=<m>` (up to 2,000 m, default 250) on any dataset with a geometry column (the 473 with WKT shapes) or latitude/longitude columns. `near` returns nearest first, each row with `distance_m`, measured in New York State Plane (EPSG:2263). DuckDB's spatial extension loads on the first spatial query in a container (about 3 s once; about 0.2 s after).
- Checked live: Wi-Fi hotspots within 500 m of the Empire State Building (45, nearest 102.5 m), truck routes within 200 m (West 34th Street, 50.3 m), 2005 street trees in a Midtown box (325). Datasets over 10M rows refuse spatial filters through the query guard (311 is the obvious one to sort spatially next).
- Documented in [api/datasets.yaml](https://nyc.apievangelist.com/api/datasets.yaml) (validates), the `/api/` page, agency pages and all skills.

## 2026-12-22 — Phase 9 scoped: the map data

- Measured the catalog's map assets: the 296 maps are views of datasets already mirrored, and the 473 geometry datasets already serve GeoJSON. The gaps are spatial queries (`bbox`, `near`) and 141 zip files: 77 rasters (~414 GB of imagery, out of scope) and 63 vector/tabular zips (~1.3 GB: PAD, LION, the Digital Tax Map, flood maps). Estimate and order in [API-PLAN.md](API-PLAN.md); not started.

## 2026-12-22 — Open Data's own fruit: 371 tables from uploaded spreadsheets

- NYC Open Data holds 305 assets that are not datasets: 165 uploaded files and 140 links. The SODA API cannot query them and our catalog skipped them. 50 of them are spreadsheets (46 uploaded Excel files, 4 linked xlsx/xls/csv). New `scripts/build-opendata-files.py` lists them from the live catalog into `data/opendata-files.json`, placing each under the agency domain that already holds that agency's datasets, and `build-fruit-datasets.py` probes them like any agency's `fruit.json`.
- 47 of the 50 read as tables: **371 new datasets, about 357K rows** (median 1,136 rows): DOE school surveys 2007–2016 and special education reports (273), MOCS procurement (29), IBO's annual tax effort since 1929 (17), DEP wastewater treatment plant performance (13), DCP, MOCEJ, HPD, DOHMH and others. One is under 10 rows.
- Fruit: 1,525 tables. They load on the Sunday Dec 27 run.
- 7 Open Data datasets from FILM, LMEC (both part of MOME) and MOEC (part of MOCEJ) now show on those agency pages. 36 datasets remain without an agency page: small mayoral offices the assessment never covered (NYC Service, OSE, MOECM, MOFP, OPA, CEC, CECM, MOIA and others), MTA/PATH layers, and the 2018 Squirrel Census. All are still in `/datasets`.

## 2026-12-22 — Fruit findings: 10 unreadable sources down to 5

- **Recovered DOE School Attendance Results 2019–2025:** the 88 MB workbook was being cut off by the fetch's 60 MB read cap and reported as an unreadable file. Cap raised to 200 MB (`infra/sync/fruit.py`); it now gives 8 datasets, about 1.13M rows.
- **Moved files followed to their new names:** ACS Monthly Flash (now Jan 2015 – June 2026), DOE Demographic Snapshot (now 2021-22 to 2025-26, 5 datasets), DOT Unreadable License Plate Reports (Q2/Q3 2025 rotated off DOT's page; Q2/Q3 2026 replace them; both under 10 rows).
- **5 confirmed gaps,** each with a dated note on its agency page: DEP no longer publishes the Sentinel Monitoring per-sample spreadsheets (PDF reports only), CUNY's OIRA data book page is gone, the Council reports index is gone, and EDC's managed real estate listing is a page with no table.
- `FRUIT_ONLY` re-probes now drop a source no `fruit.json` names any more, instead of keeping it as a stale finding. Fruit: 1,154 tables; the new ones load on the Sunday Dec 27 run.

## 2026-12-22 — Browsers can read their quota

- The gateway now sends `Access-Control-Expose-Headers: RateLimit, RateLimit-Policy`, so a browser app calling with a key can see how much of its plan is left. This needed a new `cors.expose` setting in the Line spec ([line-spec](https://github.com/api-commons/line-spec): MODULES.md, schema, the boundary union rule, 2 conformance cases) and line-go (195/195 conformance); the NYC line pins the new line-go and sets it in `infra/line/line.yaml`. Verified live.

## 2026-12-22 — One EDC duplicate dropped

- The NYCEDC FY25 Leases List workbook has two sheets of the same 103 leases. "FY25 Lease (2)" is EDC's revised copy (5 addresses normalized, borough lease counts corrected: Manhattan 33 to 30, Queens 11 to 13, plus a borough revenue summary), so only it is mirrored now. Dropped by a new `superseded` list in [data/fruit-pinned.json](data/fruit-pinned.json) that `scripts/build-fruit-datasets.py` honours, with the reason kept. Fruit: 1,140 tables.

## 2026-12-22 — Lookup columns for the large datasets

- **39 of the 75 datasets over 10M rows get a sort column** ([data/sort-keys.json](data/sort-keys.json)), chosen from each dataset's real columns: `plate_id` for the 15 parking violation years, `license_number` for TLC medallion drivers and vehicles, `physical_id` (street segment) for PlowNYC and SweepNYC, `sid`/`link_id` for EZ Pass readers and DOT traffic speeds, `permitnumber` for DOT street construction permits, stipulations, fees and inspections, `unique_key` for 311 2010–2019, `parid` for DOF assessment changes, `mod_zcta` for ED visits, plus park, sign and counter IDs. Once sorted, the query guard lets these be filtered by that column ("every ticket for this plate").
- They are applied by `scripts/build-mirror-list.py` (a bound operation's key still wins) and take effect on the Sunday Dec 27 run, which re-sorts the already-mirrored Parquet in place rather than downloading it again.
- The other 36 (TLC trip records, Weigh in Motion, DOF open balances) have no single lookup key and stay page-only.

## 2026-12-22 — Phase 7b: the whole catalog, loading now, with a query guard

- **Mirror everything whole** (Kin's call): the 75 Open Data datasets over 10 million rows (5.92B rows: TLC trips, EZ Pass readers, DOT traffic speeds, 311 call center, PlowNYC, parking violations and others) joined the weekly mirror list, now 2,429 Open Data datasets, the whole catalog. Their first load runs as 8 parallel tasks balanced at about 20 estimated hours each, started Dec 22 about 15:40 UTC.
- **Query guard:** on any dataset over 10 million rows, `/datasets/<id>` pages at any size but filters and sorts only on the column the file is sorted by. Anything else answers `400 Too large to filter` with the row count, the sorted column (if any) and the source, instead of timing out. Offsets past 1,000,000 are refused on those datasets. The contract ([api/datasets.yaml](https://nyc.apievangelist.com/api/datasets.yaml)), the `/api/` page and the skills say so.
- Agency pages mark these datasets "first load in progress" until they land. One-off sync tasks now write uniquely named logs, so tasks started in the same second cannot overwrite each other.

## 2026-12-22 — Phase 7b cost estimate: the datasets over 10M rows

Measured from the first load's own logs (96 datasets over 500k rows): about 10 bytes of CSV a cell, Parquet at 11% of the CSV, 1.5 MB/s a task. Applied to the 75 datasets still to come (5.92B rows; 78 less three already mirrored): about 871 GB of CSV to download, 99 GB of Parquet to keep, **a one-time load of about $18** (161 task-hours, about a day as 8 parallel tasks), **about $2.30 a month in storage**, and **about $7 a month to keep the frequently changing ones fresh**. Filtered queries on files this size are the open problem. Details and the per-family table: [API-PLAN.md](API-PLAN.md#phase-7b-estimate-the-datasets-over-10m-rows-2026-12-22); the list: `data/phase7b-datasets.json`. Nothing loaded yet.

## 2026-12-22 — Unreadable fruit sources: six recovered, ten shown as findings

- Six of the sources that failed now read. Five NYCEDC lease lists (FY21–FY25) broke openpyxl with a malformed stylesheet; the reader now falls back to calamine, which ignores styles. An ACS Socrata attachment served as `application/octet-stream` is now recognised by its file signature. That adds seven datasets (1,134 → 1,141), synced on their own run.
- The ten sources that still fail are now findings, not silence. Each agency's **Live API** tab lists its unreadable tables with the reason, and `/api/` gives the tally: nine dead links (404) and one link that no longer serves a spreadsheet. They are gaps in what the agencies publish, not data the mirror dropped.
- `build-fruit-datasets.py` takes `FRUIT_ONLY=<url part,…>` to re-probe a few sources without fetching all 268 again; every other source keeps its datasets and status.

## 2026-12-22 — Skills reach the raw cache

- Each of the ten Agent Skills now has a section titled "When the operations don't cover it: the raw datasets". It says how to find a dataset (`/datasets?domain=&q=`), read its JSON Schema first, filter rows on exact stored values, and cite the dataset and weekly snapshot, never passing a raw column off as the agency's record. A table lists each agency in the skill with its mirrored Open Data and fruit counts.
- That matters most for the seven skills made of write workflows (apply, report, request records, schedule, register, dispute, pay), which have no live operations: they now reach 15 to 2,210 datasets each. The two read skills reach 1,698 (look up a property or place) and 3,510 (search city data and records).
- `experience/skills/index.json` and `experience.html` carry each skill's dataset count. Live operation counts rose for two skills (91 → 144, 390 → 569) with the CUNY routes.

## 2026-12-22 — Every agency page lists its Open Data, mirrored

- Each agency's **Live API** tab now lists every NYC Open Data dataset the agency publishes, largest first: **mirrored** (served at `/datasets/<id>` with a JSON Schema), **staged** (over 10 million rows, loading in a later run) or **gone** (no longer in the catalog). Agencies with more than 25 datasets show them in a collapsible list.
- The mapping comes from the assessment's own Open Data index for each agency (`*/opendata-<id>.json`). The 70 datasets newer than the assessment are matched by the catalog's agency name where one agency domain clearly holds that agency's datasets: 27 matched. The other 43 belong to offices outside the 79 domains (MTA, MOIA, the Office of Payroll Administration and others). They are still mirrored and listed at `/datasets`, with no agency page.
- `/datasets?domain=<id>` now finds an agency's whole catalog, not only the datasets its designed operations bind to: 2,311 of 2,354 Open Data datasets carry a domain.

## 2026-12-22 — Fruit list: hand-added entries and failed sources are kept

- The four CUNY snapshot datasets (DataCite research datasets, Academic Works records, OAREDA Student Data Book, retention cohorts) had been added straight into the generated `data/fruit-datasets.json`, where the next run of `build-fruit-datasets.py` would have deleted them. They now live in `data/fruit-pinned.json`, which the generator merges in on every run.
- A fruit source that fails to fetch now keeps the datasets the previous run found for it, marked `carried`. Before, a run during an nyc.gov 403 spell would have dropped every refused source's datasets from the weekly mirror. Tested with every fetch failing: all 1,134 datasets kept (1,130 carried, 4 pinned).

## 2026-12-22 — First load of the whole catalog: results and fixes

The first load of Phase 7 (all Open Data under 10M rows) and Phase 8 (low-hanging fruit tables) ran as four parallel tasks on Dec 21–22, 3 h 44 m to 7 h 1 m each, then one retry task. **Final: every Open Data dataset under 10M rows and every fruit table is mirrored, with no failures.**

- **First pass:** 2,729 ok, 272 unchanged, 104 re-sorted, 1 held, 372 failed.
- **Fruit tables:** 371 failed at once on Dec 22 02:36 UTC, when nyc.gov began answering one task with `403 Forbidden` (363 sheets on www.nyc.gov, 8 on www.ibo.nyc.gov). Not a broken source: too many fetches from one address. The sync now waits 3 s between fruit fetches and backs off up to three times on 403, 429 and 503.
- **Open Data:** `psx2-aqx3` (Voter Analysis 2008–2018, 175 columns × 4.7M rows) ran out of memory converting to Parquet; the conversion now runs with insertion order off and a 6 GB limit. `qyh3-ddat` (2080s Mean Monthly High Water, 41 multipolygon rows) wrote 31 of 41 rows and was held by the row-count check.
- **Retry:** a task re-runs every failed or held dataset from a run's logs (`RETRY_RUN`). It took 63 minutes for the 373: **373 ok, no nyc.gov 403s** at the 3 s spacing. `psx2-aqx3` landed at 4,663,752 rows and `qyh3-ddat` at 41 of 41, so its short first copy was a bad download, not a parsing bug.
- **Re-sorted:** 104 previously mirrored datasets were sorted in place rather than downloaded again. They were mirrored before lookup sorting existed (Dec 20); the next weekly run marks them unchanged.
- **Mirrored now:** 2,354 Open Data datasets and all 1,141 fruit datasets (1,130 from the first load, plus seven recovered and four pinned CUNY snapshots).
- **Storage:** about 40.5 GB of Parquet, almost all of it Open Data (fruit tables are well under 1 GB): about $0.93 a month in S3.

## 2026-12-21/22 — The NYC API serves CUNY

- 136 college routes from data.ny.gov; the sync and query layer learned a second dataset host (`660988a`).
- CUNY research datasets: 18 routes over a DataCite snapshot mirrored as fruit (`b590beb`).
- CUNY Academic Works: 27 scholarship routes over an OAI-PMH snapshot (`1c25598`).
- CUNY OAREDA Student Data Book: 53 routes (enrollment by level, degrees granted, retention cohorts) over two snapshots (`b70d49c`).
- The CUNY Exploration sister site is linked from the nav, footer and the CUNY page (`497f706`).

## 2026-12-22 — The datasets contract

`/datasets`, `/datasets/{id}` and `/datasets/{id}/schema` now have a published OpenAPI 3.1 contract at [api/datasets.yaml](https://nyc.apievangelist.com/api/datasets.yaml): both dataset kinds, filters, paging, the generated JSON Schemas, keyless access to the catalog and schemas, and the problem responses. The live catalog, schema and 401 responses validate against it.

## 2026-12-21 — The data first: every Open Data dataset and the low-hanging fruit, as a weekly cache

The mirror no longer holds only the datasets the designed operations use. It now syncs every NYC Open Data dataset under 10 million rows (2,348, up from 418) and every table an agency publishes outside Open Data with more than 10 rows: 1,130 sheets and tables from 203 agency spreadsheets and web pages, the low-hanging fruit the assessment found. Each one is served raw at `/datasets/<id>`, with a generated JSON Schema at `/datasets/<id>/schema` and a keyless catalog at `/datasets`. Fourteen fruit sources failed to fetch (eight dead links); they stay listed as findings in `data/fruit-datasets.json`. The 78 datasets over 10 million rows load in later staged runs.

## 2026-12-21 — The site catches up with the live API

The home page, strategy, README, roadmap, references and the housing, research, commons and synthesis pages now describe what runs today: 487 read operations served live across 73 agencies, with Agent Skills that call them. The MCP definitions are labelled as designs. Every live domain's README links its Live API tab, the method's last step is now "Serve + skills", and the agency count reads 79 throughout.

## 2026-12-21 — The NYC API goes live

### Added
- **api.nyc.apievangelist.com**: 487 read operations across 73 agencies, served from a weekly Parquet mirror of NYC Open Data through the API Commons line. 284 fully bound, 203 partial (unbound fields return null). Free key via GitHub sign-in at `/keys`, 1 call a second and 1,000 a day; without a key only the index, route lists and sync log answer.
- `/api/`: the API's page on this site: getting a key, limits, response shape, paging, errors, and every agency's route count.
- **Live API tab** on every domain page: each route, bound or partial, its source datasets, and a contract-tested example call where one exists.

### Changed
- High-volume for-hire trips (`u253-aew4`, 232.5M rows) are mirrored as daily totals by company and pickup zone (188,335 rows) at `/tlc/trip-records/daily-totals`. DOF property tax bills (`scjx-j6np`) keep only the latest quarterly extract (2026-11-15, 6.8M rows).
- The footer no longer says the APIs are artifacts only. The MCP servers still are.

## 2026-12-18 — December refresh + nine new domains (70 → 79)

### Added — Refresh and coverage
- `REFRESH-2026-12.md`: Open Data supply vs 311 demand, Jul 18–Dec 17 2026 vs 2025. Encampment complaints re-routed NYPD → DHS in Oct 2026; 311 complaint-type renames documented.
- `COVERAGE.md`: coverage checked against the Nov 2026 financial plan (`sqmu-2ixd`) and every Open Data publisher.
- `STORIES.md`: the story queue, two a day. Blog post: *The Month 311 Stopped Sending Encampments to the Police*.

### Added — Nine domains
- **ocs** Office of Community Safety (*converge*). New in 2026; no Open Data of its own; four absorbed offices on four web stacks. Net-new `SupportRequest`.
- **dop** Department of Probation (*refresh*). 14 of 18 datasets monthly; directory frozen 2017. Net-new `NeonVolunteerOffer`.
- **omb** Office of Management & Budget (*structure*). 79 hand-loaded datasets; budget releases as PDFs. Net-new `CommunityBoardBudgetRequest`.
- **mocs** Mayor's Office of Contract Services (*unbundle*). PASSPort Public ships solicitations/vendors/contracts as daily JS arrays, not data; PASSPort runs on Ivalua. Net-new `ProposalSubmission`.
- **mocej** Climate & Environmental Justice (*curate*). 41 of 46 assets stale; LL84/LL97 filing now at DOB. Net-new `EJPlanComment`.
- **ops** Mayor's Office of Operations (*measure*). MMR indicator dataset (836,746 rows, 56 agency codes) maps to 46 project domains. Net-new `CustomerServiceFeedback`.
- **nycopportunity** NYC Opportunity (*open*). Benefits Screening API live but account-gated; poverty measure ends 2018. Net-new `ScreeningReferral`.
- **endgbv** Domestic & Gender-Based Violence (*reconcile*). Live HOPE directory vs 2019 Open Data copy; survivor-safe design. Net-new `ProviderListingSubmission`.
- **communityboards** 59 Community Boards (*federate*). At least five web platforms; no board-owned data; no ULURP vote dataset. Net-new `BoardMembershipApplication`.
- Regenerated manifest, scorecard, inventories, schemas, commons, analysis, standards, experience (781 paths), overlays, gateway (79 agencies), SEO.
- QA re-run across all 79: **78 high confidence, 1 flag** (ACS dataset `9hyh-zkx9` withdrawn from Open Data, now 403). Public Advocate site, down in July, is back. Fixed QA primary URLs for ACS and DCP (nyc.gov now needs `/index.page`; DCP was resolving to its asset CDN).


## 2026-07-16

### Added — Three domains + cross-agency housing chain
- 2026-07-16 — added hdc, pdc, moer (67→70 domains); added cross-agency Arazzo workflow + housing brief.

## 2026-07-13

### Added — Batch of ten domains (parallel)
- Ran the full 7-step method against ten more agencies in parallel, each in its own folder: **DOB, HPD, DOT, DOHMH, DSNY, NYPD, TLC, DCP, Comptroller, NYCHA**. Total assessed: **15 domains** (~1,700 Open Data assets mapped, 95 JSON Schemas, 142 MCP tools).
- **Taxonomy expanded** with new verbs — Transact (DOB, DOHMH), Expose (HPD, DSNY, NYPD), Unify (DOT), Operationalize (TLC), Anchor (DCP), Consolidate & Own (Comptroller), Unlock (NYCHA) — all clustering on one **meta-finding: the reporting data is open; the service/transaction layer is missing, hidden, or vendor-locked.**
- Notables: HPD already runs a private owned REST API (WSO2); DSNY/NYPD run live undocumented backends; Comptroller's **Checkbook NYC** is a live keyless XML API; DCP is the **geography anchor** for the planned `nyc-commons`. DOB confirms "the real legacy surface is the `aNNN-*` app layer." Across all 15, the write API is absent in 14/15 and agent-readiness is 0/15.
- Net-new write objects: `PermitApplication`, `HousingLotteryApplication`, `StreetWorkPermit`, `VitalRecordRequest`, `BulkPickupRequest`, `PoliceReportRequest`, `LicenseApplication`, `ClaimFiling`, `WorkOrder`.
- Manifest generator (`scripts/build-manifest.py`) extended to 15; manifest regenerated; scorecard, SYNTHESIS (new "batch of ten" section), home page, and synthesis page updated to fifteen domains.

### Added — Roadmap
- `ROADMAP.md` — near/soon/later plan led by **`nyc-commons`** (factor the recurring geography spine — Borough, Community Board, Council District, Census Tract/NTA, BBL/BIN — into one shared schema set every domain `$ref`s), plus cross-domain identity (`Address`/`Place`), more domains, open-standards conformance, an APIs.json registry, and a reference implementation. Added to site nav.

### Added — Domain 5: NYC311 (portal.311.nyc.gov)
- Full method run. **Fifth distinct platform: Microsoft Dynamics 365** (Power Apps Portals on Azure).
- Findings: the 311 dataset (`erm2-nwe9`) is the **most-used in the project** (1.26M views, 590k downloads); a real **API gateway exists** (`api.nyc.gov`, Azure APIM — GeoClient, key-gated); but the **Open311 (GeoReport v2) standard NYC once ran is retired**, and the service is a vendor CRM with no public write API. **Five-for-five** on the universal write-API gap.
- Artifacts: assessment + inventories + crosswalk (incl. `erm2-nwe9`→Open311 field mapping); **Open311-aligned** JSON Schemas (`service-request`, `service-type`, `service-definition`, `agency`); **OpenAPI** reviving Open311 GeoReport v2 (6 paths / 7 ops); **MCP** (6 tools). Net-new: `ServiceRequest` (revive Open311 `POST /requests`).
- Established the **fifth verb: Standardize**. Manifest regenerated (via new `scripts/build-manifest.py`); scorecard, synthesis, and home page updated to five domains.

### Added — Cross-domain synthesis
- `SYNTHESIS.md` — the project-level analysis: the four-verb diagnostic taxonomy (Replatform · Reclaim · Consolidate & Own · Digitize), **eight cross-cutting findings** (no shared API layer; website vs. open data as two worlds; uneven Open Data inversely related to stakes; a universal un-API'd citizen write-workflow; pervasive uncoordinated vendor outsourcing; zero agent-readiness; a recurring shared geography spine; per-domain join keys with no cross-domain identity), a **7-dimension maturity scorecard**, and a **NYC API playbook** (shared `nyc-commons` schemas, the three-contract chain, prioritize write workflows, agent-native by default, own vendor-held records, register everything, connect data to the front door).
- `data/scorecard.json` — per-domain maturity scores (0–3) with reasoning.
- `synthesis.html` — interactive page: verb cards, an at-a-glance **maturity heatmap** (hover for reasoning), the four net-new write objects, the shared geography spine, and the eight findings. Added to nav and the home page.

### Added — Explorable GitHub Pages site
- Built a self-contained, data-driven static site (no build step) to explore every artifact, intended for **nyc.apievangelist.com**.
  - `index.html` — project overview: thesis, cross-domain stats, four-verb pattern table, the seven-step method, domain cards, and the domains-inventory summary.
  - `domain.html` — per-domain explorer with tabs: Overview, **interactive Fruit index** (filter by coverage/search), APIs & tech, **searchable Open Data index**, **Schemas browser** (renders each JSON Schema), OpenAPI operations, MCP tools, and Documents.
  - `docs.html` — in-browser Markdown viewer (renders any repo `.md`, incl. this changelog); dependency-free renderer with table support.
  - `data/manifest.json` — generated from the repo artifacts so the site stays accurate as domains are added.
  - `assets/style.css`, `assets/app.js` — responsive, light/dark, brand-blue; zero external dependencies.
  - `CNAME`, `.nojekyll` for GitHub Pages custom-domain hosting.
- Added this `CHANGELOG.md`.

### Added — Domain 4: vote.nyc (NYC Board of Elections)
- Full method run. **Fourth distinct platform: Drupal 9** (JSON:API disabled — no site API), Cloudflare/Varnish, New Relic.
- Finding: the **least-modernized** domain — only **2** Open Data assets (poll sites); election **results, candidates, and contests are PDF-only** plus a legacy viewer (`enr.boenyc.gov`); ballot request/tracking siloed in `requestballot.vote.nyc`.
- Artifacts: `low-hanging-fruit.md`, `fruit.json`, `tech-stack.md`, `apis-observed.md`, `crosswalk.md`, `opendata-boeny.md/json`; **7 JSON Schemas** (`poll-site`, `election-district`, `election`, `contest`, `candidate`, `election-result`, `ballot-request` — several **aspirational**, defining data that doesn't exist yet); **OpenAPI** (10 paths / 11 ops); **MCP** (7 tools). Net-new: `BallotRequest`.
- Established the **fourth verb: Digitize**.

### Added — Domain 3: council.nyc.gov (NYC Council)
- Full method run. **Third distinct platform: WordPress on WP Engine.**
- Finding: the **most API-covered** domain — three existing APIs (vendor **Legistar Web API**, open **WordPress REST API**, **Socrata SODA** / 11 NYCC datasets), none owned/unified/agent-native.
- Artifacts: assessment + inventories + crosswalk; **7 JSON Schemas** (`council-member`, `district`, `committee`, `legislation`, `meeting`, `discretionary-funding`, `testimony-registration`); **OpenAPI** (14 paths / 15 ops); **MCP** (10 tools). Net-new: `TestimonyRegistration`.
- Established the **third verb: Consolidate & Own**.

### Added — Domain 2: schools.nyc.gov (NYC Public Schools / DOE)
- Full method run. **Second distinct platform: Progress Sitefinity (.NET).**
- Finding: 638 DOE Open Data assets (incl. 462-column directories); site **search rented to a vendor (HawkSearch)** and school pages driven by a hidden, robots-blocked internal `/CustomApi`. DBN is the join key.
- Artifacts: assessment + crosswalk; **6 JSON Schemas** (`school`, `school-demographics`, `calendar-event`, `test-result`, `enrollment-application`, `_common`); **OpenAPI** (9 paths / 11 ops); **MCP** (9 tools). Net-new: `EnrollmentApplication`.
- Established the **second verb: Reclaim**, and introduced two new standard method steps: **Technology & vendor inventory** and **APIs-observed inventory** (later back-filled to Parks).

### Added — Domain 1: nycgovparks.org (NYC Parks & Recreation)
- First full assessment. Platform: legacy **Smarty 2.6.2 / jQuery (PHP)** behind nginx + CloudFront; one modern island (the Next.js **Tree Map**).
- Low-hanging-fruit index: ~1,700 parks, ~42 facility directories (up to 1,275 rows), Capital Project Tracker, events, Historical Signs DB, Tree Map.
- **Open Data crosswalk** — the reframe: **237 DPR assets** already exist as machine-readable twins (27 of ~40 fruit items matched), just unlinked from the site. Sharpened the project thesis.
- Artifacts: `low-hanging-fruit.md`, `fruit.json`, `crosswalk.md`, `opendata-parks.md/json`; **7 JSON Schemas** (`park`, `facility`, `capital-project`, `event`, `monument`, `tree`, `permit-application`); **OpenAPI** (15 paths / 17 ops); **MCP** (15 tools). Net-new: `PermitApplication`.
- Back-filled `tech-stack.md` + `apis-observed.md` for parity with later domains.
- Established the **first verb: Replatform**.

### Added — Project activation & framing
- Cloned **api-evangelist/nyc** into `new-york/nyc/`; moved all work out of `research/` (removed `research/nyc-modernization/`).
- Root `README.md` frames the thesis: **not another data-liberation project.** 2010–2018 open data (Socrata, Obama-era, NYC Open Data law) only partially worked; this is step two — unify, productize, complete write workflows, expose via MCP. "Make the city programmable."
- Adopted the **design-first artifact chain**: individual JSON Schema per object → OpenAPI that `$ref`s them → MCP server that maps to the same operations. APIs/MCP are **design artifacts, not deployments**.

### Added — Inventory & scope
- `domains.md` — inventory of **~85 distinct NYC government domains/subdomains** across 11 categories (umbrella, open-data/API, mayoral agencies, elected offices, public authorities, libraries, community boards, app hosts, and adjacent state/regional). Noted the true surface is larger (~100 agencies mostly under `nyc.gov/site/*` paths + hundreds of `aNNN-*.nyc.gov` app hosts).

---

### Conventions
- **Verbs:** each domain gets a one-word modernization verb capturing its dominant gap — Replatform · Reclaim · Consolidate & Own · Digitize.
- **Per-domain method (7 steps):** assess → tech/vendor inventory → APIs-observed → Open Data crosswalk → JSON Schema per object → OpenAPI → MCP.
- **Status:** all APIs and MCP servers are design-first artifacts; nothing is deployed.
