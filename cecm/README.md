# cecm — Low-Hanging Fruit Assessment

Domain in the [NYC Exploration](../README.md) project. An outside-in [low-hanging-fruit assessment](https://apievangelist.com/2016/04/13/formalizing-my-approach-to-identifying-the-low-hanging-api-fruit/) of the **Mayor's Office of Citywide Event Coordination and Management (CECM)** and its **Street Activity Permit Office (SAPO)**. CECM oversees event permitting across the City, coordinates the primary permitting agencies (SAPO, Parks, MOME, NYPD), and runs the Citywide Event Management System (CEMS), which connects them with support agencies, community boards and BIDs. SAPO issues permits for street festivals, block parties, farmers markets, plaza events and other activities on streets, sidewalks and pedestrian plazas under 50 RCNY Chapter 1. The domain is taken through the full design-first method: assessment → tech/vendor inventory → APIs-observed → Open Data crosswalk → JSON Schemas → OpenAPI → MCP artifact → bindings.

## Files

- [low-hanging-fruit.md](low-hanging-fruit.md) / [fruit.json](fruit.json): the fruit index. CECM's two Open Data datasets, CEMS Find Events and E-Apply, the rules, fees, deadlines and permit-type pages, the plaza CSV, community notices, the embargo memo, the Local Law 80 report, the contact form, the related Parks, DOT and 311 feeds, and the four net-new writes.
- [tech-stack.md](tech-stack.md): technology and vendor inventory. NYC.gov **Livesite** behind Akamai, Dynatrace and Webtrends; a **jQuery + PapaParse** plaza table over a static CSV; **CEMS** on **ASP.NET MVC 5.2 / IIS 10** with an undocumented JSON search; **CityPay** (nginx 1.19.5, Play); **nyc-mailform** with reCAPTCHA; Word-made PDFs and a wkhtmltopdf print of the rules.
- [apis-observed.md](apis-observed.md): **Socrata SODA** with two datasets, the CEMS **FindEvents** JSON, the **plazas.csv**, E-Apply, CityPay and the contact form.
- [crosswalk.md](crosswalk.md): fruit ↔ APIs ↔ Open Data (2 CECM datasets, plus Parks `c5vm-g2dk`, DOT `k5k6-6jex` and 311 `erm2-nwe9`).
- [opendata-cecm.md](opendata-cecm.md) / [opendata-cecm.json](opendata-cecm.json): the two CECM Open Data assets with row counts, freshness and column schemas, the overlap and gap test, cross-checks against CECM's own report, and the related feeds.
- [schemas/](schemas/): one JSON Schema per object: `permitted-event-occurrence` · `permit-area` · `pedestrian-plaza` · `street-fair-vendor-complaint` · `permit-application` · `permit-review` · `applicant-response` · `event-concern` · `event-type` · `community-notice` · `permit-embargo`, plus the shared `_common`, which `$ref`s nyc-commons for Borough, Coordinates, Address, BBL, BIN, GISPropNum and CouncilDistrict.
- [openapi/cecm.yaml](openapi/cecm.yaml): OpenAPI 3.1 contract that `$ref`s each object (15 paths / 17 operations).
- [mcp/cecm-mcp.json](mcp/cecm-mcp.json): design-first MCP server definition (17 agent tools; an artifact, not a deployment).
- [bindings.json](bindings.json): each read operation bound to its Open Data source (6 bound, 1 partial, 6 no-source, 4 write).

## What was found

CECM already runs the hub. What it keeps closed is the **meeting**:

1. **Every approved event reaches Open Data from CEMS automatically.** There are **2** CECM assets. `tvpp-9vvx` (NYC Permitted Event Information: 5,737 occurrences of 2,081 events) refreshes daily and was updated **2026-12-29**. `bkfu-528j` (Historical: 2,906,868 occurrences of 425,694 events since 2008) was last updated **2026-07-28**. They carry Parks, SAPO, NYPD parade, MOME, HRPT, Governors Island, EDC and BBP permits. The FY2026 Local Law 80 report's 23 Open Culture permits match the data exactly.
2. **Current plus historical is not everything.** The two sets share **2** row keys. The current set drops an occurrence once it ends, and the historical set stopped refreshing in late July despite "Automation: Yes". September to November 2026 holds 1,087 historical rows, against 83,520 a year earlier. Events approved since July that have already ended are in **neither** dataset.
3. **The event is not the row.** `event_id` repeats across occurrences (5,737 rows, 2,081 ids). `event_id` + start time is unique in both sets, and the bindings key item routes on it (`occurrenceId`). 26,082 historical rows end before they start.
4. **Everything before approval is behind a login or on paper.** Applications, community board and plaza partner recommendations and agency sign-offs live in CEMS (50 RCNY § 1-04). Boards notify applicants "in writing". Applicants answer, or appeal a SAPO denial, by letter within five business days. A resident cannot see a proposed street fair until it is permitted.
5. **Complaints lose the permit.** The FAQ sends event complaints to 311 or a mail form. 311 has no CECM or SAPO code; its only street-event category, "Street Fair Vendor" (2,574 since 2020), goes to DCWP and carries no `event_id`. The site's own facts also drift: 52 plazas on the plazas page, 90 in CECM's CSV, 93 at DOT. The Street Festival page limits applications to events held "in 2016", and the E-Apply login still shows 2021 COVID-19 limits.

**The gap here is the conversation, not the record.** An agent asked "what is permitted on my block this weekend?" can answer from Open Data, by community board and precinct. Asked "is anyone applying to close my street in June, and what did my community board say?" or "did my complaint about last month's street fair reach its permit?", it has nothing to read. Asked about an event that ran in October 2026, it finds no row.

**Reframe (vs. the earlier domains):**

| | HPD | MOIA | MOFP | MOECM | **CECM** |
|---|---|---|---|---|---|
| Platform | Angular SPA over a private owned REST API | Livesite with CSV-fed JS widgets | Livesite; four BI tools; ArcGIS food-help app | Livesite with a CSV-fed directory filter; PDF dashboards | **Livesite + CEMS (ASP.NET MVC) with an undocumented JSON search; CSV-fed plaza tables; CityPay** |
| Core problem | owned API, not published | current data kept as files, Open Data frozen | Open Data current but missing spend/origin | spend on Open Data, no ECM flag | **approved events on Open Data daily, but nothing before approval; historical feed stalled; complaints unlinked** |
| Modernization verb | **expose** | **publish** | **complete** | **flag** | **convene** |

## Reverse-engineered entities

`PermittedEventOccurrence` · `PermitArea` (Parks) · `PedestrianPlaza` (DOT) · `StreetFairVendorComplaint` (311/DCWP) · `EventType` · `CommunityNotice` · `PermitEmbargo` · `PermitApplication`, `PermitReview`, `ApplicantResponse`, `EventConcern` (net-new writes). CECM's own data has no address, BBL, BIN or coordinates. Events join on `event_id` (an event) and `occurrenceId` (a row), on `cemsid` to Parks areas, and on community board and precinct numbers.

Adjacent domains: Parks ([../nycgovparks.org/](../nycgovparks.org/)) issues most of the rows, and MOME ([../mome/](../mome/)) shares CEMS and already binds `tg4x-b46p` Film Permits. NYPD ([../nypd/](../nypd/)) issues parade and sound permits. DOT ([../dot/](../dot/)) owns the plazas and Open Streets. Community boards ([../communityboards/](../communityboards/)) review applications. DCWP ([../dcwp/](../dcwp/)) handles street fair vendor complaints, and 311 ([../nyc311/](../nyc311/)) takes the calls.

## Bindings and how they were checked

`bindings.json` binds 7 read operations to Open Data across 5 datasets (2 CECM, 1 Parks, 1 DOT, 1 311).

- **Columns.** Every column named in `id`, `fields` and `filters` was checked against `https://data.cityofnewyork.us/api/views/<id>.json`, using `scripts/verify-bindings.py`'s own `cols_named()` (0 unknown columns).
- **Rows.** Every row of `tvpp-9vvx` (5,737), `c5vm-g2dk` (3,370), `k5k6-6jex` (93) and the 311 "Street Fair Vendor" subset (2,574) went through the binding, plus a 200,000-row sample of `bkfu-528j` (four 50,000-row pages spread across `:id`, 2008-2026). Each was loaded into DuckDB and projected with the query Lambda's own `Source.value()` and `clean()` (handler imported with bytecode writing off; no shared files written).
- **Schemas.** The projected rows were validated against the object schemas with `jsonschema` (Draft 2020-12, nyc-commons `$ref`s resolved locally): **0 invalid rows** and 0 nulls in any required field, across 7 operations.
- **Enums.** Agency, event type (46 values), borough, street side and closure type map with `$column`/`$map`/`$default: null`. The maps come from server-side distinct counts over all 2,906,868 historical rows. No non-null source value fell to null.
- **Lists and objects.** Board, precinct and CEMS-id lists are `$split` into arrays, with "N/A" dropped. Timestamps are cast to local ISO date-times, ids and districts to integers, and acres and areas to numbers. The SAPO street segment and the 311 address are objects built with `$expr`.
- **Item routes.** `getEventOccurrence` keys on `occurrenceId`, unique in 5,737 of 5,737 rows (and `event_id` + start is unique over the full historical set server-side). `getStreetFairVendorComplaint` keys on `unique_key`, unique in 2,574 of 2,574 rows. Permit areas have no item route, because one `cemsid` repeats on 6 rows. Event-organizer contacts are not in the data and nothing is bound to them.

## Method & caveats

This was an outside-in crawl (browser UA, about 1 request/second). It covered 47 CECM pages (all 200), 4 PDFs, the CEMS Find Events and Login pages with their bundles, `plaza-table.js` and `plazas.csv`, a GET of CityPay, one Find Events JSON request (the one the page fires on load), and several dozen Socrata API calls. **No form was submitted, no login was attempted, no account was created.**

Could not verify:
- **What CEMS holds before approval.** The application fields, statuses, review records and how often boards recommend denial are all behind a login. `permit-application`, `permit-review` and `applicant-response` follow the process page and the rules.
- **Why `bkfu-528j` stopped on 2026-07-28**, and whether the refresh will resume. The ~80,000-occurrence size of the gap is an estimate from the 2025 months, not a count.
- **Why 26,082 historical rows end before they start** (13,876 in 2025). One sample suggests a time-zone or AM/PM shift; not confirmed.
- **The gap between "over 6,400" SAPO permits and 6,352 distinct SAPO events** for FY2026. Whether one permit can cover several `event_id`s, or the reverse, was not established.
- **Whether the NYC Street Closures map** (launched 2012, per the office history) is still live. It is not linked from the CECM pages fetched.
- **The newsletter's latest issue date** (19 PDFs listed; not opened), the 2012 MOU PDF, the per-plaza map PDFs, and the content of the 214-page permitting guide beyond its metadata.
- **CEMS's `GetEventById`** detail (not called) and Find Events' behaviour for other dates (one request only).
- **The 21 `plazas.csv` names that do not match DOT's `plazaname`** were not reconciled by hand.

The Open Data label was verified via the Socrata Discovery API (`Dataset-Information_Agency` = "Office of Citywide Event Coordination and Management (CECM)" → 2 assets; `bkfu-528j` has a null `attribution`). Row counts and distributions come from full SODA pulls and server-side aggregates, and columns from `/api/views/<id>.json`. Rule, fee and report figures come from `pdftotext` of the downloaded PDFs and the HTML pages.
