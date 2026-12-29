# Crosswalk — Website Fruit ↔ APIs ↔ NYC Open Data (MOIA)

This crosswalk maps the low-hanging fruit on **nyc.gov/site/immigrants** and **We Speak NYC** to two things: (a) the **existing APIs**, meaning Socrata SODA, the two CSV files behind MOIA's search widgets and the We Speak NYC page JSON, and (b) the **2 MOIA datasets** on NYC Open Data, plus MOIA-relevant datasets owned by NYC Opportunity, OTI and HRA. Built 2026-12-29 from [fruit.json](fruit.json) × [opendata-moia.json](opendata-moia.json).

## The reframe: maintained, but kept as files

- **HPD:** a private, owned REST API behind an Angular app → *expose.*
- **MOME:** the busiest dataset in the city, with intake locked in a portal → *greenlight.*
- **NYC Service:** the whole domain rented, the Open Data copy frozen → *reclaim.*
- **OSE:** the registry open, the verification partner-only → *expose.*
- **MOIA:** the directory and coordinator list are current CSVs on nyc.gov; the legal-help sites and LL30 metrics are PDFs; Open Data stopped in 2020 → **publish.**

Almost none of MOIA's current data is on Open Data, and almost all of it already exists in a structured form somewhere. The two Open Data assets are the only MOIA data with an API, and they describe 2017–2020.

Coverage: ✅ strong open twin · 🟡 stale/partial (disconnect) · ❌ gap (no API, no data).

## Entity crosswalk

| Entity | Website | API today | Open Data | Cov. |
|---|---|---|---|---|
| `ImmigrantServingOrganization` | directory search + 4 PDFs | **CSV** (1,792 rows, 2026-12-11) | — | ❌ **disconnect**: current CSV, no dataset |
| `LanguageAccessCoordinator` | coordinator search | **CSV** (50 rows, 2026-01-26) | — | ❌ **disconnect** |
| `LanguageAccessAgencyReport` | LL30 report PDF (45 agencies) | — | others' logs only (`dzvt-6g3v`, `wapz-jfhq`, `i3s8-fikq`, `n5t6-emde`, `fydx-dgvr`) | ❌ gap |
| `InterpreterWaitTime` | — | SODA | `dzvt-6g3v` (OTI, 1,070,123 calls, 2026-12-10) | ✅ not MOIA's |
| `LegalSupportCenter` | 55 Canva flyers (33 sites) + HRI HTML | — | `kvhd-5fmu` row `P119en` (program, no sites) | ❌ gap |
| `MoiaProgram` | program pages | SODA | `kvhd-5fmu` (2 rows, NYC Opportunity) | 🟡 2 of MOIA's programs |
| `EnglishClass` | class finder | page-embedded JSON (75) | `kvhd-5fmu` row `P121en` (program only) | ❌ **disconnect** |
| `InterpretationRequest` | — | SODA | `mcti-yg8i` (364 rows, 2017–2019) | 🟡 frozen 2020-02-06 |
| `KnowYourRightsEngagement` | IRW partner list | SODA | `pnpe-ubtz` (235 events, 2019–2020) | 🟡 frozen 2021-01-08 |
| **`LegalScreeningRequest`** | hotline (no booking); RRLC Airtable | **phone only** | — | ❌ **net-new** |
| **`OutreachEventRequest`** | Microsoft Form | — | (outcomes once in `pnpe-ubtz`) | ❌ **net-new** |

## Joins to neighboring domains

| Key | MOIA | Neighbor |
|---|---|---|
| **Agency acronym** | coordinator CSV (`ACS`, `BIC`, `OTI/NYC311`…), LL30 tables | every domain folder in this project; CEC LEP datasets (`ajin-gkbp`) for demand |
| **ZIP / borough** | `mcti-yg8i`, `pnpe-ubtz`, directory CSV, flyer | everything with the geography spine (no BBL/BIN in any MOIA source) |
| Program ID | `kvhd-5fmu` `P119en` / `P121en` | NYC Opportunity's Benefits Platform ([../nycopportunity/](../nycopportunity/)) |
| IDNYC | cross-link only | HRA `rtmc-bhid` ([../hra/](../hra/)) |
| Language access complaint | LL30 (150 via 311) | 311 `erm2-nwe9`: no distinct complaint type found ([../nyc311/](../nyc311/)) |
| Worker rights | immigrant-workers-rights page → DCWP complaint form | [../dcwp/](../dcwp/) |

## Gaps vs disconnects

| Kind | Fruit | What fixes it |
|---|---|---|
| **Disconnect** | directory CSV ↔ Open Data | Publish it as a dataset with an `organization_id`; point the widget at SODA |
| **Disconnect** | coordinator CSV ↔ LL30 report | One dataset keyed on agency acronym, carrying coordinator, LAIP link, LAIP date and the LL30 metrics |
| **Disconnect** | We Speak NYC class JSON ↔ nothing | Expose the class post type in `/wp-json/` or publish the list |
| **Disconnect** | `mcti-yg8i` / `pnpe-ubtz` ↔ "Annually" | Refresh or mark Historical |
| **Gap** | Legal Support Center sites | A 33-row dataset that generates the flyers |
| **Gap** | LL30 per-agency metrics | 45 rows/year, extracted from the report's fixed table |
| **Gap** | legal screening intake | The net-new `POST /legal-screening-requests` |
| **Gap** | outreach requests | The net-new `POST /event-requests` |

## The sources, side by side

| Source | Strength | Weakness |
|---|---|---|
| **Directory CSV** | Current (2026-12-11), 1,792 rows, 109 languages, legal-assistance detail for 151 rows | No ID; 46 free-text City/Borough values incl. 66 rows outside NYC; 37 duplicate-name rows; 5 blank trailing columns |
| **Coordinator CSV** | The only list of all 50 coordinators | Named individuals (keep to role contact in an API); 16 date formats; typo'd headers |
| **Legal Support Centers flyers** | Authoritative, 11 languages | PDF only; no hours, languages or services per site; one ZIP typo (11028) |
| **LL30 report** | Complete, 45 agencies, fixed per-agency table | 145-page PDF, once a year |
| **Socrata SODA (2 datasets)** | Open, documented columns | Frozen 2020–2021; no IDs on `pnpe-ubtz`; `requestid` repeats on `mcti-yg8i` |
| **We Speak NYC JSON** | Geocoded, dated, current | Inline in a page; not in the REST API |

## Implications for the API-first + MCP proposal

1. **Publish the two CSVs** and serve `listImmigrantServingOrganizations` and `listLanguageAccessCoordinators` from them ([OpenAPI](openapi/moia.yaml)). Until then they are `no-source` in [bindings.json](bindings.json), because the mirror reads only Open Data.
2. **Bind what is on Open Data now**: interpretation requests, KYR engagements, the 311 interpreter wait times and MOIA's two Benefits Platform rows.
3. **Add two net-new writes**: `createLegalScreeningRequest` and `createOutreachEventRequest`.
4. **Write privacy into the contract.** A screening request carries immigration-sensitive facts. The design collects only what a provider needs to call back, publishes nothing about requesters, and treats status as visible only to the requester.
5. **MCP server**, so an agent can answer "where can I get free immigration legal help in my language near me?", "who is the language access coordinator at DOB?", and "ask for a legal screening for me", while saying plainly that it gives information, not legal advice.
