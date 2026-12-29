# Low-Hanging Fruit Index — NYC Service

**Agency:** NYC Service (Mayor's Office — volunteer service)
**Assessed:** 2026-12-29
**Method:** Outside-in crawl (browser UA, paced ~1 request/second). `www.nycservice.org/robots.txt` returns 404, so no crawl rules are published. The nyc.gov presence is retired: `nyc.gov/site/nycservice/index.page` returns **404**, and `nyc.gov/nycservice` lands on a legacy `/html/mvc/html/nycservice/nycservice.shtml` stub that meta-refreshes (through `/html/nycservice/home.html`) to **www.nycservice.org**. That site is a **HandsOn Connect** deployment (`<meta name="generator" content="HandsOn Connect">`, assets on `cdn0.handsonconnect.org`, `site_1190`, affiliate `0303`): an ASP.NET MVC front end over **Salesforce**. I called the site's own search endpoint once per search block to measure live listings, and verified the NYC Open Data agency label `NYC Service` via the Socrata Discovery API (6 assets).

Companion artifacts: [tech-stack.md](tech-stack.md), [apis-observed.md](apis-observed.md), [crosswalk.md](crosswalk.md), [opendata-nycservice.md](opendata-nycservice.md).

## Headline findings

1. **NYC Service has left nyc.gov.** The agency site is gone (404). What remains on nyc.gov is a redirect stub; everything NYC Service does publicly runs on a rented volunteer-management platform at `www.nycservice.org`.
2. **The live data is rich and only reachable through the vendor.** The site's search endpoint (`POST /search/RetrieveFirstLoadForListingInSearch`) returned **204 live occurrences**, with facets naming **84 organizations**, 29 issue areas, 13 populations served and 10 activity types. Every record is keyed on a Salesforce ID (`a1q…` for occurrences, `001…` for organizations).
3. **The city's own copy is frozen.** All 6 `NYC Service` Open Data assets are historical: the opportunity feeds were last updated **2018-07-27** (`bquu-z2ht`, 665 rows, every `created_date` in 2011) and **2019-10-04** (`shpd-5q9m`, 460 rows). None is automated. In `shpd-5q9m` the column labels are shifted: `opportunity_id` holds the title and `content_id` holds the description.
4. **The registration forms publish the Salesforce schema.** The volunteer form maps **43** fields to `Contact` and the organization form **39** fields to `Account`, in hidden `sf_object` / `sf_field` inputs, including `LLSHOC__` managed-package fields.

> **Reframe:** Parks = *replatform*; DOE = *reclaim* rented search; Council = *consolidate + own*; NYCHA = *unlock* a CRM; MOME = *greenlight* the intake. **NYC Service = reclaim the matching data.** This is DOE's pattern again, only more complete. The volunteer-matching data of record lives in a vendor's Salesforce org. The city publishes a stale export of it, and there is no owned contract for either the listings or the sign-up.

## The fruit

| # | Name | Entity | Where the data lives | Open Data twin |
|---|---|---|---|---|
| 1 | Volunteer opportunity search (204 live) | `VolunteerOpportunity` | HandsOn Connect JSON (vendor-internal) | 🟡 stale (`shpd-5q9m` 2019, `bquu-z2ht` 2018) |
| 2 | Opportunity detail page | `VolunteerOpportunity` | HandsOn Connect HTML | ❌ gap (no live key published) |
| 3 | Organization profile | `PartnerOrganization` | HandsOn Connect HTML | 🟡 stale (`i4kb-6ab6`, 162 rows, 2019) |
| 4 | Events calendar (6) / Youth Action Month (1) | `VolunteerOpportunity` | HandsOn Connect search blocks | ❌ gap |
| 5 | Reports library (24 documents) | `ServiceReport` | Salesforce Content Distribution | 🟡 2019 Volunteers Count only (`yunp-vs8g`, `72r6-mtgs`) |
| 6 | 2024 Survey of Volunteerism | `VolunteerismSurveyResult` | Open Data only | ✅ `irna-apch` (94,800 rows) |
| 7 | Volunteer registration (43 Contact fields) | `Volunteer` | HandsOn Connect form → Salesforce | ❌ gap (correctly never published) |
| 8 | Organization registration (39 Account fields) | `PartnerOrganization` | HandsOn Connect form → Salesforce | ❌ gap |
| 9 | Mentoring / in-kind opportunity pages | `VolunteerOpportunity` | HTML + form block | ❌ gap |
| 10 | **Sign up for an opportunity** | `VolunteerSignup` | HandsOn Connect (login + form) | ❌ **net-new** |

## APIs & vendors observed (see [apis-observed.md](apis-observed.md), [tech-stack.md](tech-stack.md))

- **HandsOn Connect search endpoints**: undocumented JSON (served as `text/html`) behind the listing pages. This is the only machine-readable way to reach the live data, and the city does not own it.
- **Salesforce**: the system of record (record IDs, `LLSHOC__` fields), and the host for the report library (`df2000001ms2meag.my.salesforce.com`).
- **Socrata SODA**: 6 NYC Service datasets, all historical.
- Vendor scripts: Google Analytics (4 property IDs), reCAPTCHA v3, ShareThis, Google Translate, SendGrid signup forms.

## Reverse-engineered entities

`VolunteerOpportunity` · `PartnerOrganization` · `VolunteerCount` (org-level 2019 count survey row) · `VolunteerismSurveyResult` (2024 survey crosstab row) · `ServiceReport` · `Volunteer` (registrant; never published) · `VolunteerSignup` (net-new write). Join keys: the **organization name** (the only key shared between Open Data and the live site) and the geography spine (**borough**, **community board**, **council district**, **NTA**, **BBL/BIN**) that every Open Data asset except the survey carries.

## Next

1. **JSON Schema** per entity, reconciling the HandsOn Connect listing fields with the Open Data columns ([schemas/](schemas/)). Done.
2. **OpenAPI** publishing opportunities, organizations, counts, survey and reports as clean resources, plus the net-new `POST /volunteer-signups` ([openapi/nycservice.yaml](openapi/nycservice.yaml)). Done.
3. **MCP** artifact: `find_volunteer_opportunities`, `get_volunteer_opportunity`, `find_historical_opportunities`, `find_partner_organizations`, `get_volunteer_counts`, `get_neighborhood_volunteer_counts`, `get_volunteerism_survey`, `find_nyc_service_reports`, `list_my_volunteer_signups`, `sign_up_to_volunteer` ([mcp/nycservice-mcp.json](mcp/nycservice-mcp.json)). Done.
