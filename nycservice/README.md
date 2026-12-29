# nycservice — Low-Hanging Fruit Assessment

Domain in the [NYC Exploration](../README.md) project. An outside-in [low-hanging-fruit assessment](https://apievangelist.com/2016/04/13/formalizing-my-approach-to-identifying-the-low-hanging-api-fruit/) of **NYC Service**, the Mayor's Office volunteer service office, through the full design-first method: assessment → tech/vendor inventory → APIs-observed → Open Data crosswalk → JSON Schemas → OpenAPI → MCP artifact.

## Files

- [low-hanging-fruit.md](low-hanging-fruit.md) / [fruit.json](fruit.json) — the fruit index: live opportunity search, organization profiles, events, the reports library, the volunteer and organization registration forms, and sign-up.
- [tech-stack.md](tech-stack.md) — technology & vendor inventory. The nyc.gov site is retired; **HandsOn Connect** (ASP.NET MVC over **Salesforce**) runs everything at www.nycservice.org.
- [apis-observed.md](apis-observed.md) — an **undocumented vendor search endpoint** serving the live data, compared with **Socrata SODA** serving stale exports.
- [crosswalk.md](crosswalk.md) — fruit ↔ APIs ↔ Open Data (6 datasets), separating disconnects from real gaps.
- [opendata-nycservice.md](opendata-nycservice.md) / [opendata-nycservice.json](opendata-nycservice.json) — all 6 NYC Service Open Data assets with row counts, staleness and column schemas.
- [schemas/](schemas/) — individual JSON Schema per object: `volunteer-opportunity` · `partner-organization` · `volunteer-count` · `volunteerism-survey-result` · `service-report` · `volunteer` · `volunteer-signup` (+ shared `_common`).
- [openapi/nycservice.yaml](openapi/nycservice.yaml) — OpenAPI 3.1 contract `$ref`ing each object (9 paths / 10 operations).
- [mcp/nycservice-mcp.json](mcp/nycservice-mcp.json) — design-first MCP server definition (10 agent tools; artifact, not a deployment).
- [bindings.json](bindings.json) — each read operation bound to its Open Data source (4 bound, 3 partial, 2 no-source, 1 write).

## What was found

NYC Service is a **rented domain**, and its open data is a **frozen copy** of what it rents:

1. **NYC Service has left nyc.gov.** `nyc.gov/site/nycservice/index.page` returns **404**. `nyc.gov/nycservice` is a chain of meta-refresh stubs that ends at **www.nycservice.org**, a **HandsOn Connect** site (site 1190, affiliate 0303): an ASP.NET MVC front end over a **Salesforce** org.
2. **The live data is rich and reachable only through the vendor.** The site's own search endpoint (`POST /search/RetrieveFirstLoadForListingInSearch`, JSON served as `text/html`) returned **204 live occurrences**, with facets naming **84 organizations**, 29 issue areas, 13 populations served and 10 activity types. Every record is keyed on a Salesforce ID.
3. **The city's copy stopped years ago.** There are **6** `NYC Service` Open Data assets and **0** are automated. The opportunity feeds were last updated **2018-07-27** (`bquu-z2ht`, 665 rows, all created in 2011) and **2019-10-04** (`shpd-5q9m`, 460 rows): **3,077** and **2,643** days stale. Two assets still promise "Every 6 months". In `shpd-5q9m` the labels are shifted: `opportunity_id` holds the title and `content_id` holds the description.
4. **The public forms expose the Salesforce schema.** Volunteer registration maps **43** fields to `Contact` and organization registration maps **39** to `Account` (hidden `sf_object` / `sf_field` inputs, `LLSHOC__` managed-package fields). The 24 reports are Salesforce Content Distribution links, not files.

**The gap here is ownership, not data.** A resident or agent asking "sign me up for a food-bank shift in the Bronx on Saturday" finds the data in a vendor's system, with no owned contract to read it and no API to sign up.

**Reframe (vs. the earlier domains):**

| | DOE | NYCHA | MOME | **NYC Service** |
|---|---|---|---|---|
| Platform | Sitefinity (.NET) | Livesite + Oracle Siebel | Livesite + ASP.NET E-Apply | **HandsOn Connect (ASP.NET MVC) over Salesforce; nyc.gov retired** |
| Core problem | search rented, backend hidden | data open, service layer locked in a CRM | output open, intake locked in a portal | **the whole domain rented; the Open Data copy frozen in 2018/2019** |
| Modernization verb | **reclaim** | **unlock** | **greenlight** | **reclaim** |

The verb is reused from DOE on purpose. DOE rented its *search*; NYC Service rents its *data of record*, and the remedy is the same: take back an owned contract and a live publication pipeline.

## Reverse-engineered entities

`VolunteerOpportunity` (live + historical) · `PartnerOrganization` · `VolunteerCount` (2019 Volunteers Count, org-level) · `VolunteerismSurveyResult` (2024 crosstab) · `ServiceReport` · `Volunteer` (registrant; never published) · `VolunteerSignup` (net-new write). Join keys: **organization name** (the only key shared between Open Data and the live site) and the geography spine (borough, community board, council district, census tract, NTA, BBL/BIN).

## Method & caveats

This was an outside-in crawl (browser UA, about 1 request/second). `www.nycservice.org/robots.txt` returns 404, so no rules are published. About 20 pages were fetched, plus the main JS bundle (6.0 MB) and three calls to the vendor search endpoint, one per search block (89499, 92590, 92617). The other vendor endpoints named in the JS (paging, calendar, organization browse) were **not** called. That means the live total of **84 organizations** is the facet count, not a full enumeration, and only the first 50 of 204 listings were inspected field by field. ASP.NET MVC is **inferred** from the antiforgery cookie and bundle/controller paths; there was no `X-Powered-By` header. Salesforce is evidenced by record-ID prefixes, `sf_object`/`sf_field` form inputs, the `LLSHOC__` namespace and the `my.salesforce.com` report host. The specific Salesforce edition or package version was not verified, and neither was who holds the HandsOn Connect contract. The sign-up workflow (statuses, waitlist, group handling) is inferred from listing fields (`Type`, `waitlistEnabled`, `VolunteersStillNeeded`) and JS names (`signUpVolunteerResponse`), not exercised behind login. No account was created. The report links were not downloaded past the Salesforce viewer page, so their file formats are unverified. The Open Data label was verified via the Socrata Discovery API (`Dataset-Information_Agency=NYC Service` → 6 assets, no `href`/file assets). Row counts come from SODA `count(*)` and columns from `/api/views/<id>.json`.

## Status & next

- **Done (2026-12-29):** assessment ✅ · tech/vendor inventory ✅ · APIs-observed ✅ · Open Data crosswalk (6 datasets) ✅ · JSON Schemas (7 + common) ✅ · OpenAPI 3.1 (9 paths/10 ops) ✅ · MCP artifact (10 tools) ✅ · bindings ✅.
- **Next:** a live export of HandsOn Connect occurrences and Accounts keyed on Salesforce IDs, so `listVolunteerOpportunities` can bind to current data. Then an example implementation of `sign_up_to_volunteer`.
