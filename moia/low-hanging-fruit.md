# Low-Hanging Fruit Index — Mayor's Office of Immigrant Affairs (MOIA)

**Agency:** Mayor's Office of Immigrant Affairs (MOIA): free immigration legal help (the MOIA Immigration Legal Support Centers, formerly ActionNYC, and the Immigration Legal Support Hotline), Know Your Rights outreach, citywide language access oversight under Local Law 30, and English learning (We Speak NYC)
**Assessed:** 2026-12-29
**Method:** Outside-in crawl (browser UA, paced ~1 request/second). `nyc.gov/robots.txt` disallows only `/html/misc/`; `wespeaknyc.cityofnewyork.us/robots.txt` asks `Crawl-delay: 10`, which I respected. I fetched 90 URLs under `nyc.gov/site/immigrants/`: the 19 pages linked from the home page, 25 second-level pages and 32 press releases. 89 returned 200; one press-release link has a literal space in its path and failed. I also fetched the old `/site/actionnyc/index.page`, which is now a meta-refresh stub. On the two search pages I found the JavaScript widgets and the **two CSV files** they parse in the browser, and downloaded both. I parsed the English all-locations Legal Support Centers flyer (Canva PDF) and the FY26 Local Law 30 report (145-page PDF). I fetched the We Speak NYC home and class-finder pages and parsed the JSON class array embedded in the page. I opened one a002-irm registration form page without submitting it. I verified the Open Data label `Mayor's Office of Immigrant Affairs (MOIA)` via the Socrata Discovery API (2 assets). Nothing was submitted, no hotline was called and no account was created.

Companion artifacts: [tech-stack.md](tech-stack.md), [apis-observed.md](apis-observed.md), [crosswalk.md](crosswalk.md), [opendata-moia.md](opendata-moia.md).

## Headline findings

1. **MOIA's live tables are CSV files that only its own pages read.** The "Directory of Immigrant Serving Organizations" search runs on `assets/immigrants/data/immigrant-serving-organizations.csv`: **1,792** rows, **1,755** distinct names, Last-Modified **2026-12-11**. It covers 39 service categories (941 rows tagged Food Pantry, 354 Immigration Legal Services) and 109 languages. The citywide Language Access Coordinator search runs on `language-access-coordinators.csv`: **50** coordinators across 46 agency names. Neither file is on Open Data, and neither has an ID column.
2. **The Open Data copy stopped in 2020.** MOIA has **2** datasets. `mcti-yg8i` (In-person Interpretation Service Requests, 364 rows, 2017–2019) was last updated **2020-02-06**, **2,518** days ago. `pnpe-ubtz` (Hard to Reach Know Your Rights Engagements, 235 events, 4,382 attendees, 2019-07 → 2020-06) was last updated **2021-01-08**, **2,181** days ago. Both say "Annually" and `Automation: No`.
3. **Free legal help is a phone number and a PDF.** The Legal Support Centers are listed only in Canva flyers: **33** sites in the English all-locations edition (2026-01-26), and **55** flyer PDFs in all (all-locations plus four borough editions, 11 languages each). The hotline (800-354-0365, or 311 "Immigration Legal") "does not provide legal services directly and they do not schedule callers for appointments". Eligibility is NYC residence and household income under 200% of the Federal Poverty Level.
4. **The city's language access numbers are compiled by MOIA and published as a PDF.** The FY26 Local Law 30 report (145 pages, created 2026-12-15) covers **45** agencies: more than **1,632,882** telephonic interpretations, **44,187** in-person/remote interpretations, **3,322** translations, and **150** language access complaints plus 65 requests via 311. It has one table per agency, all in the same shape. Four agencies publish their own interpretation logs on Open Data. The rollup is not on Open Data.

> **Reframe:** HPD = *expose* a private owned API; MOME = *greenlight* the intake; NYC Service = *reclaim* rented data; OSE = *expose* the verification. **MOIA = publish what it already keeps.** The directory and the coordinator list are maintained, current and city-owned. They already sit on nyc.gov as CSV, one step from Open Data and an API. The legal-help sites and the LL30 metrics are one table each, kept as PDFs.

## The fruit

