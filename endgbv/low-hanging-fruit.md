# Low-Hanging Fruit Index — ENDGBV

**Agency:** NYC Mayor's Office to End Domestic and Gender-Based Violence (ENDGBV)
**Assessed:** 2026-12-18
**Method:** Outside-in crawl (browser UA — `nyc.gov` returns Akamai `403` to non-browser agents; robots.txt respected, requests paced). `nyc.gov/site/ocdv/index.page` meta-refreshes to `nyc.gov/content/endgbv/pages/`, whose `content-loader.js` renders every page from `apps.nyc.gov/content-api` (nav: `v2/nav/endgbv`, 69 nodes; pages: `v1/content/endgbv/{slug}`). Followed NYC HOPE to `finder.nyc.gov/hopeservices` (Esri React SPA on Azure) and its `runtime-config.json`, then read **metadata and counts only** from the public ArcGIS Online FeatureServer (159 features, 142 fields). Verified the Open Data agency label `Mayor's Office to End Domestic and Gender-Based Violence (ENDGBV)` via the Socrata Discovery API — **29** assets with column schemas — and spot-checked SODA counts.

> **Survivor safety:** only aggregate, program, facility and directory data are indexed or modeled. Crisis contacts — **911**, **1-800-621-HOPE (4673)**, on.nyc.gov/hotlinechat — are part of every read contract.

Companion artifacts: [tech-stack.md](tech-stack.md), [apis-observed.md](apis-observed.md), [crosswalk.md](crosswalk.md), [opendata-endgbv.md](opendata-endgbv.md).

## Headline findings

1. **The site is already API-driven.** Every ENDGBV (and NYC HOPE) page comes from a public JSON content API at `apps.nyc.gov/content-api` — undocumented, HTML-in-JSON, but callable.
2. **The live directory is on ArcGIS; the Open Data copy froze in 2019.** NYC HOPE Services Finder = 159 listings on an ArcGIS Online FeatureServer, edited 2026-12-18. Open Data `5ziv-wcy4` (306 rows) says *Weekly* but last updated 2019-07-15.
3. **29 assets, mostly historical; the live ones are aggregate.** Annual Fact Sheet (`augs-s4dd`), indicators (`7t9i-jsfp`), CD snapshots, FJC directory (`xggi-kgx9`, 2026-11-25), and two **new Nov 2026** funding tables (`amg7-28ja`, `i62i-ybk3`).
4. **Hygiene risks:** staff-contact fields in the public layer schema.

> **Reframe:** OER = open data, workflow trapped → *expose.* **ENDGBV = live data in one place, frozen in another, nothing joined, and a population whose safety must shape the API → reconcile** the directory, the FJCs and the aggregates into one survivor-safe contract.

## The fruit

| # | Name | Entity | Where the data lives | Open Data twin |
|---|---|---|---|---|
| 1 | NYC HOPE Services Finder | `ServiceProvider` | ArcGIS FeatureServer (live) | 🟡 `5ziv-wcy4` stale since 2019 |
| 2 | Family Justice Centers (5) | `FamilyJusticeCenter` | content API + SODA | ✅ `xggi-kgx9` (2026-11-25) |
| 3 | ENDGBV Programs (14) | `Program` | content API | ❌ gap |
| 4 | 24-Hour Hope Hotline | `Program` / `CrisisContacts` | content API | ❌ (info only) |
| 5 | Annual Fact Sheets (2002–2024) | `Indicator` | PDFs + SODA | ✅ `augs-s4dd` |
| 6 | DV Initiatives, Indicators and Factors | `Indicator` | SODA | ✅ `7t9i-jsfp` |
| 7 | CD IPV / Family Violence Snapshots | `Indicator` | SODA | ✅ `qiwj-eg47`, `a35y-93e7` (2020/21) |
| 8 | Home+/Flex Funding grants (NEW) | `FundingGrantSummary` | SODA | ✅ `amg7-28ja` |
| 9 | Participant & applicant demographics (NEW) | `ParticipantDemographicSummary` | SODA | ✅ `i62i-ybk3` |
| 10 | Research & reports suite | `Indicator` | SODA one-offs + PDFs | 🟡 historical |
| 11 | FJC client satisfaction & program surveys | `Indicator` | SODA | 🟡 aggregate before exposing |
| 12 | **Add / update your organization in NYC HOPE** | `ProviderListingSubmission` | Survey123 form | ❌ **net-new (B2G, survivor-safe)** |

## APIs & vendors observed (see [apis-observed.md](apis-observed.md), [tech-stack.md](tech-stack.md))

- **apps.nyc.gov content API** — JSON nav + page content for the whole site.
- **ArcGIS Online FeatureServer** — the live HOPE directory (Esri, query-only).
- **Socrata SODA** — 29 ENDGBV datasets.
- **Survey123** — provider listing intake; **a002-irm.nyc.gov** — training/event registration.
- Platform: Akamai, nginx, Livesite 22 stub, AWS ALB, Dynatrace + Akamai mPulse, Webtrends, Google Translate; HOPE Finder on Azure (Blob/Front Door headers) with Esri ArcGIS Maps SDK.

## Reverse-engineered entities

`ServiceProvider` · `FamilyJusticeCenter` · `Program` · `Indicator` · `FundingGrantSummary` · `ParticipantDemographicSummary` · `ProviderListingSubmission` (net-new; `submitProviderListing`). No survivor-level entity — by design.

## Next

1. **JSON Schema** per entity, with a shared `CrisisContacts` block and a `displayAddress` rule that forbids address/coordinates for confidential listings — done ([schemas/](schemas/)).
2. **OpenAPI** over providers, FJCs, programs and aggregates, plus `POST /provider-listings` (`submitProviderListing`) — done ([openapi/endgbv.yaml](openapi/endgbv.yaml)).
3. **MCP** artifact: `find_service_providers`, `get_service_provider`, `find_family_justice_centers`, `get_family_justice_center`, `list_programs`, `get_program`, `find_indicators`, `get_funding_grant_summary`, `get_participant_demographics`, `submit_provider_listing`, `get_provider_listing_submission` — done ([mcp/endgbv-mcp.json](mcp/endgbv-mcp.json)).
