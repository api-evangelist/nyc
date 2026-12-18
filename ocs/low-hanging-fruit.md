# Low-Hanging Fruit Index — OCS

**Agency:** New York City Mayor's Office of Community Safety (OCS)
**Assessed:** 2026-12-18
**Method:** Outside-in crawl (browser UA — `nyc.gov` returns `403` to non-browser agents). Fingerprinted `nyc.gov/communitysafety` (NYC.gov Adobe Experience Manager platform) and the four component-office sites: ONS `neighborhoodsafety.cityofnewyork.us` and OCMH `mentalhealth.cityofnewyork.us` (WordPress on WP Engine, Cloudflare), OPHC `nyc.gov/site/stophate` (Livesite) and ENDGBV `nyc.gov/content/endgbv`. Read About, OCS offices, Key initiatives, Crisis Management System, Community partnerships, Contact and Press releases. Socrata Discovery API: **0** OCS-labelled assets, **29** ENDGBV. 311 Encampment routing checked via SODA on `erm2-nwe9`.

Companion artifacts: [tech-stack.md](tech-stack.md), [apis-observed.md](apis-observed.md), [crosswalk.md](crosswalk.md), [opendata-ocs.md](opendata-ocs.md).

## Headline findings

1. **OCS has no data of its own.** Created by Executive Order No. 15 (March 2026); 0 Open Data assets under its name.
2. **It absorbed four offices that were never merged.** ONS (Crisis Management System, MAP, OPGV, Atlas), OCMH (B-HEARD), OPHC and ENDGBV (Family Justice Centers) each kept their own website, stack and data label.
3. **ENDGBV is the only open data** — 29 assets, mostly historical research; FJC directory (`xggi-kgx9`) and funding grants (`amg7-28ja`) are current; Resource Directory (`5ziv-wcy4`) says Weekly but stopped in 2019.
4. **B-HEARD, CMS, ONS, OPHC and OCMH publish nothing.** The CMS roster ("46 service areas associated with 29 NYPD precincts") is an HTML bullet list; shootings and hate-crime data are NYPD's.
5. **311 Encampment SRs moved to DHS** from October 2026 (NYPD 3,693 in Sept → 0 in Oct; DHS 3,997 Oct, 4,340 Nov).

> **Reframe:** OER = open data, workflow trapped in its own portal → *expose.* **OCS = a new umbrella with no data of its own over four un-merged offices whose flagship programs are unpublished → converge.** One resource model with an `office` discriminator first; then the front door — a non-police support request.

## The fruit

| # | Name | Entity | Where the data lives | Open Data twin |
|---|---|---|---|---|
| 1 | Component offices | `OCSOffice` (enum) | OCS site | ❌ |
| 2 | Crisis Management System partners | `CommunityPartner` | HTML list | ❌ gap |
| 3 | PATH / ENDGBV partners | `CommunityPartner` | HTML pages | ❌ gap |
| 4 | Family Justice Centers | `ServiceLocation` | SODA | ✅ `xggi-kgx9` (5 rows) |
| 5 | ENDGBV Resource Directory | `ServiceLocation` | SODA | 🟡 `5ziv-wcy4` (stale since 2019) |
| 6 | B-HEARD | `CrisisResponse` | OCMH WordPress page | ❌ gap |
| 7 | 311 Encampment routing | `CrisisResponse` | 311 | 🟡 `erm2-nwe9` (OTI) |
| 8 | DV/GBV indicators | `SafetyIndicator` | SODA | ✅ `7t9i-jsfp`, `augs-s4dd`, `qiwj-eg47`, `a35y-93e7` |
| 9 | Shootings & hate crimes | `SafetyIndicator` | NYPD SODA | 🟡 `5ucz-vwe8`, `bqiq-cu78` (NYPD) |
| 10 | Grants & survivor funding | `CommunityGrant` | SODA + press release | 🟡 `amg7-28ja`, `i62i-ybk3`; OPHC grants press-only |
| 11 | Contact OCS form | — | AEM form (reCAPTCHA) | ❌ media/partnership/general only |
| 12 | **Request non-police support** | `SupportRequest` | phone / walk-in / 911 / 988 | ❌ **net-new (citizen)** |

## APIs & vendors observed

- **Socrata SODA** — no OCS label; ENDGBV's 29; NYPD/OTI related series.
- **WordPress REST** on ONS (414 routes) and OCMH (363 routes) — incidental content APIs.
- **311 portal** — the adjacent citizen write; Encampment now to DHS.
- Platform: AEM (umbrella), Livesite (OPHC), WP Engine + Cloudflare (ONS, OCMH); Akamai, Dynatrace, Webtrends, Google reCAPTCHA, Google Analytics (GA4 on ONS, UA on OCMH).

## Next

1. JSON Schemas — done ([schemas/](schemas/)).
2. OpenAPI — done ([openapi/ocs.yaml](openapi/ocs.yaml)): partners, locations, crisis responses, indicators, grants, `requestSupport`.
3. MCP — done ([mcp/ocs-mcp.json](mcp/ocs-mcp.json)): `find_community_partners`, `get_community_partner`, `find_service_locations`, `get_service_location`, `find_crisis_responses`, `find_safety_indicators`, `find_community_grants`, `get_community_grant`, `request_support`, `list_my_support_requests`, `get_support_request`.
