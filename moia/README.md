# moia — Low-Hanging Fruit Assessment

Domain in the [NYC Exploration](../README.md) project. An outside-in [low-hanging-fruit assessment](https://apievangelist.com/2016/04/13/formalizing-my-approach-to-identifying-the-low-hanging-api-fruit/) of the **Mayor's Office of Immigrant Affairs (MOIA)**, the office behind the City's free immigration legal help (the MOIA Immigration Legal Support Centers, formerly ActionNYC, and the Immigration Legal Support Hotline), Know Your Rights outreach, citywide language access oversight under Local Law 30, and We Speak NYC. It is taken through the full design-first method: assessment → tech/vendor inventory → APIs-observed → Open Data crosswalk → JSON Schemas → OpenAPI → MCP artifact.

## Files

- [low-hanging-fruit.md](low-hanging-fruit.md) / [fruit.json](fruit.json): the fruit index. The two CSVs behind MOIA's search widgets, the Legal Support Centers flyers, the Local Law 30 report, the We Speak NYC class list, the hotline and forms, the two Open Data datasets, and the two net-new writes.
- [tech-stack.md](tech-stack.md): technology & vendor inventory. NYC.gov **Livesite** behind Akamai/Dynatrace/Webtrends, with **PapaParse** reading CSVs in the browser. **WordPress + LearnDash on WP Engine/Cloudflare** for We Speak NYC. Intake on nyc-mailform, Microsoft Forms, an a002-irm ASP.NET app and a partner's Airtable form.
- [apis-observed.md](apis-observed.md): **two undocumented CSV endpoints**, a page-embedded JSON class list, and **Socrata SODA** with two datasets frozen since 2020–2021.
- [crosswalk.md](crosswalk.md): fruit ↔ APIs ↔ Open Data (2 MOIA datasets, plus NYC Opportunity's Benefits Platform, OTI's 311 Interpreter Wait Time and HRA's IDNYC counts).
- [opendata-moia.md](opendata-moia.md) / [opendata-moia.json](opendata-moia.json): both MOIA Open Data assets with row counts, staleness and column schemas, and the MOIA-relevant datasets other agencies own.
- [schemas/](schemas/): individual JSON Schema per object: `legal-support-center` · `immigrant-serving-organization` · `moia-program` · `english-class` · `language-access-coordinator` · `language-access-agency-report` · `interpreter-wait-time` · `interpretation-request` · `kyr-engagement` · `legal-screening-request` · `outreach-event-request` (+ shared `_common`).
- [openapi/moia.yaml](openapi/moia.yaml): OpenAPI 3.1 contract `$ref`ing each object (12 paths / 13 operations).
- [mcp/moia-mcp.json](mcp/moia-mcp.json): design-first MCP server definition (13 agent tools; artifact, not a deployment).
- [bindings.json](bindings.json): each read operation bound to its Open Data source (3 bound, 2 partial, 6 no-source, 2 write).

## What was found

MOIA **keeps** current data. It just doesn't **publish** it as data:

1. **The live tables are CSV files that only MOIA's own pages read.** The Directory of Immigrant Serving Organizations runs on `assets/immigrants/data/immigrant-serving-organizations.csv`: **1,792** rows, **1,755** distinct names, Last-Modified **2026-12-11**. It covers 39 service categories (941 rows Food Pantry, 354 Immigration Legal Services) and 109 languages. The citywide Language Access Coordinator search runs on a second CSV with **50** coordinators across 46 agency names. Neither is on Open Data, and neither has an ID column. The directory's `City/Borough` field has 46 values, including 66 rows outside NYC.
2. **The Open Data copy stopped in the pandemic.** There are **2** MOIA assets. `mcti-yg8i` (In-person Interpretation Service Requests: 364 rows, 226 requests, 27 languages, 2017–2019) was last updated **2020-02-06**, **2,518** days ago. `pnpe-ubtz` (Hard to Reach Know Your Rights Engagements: 235 events, 4,382 attendees, 2019-07 → 2020-06) was last updated **2021-01-08**, **2,181** days ago. Both promise "Annually"; both are `Automation: No`.
3. **Free legal help is a phone number and a PDF.** The **33** Legal Support Center sites are listed only in a Canva flyer (2026-01-26), one of **55** flyer PDFs (all-locations plus four borough editions, 11 languages each). The hotline, 800-354-0365, "does not provide legal services directly and they do not schedule callers for appointments". The old `/site/actionnyc/` page is a redirect stub to a retired path. Detention-case intake (RRLC) is a partner's Airtable form.
4. **Language access is measured citywide and published as a PDF.** The FY26 Local Law 30 report (145 pages, 2026-12-15) gives the same table for each of **45** agencies. Citywide: more than **1,632,882** telephonic interpretations, **44,187** in-person/remote interpretations, **3,322** translations, and **150** complaints plus 65 requests via 311. A search of 311 data (`erm2-nwe9`) found **0** rows with a language access complaint type or descriptor. OTI's 311 Interpreter Wait Time (**1,070,123** calls) is the only live citywide feed.
5. **Programs are scattered across platforms.** We Speak NYC (WordPress + LearnDash) embeds its **75** in-person classes as JSON in one page. Volunteer and host sign-ups run on an a002-irm ASP.NET app, and outreach requests on Microsoft Forms. NYC Opportunity's Benefits Platform (`kvhd-5fmu`) carries just **2** MOIA programs, with the agency name spelled two ways.

**The gap here is publication, not collection.** Someone asking an agent "where can I get free immigration legal help in Bangla near me?" or "who handles language access at DOB?" has nothing to call. MOIA already maintains the answer to both questions.

**Reframe (vs. the earlier domains):**

| | HPD | MOME | NYC Service | OSE | **MOIA** |
|---|---|---|---|---|---|
| Platform | Angular SPA over a private owned REST API | Livesite + ASP.NET E-Apply | HandsOn Connect over Salesforce | Livesite + Salesforce Experience Cloud portal | **Livesite with CSV-fed JS widgets; WordPress (We Speak NYC); Microsoft Forms, ASP.NET, Airtable; a phone hotline** |
| Core problem | owned API, not published | output open, intake locked | whole domain rented, copy frozen | registry open, verification partner-only | **current data kept as CSV/PDF files, Open Data frozen since 2020; legal help phone-only** |
| Modernization verb | **expose** | **greenlight** | **reclaim** | **expose** | **publish** |

The verb is new on purpose. Nothing here is hidden behind a vendor or a private API. MOIA's tables already sit on nyc.gov as public files. Publishing them to Open Data, with an ID column, a data dictionary and a refresh schedule, is the whole first step.

## Reverse-engineered entities

`LegalSupportCenter` · `ImmigrantServingOrganization` · `MoiaProgram` · `EnglishClass` · `LanguageAccessCoordinator` · `LanguageAccessAgencyReport` · `InterpreterWaitTime` (OTI's) · `InterpretationRequest` · `KnowYourRightsEngagement` · `LegalScreeningRequest` (net-new write) · `OutreachEventRequest` (net-new write). Join keys are weak. No MOIA source has BBL, BIN or the geography spine. Agencies join by **acronym** (coordinator CSV ↔ LL30 report ↔ the rest of this project), places by **ZIP + borough**, and only We Speak NYC classes carry coordinates.

Adjacent domains: IDNYC is HRA's (`rtmc-bhid`, see [../hra/](../hra/)); the Benefits Platform is NYC Opportunity's ([../nycopportunity/](../nycopportunity/)); the worker-rights complaint MOIA links to is DCWP's ([../dcwp/](../dcwp/)); 311 is [../nyc311/](../nyc311/).

## Method & caveats

This was an outside-in crawl (browser UA, about 1 request/second; `Crawl-delay: 10` honored on We Speak NYC), about 110 requests to MOIA and partner hosts, plus about 40 Socrata API calls. On nyc.gov I fetched 90 MOIA URLs (89 returned 200; one press-release link contains a literal space), the legacy ActionNYC page, the two widget scripts, the two CSVs, the all-locations English LSC flyer and the FY26 LL30 report, plus HEAD requests on two more PDFs. On We Speak NYC I fetched the home page, the class finder, robots.txt and `/wp-json/wp/v2/types`. I opened one a002-irm registration page. **No form was submitted, no hotline was called, no account was created.**

Not verified:
- **Who staffs the hotline** and how calls are routed to providers. The site does not say.
- **The interpretation vendor** named in `mcti-yg8i`'s description ("MOIA contracts with a vendor"), which is unnamed.
- **Owners of the two Microsoft Forms** (different tenant prefixes) and the **RRLC Airtable** form. I did not open the forms themselves.
- **Local Law 228 quarterly reports** (12 PDFs) were not downloaded; their contents are not characterized.
- The **other 54 flyer PDFs**. Only the English all-locations edition was parsed. Borough editions may list sites differently.
- The per-agency LL30 figures. Only the citywide snapshot and the 311 lines were read from the report; `language-access-agency-report` is modeled on the report's table headings.
- Whether 311 records language access complaints under a type my search missed. The LL30 report says complaints come through 311, but `erm2-nwe9` shows no matching type or descriptor.
- The `legal-screening-request` schema is a design built from the published eligibility rules and the hotline description, not from any intake form. It deliberately omits immigration status, country of origin and case numbers.

The Open Data label was verified via the Socrata Discovery API (`Dataset-Information_Agency=Mayor's Office of Immigrant Affairs (MOIA)` → 2 assets, no `href`/file assets). Row counts and distributions come from full SODA pulls, and columns from `/api/views/<id>.json`. CSV and flyer counts come from parsing the files. This assessment describes what the City publishes; it makes no claims about immigration enforcement or policy.

## Status & next

- **Done (2026-12-29):** assessment ✅ · tech/vendor inventory ✅ · APIs-observed ✅ · Open Data crosswalk (2 datasets + 5 others') ✅ · JSON Schemas (11 + common) ✅ · OpenAPI 3.1 (12 paths/13 ops) ✅ · MCP artifact (13 tools) ✅ · bindings ✅.
- **Next:** ask MOIA to publish the two CSVs to Open Data as they are, and flip `listImmigrantServingOrganizations` and `listLanguageAccessCoordinators` to bound. Then extract the 45-row LL30 table and the 33-row Legal Support Center list as candidate datasets. Then refresh `mcti-yg8i` / `pnpe-ubtz`, or mark them Historical. Then write an example implementation of `request_legal_screening` that keeps requester data out of every published surface.