| # | Name | Entity | Where the data lives | Open Data twin |
|---|---|---|---|---|
| 1 | Immigrant Serving Organizations directory (CSV, 1,792 rows) | `ImmigrantServingOrganization` | nyc.gov static CSV behind a JS search | ❌ gap (CSV not on Open Data) |
| 2 | Directory search page + 4 PDF directories | `ImmigrantServingOrganization` | nyc.gov HTML/PDF | ❌ gap |
| 3 | Language Access Coordinators (CSV, 50 rows) | `LanguageAccessCoordinator` | nyc.gov static CSV behind a JS search | ❌ gap |
| 4 | Local Law 30 report FY26 (145 pp, 45 agencies) | `LanguageAccessAgencyReport` | PDF | ❌ gap (others' agency logs only) |
| 5 | Local Law 228 quarterly reports (12 PDFs) · LL6 · LL13 | — | PDF | ❌ not characterized |
| 6 | Legal Support Centers flyer, all locations (33 sites) | `LegalSupportCenter` | Canva PDF × 55 | 🟡 `kvhd-5fmu` has the program, not the sites |
| 7 | Legal Support Centers page (eligibility, services) | `LegalSupportCenter` | nyc.gov HTML | 🟡 `kvhd-5fmu` row `P119en` |
| 8 | Haitian Response Initiative providers | `LegalSupportCenter` | nyc.gov HTML blocks | ❌ gap |
| 9 | Immigration Legal Support Hotline | `LegalScreeningRequest` | phone | ❌ gap |
| 10 | Rapid Response Legal Collaborative intake | `LegalScreeningRequest` | partner Airtable form | ❌ gap |
| 11 | We Speak NYC in-person classes (75) | `EnglishClass` | JSON inline in a WordPress page | 🟡 `kvhd-5fmu` row `P121en` (program only) |
| 12 | In-person interpretation requests | `InterpretationRequest` | — | ✅ `mcti-yg8i` (frozen 2020) |
| 13 | Know Your Rights engagements / Immigrant Rights Workshops | `KnowYourRightsEngagement` | HTML partner list | ✅ `pnpe-ubtz` (frozen 2021) |
| 14 | Request a MOIA representative | `OutreachEventRequest` | Microsoft Form | ❌ gap |
| 15 | Volunteer, media, commissioner, disability forms | — | nyc-mailform | — (correctly private) |
| 16 | English class volunteer / host forms | — | a002-irm ASP.NET | — |
| 17 | Annual reports, fact sheets, Immigration Court 101, asylum guide | — | PDF (747 PDFs linked across the crawl) | — |
| 18 | Get Identification (IDNYC) | — | cross-link to HRA | ✅ `rtmc-bhid` (HRA, [../hra/](../hra/)) |
| 19 | Language access complaint | — | 311 KA-02630 | ❌ no distinct type found in `erm2-nwe9` |
| 20 | **Request a free immigration legal screening** | `LegalScreeningRequest` | phone | ❌ **net-new** |
| 21 | **Invite MOIA to an event** | `OutreachEventRequest` | Microsoft Form | ❌ **net-new** |

## APIs & vendors observed (see [apis-observed.md](apis-observed.md), [tech-stack.md](tech-stack.md))

- **Two undocumented CSV endpoints** on `www.nyc.gov/assets/immigrants/data/`, parsed in the browser with **PapaParse**.
- **We Speak NYC** on **WordPress + LearnDash** at **WP Engine** behind **Cloudflare**. The class list is a JSON array in the page; `/wp-json/` is open but has no class type.
- **a002-irm.nyc.gov** ASP.NET WebForms event registration (IIS 10).
- **apps.nyc.gov/nyc-mailform** for four contact forms; **Microsoft Forms** for outreach and detention-support requests; an **Airtable** form for RRLC intake.
- **Socrata SODA**: 2 stale MOIA datasets, plus NYC Opportunity's Benefits Platform (`kvhd-5fmu`) and OTI's 311 Interpreter Wait Time (`dzvt-6g3v`).
- nyc.gov **Livesite** behind **Akamai**, with **Dynatrace** RUM, Akamai mPulse, **Webtrends**, Google Translate and **AWS ALB**.

## Reverse-engineered entities

`LegalSupportCenter` · `ImmigrantServingOrganization` · `MoiaProgram` · `EnglishClass` · `LanguageAccessCoordinator` · `LanguageAccessAgencyReport` · `InterpreterWaitTime` (OTI's) · `InterpretationRequest` · `KnowYourRightsEngagement` · `LegalScreeningRequest` (net-new write) · `OutreachEventRequest` (net-new write). Join keys are weak. There is no organization ID anywhere. Agencies are joined by acronym (coordinators ↔ LL30 report ↔ the project's agency list). Places are joined by ZIP and borough; only the We Speak NYC classes carry coordinates.

## Next

1. **JSON Schema** per entity, reconciling the CSV headers, the flyer and the Open Data columns ([schemas/](schemas/)). Done.
2. **OpenAPI** with legal support centers, organizations, programs, English classes, language access (coordinators, agency reports, 311 interpreter wait times), interpretation requests and KYR engagements as resources, plus the net-new `POST /legal-screening-requests` and `POST /event-requests` ([openapi/moia.yaml](openapi/moia.yaml)). Done.
3. **MCP** artifact: `find_legal_help_near_me`, `find_immigrant_serving_organizations`, `find_moia_programs`, `find_english_classes`, `find_language_access_coordinator`, `get_language_access_report`, `find_311_interpreter_wait_times`, `find_interpretation_requests`, `get_interpretation_request`, `find_kyr_engagements`, `list_my_legal_screening_requests`, `request_legal_screening`, `request_moia_event` ([mcp/moia-mcp.json](mcp/moia-mcp.json)). Done.
