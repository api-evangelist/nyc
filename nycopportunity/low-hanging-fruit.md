# Low-Hanging Fruit Index — NYC Opportunity

**Agency:** New York City Mayor's Office for Economic Opportunity (NYC Opportunity)
**Assessed:** 2026-12-18
**Method:** Outside-in crawl (browser UA — `nyc.gov` returns Akamai `403` to non-browser agents). Fingerprinted `nyc.gov/site/opportunity` (Akamai + nginx + NYC.gov "Livesite" v22 + Dynatrace), **ACCESS NYC** `access.nyc.gov` (Cloudflare + WP Engine / WordPress, theme `access`, open `/wp-json`), the **NYC Benefits Screening API** `screeningapi.cityofnewyork.us` (AWS API Gateway + CloudFront; 401/403 unauthenticated), its docs `screeningapidocs.cityofnewyork.us` (GitHub Pages, OpenAPI 3.0 in `CityOfNewYork/screeningapi-docs`), and the Poverty Atlas / EquityNYC / Workforce Data Portal front-ends. Verified the NYC Open Data label `Mayor's Office for Economic Opportunity` via the Socrata Discovery API and pulled all **33** assets with column schemas.

Companion artifacts: [tech-stack.md](tech-stack.md), [apis-observed.md](apis-observed.md), [crosswalk.md](crosswalk.md), [opendata-nycopportunity.md](opendata-nycopportunity.md). Benefits *application* lives in [../hra/](../hra/).

## Headline findings

1. **NYC Opportunity already ships an API.** The NYC Benefits Screening API screens household composition against the ACCESS NYC rules for 35+ programs and returns program codes — with a published OpenAPI 3.0 file, a sandbox host, and a bulk CSV endpoint. The rules are open source.
2. **But it's closed in practice.** Account request + `/authToken`; live and sandbox return **401/403** unauthenticated; stateless (no stored result); docs still load `polyfill.io`.
3. **Program content is open and live.** `kvhd-5fmu` (Weekly, 78 rows) + the access.nyc.gov WordPress REST API (77 programs), keyed by program code (S2R###).
4. **The rest has stopped.** 31 of 33 Open Data assets are over a year stale; the **NYCgov Poverty Measure** ends at **2018** on Open Data.

> **Reframe:** HRA = screen, eligibility and application not bound together → *connect.* OER = open data, no API → *expose.* **NYC Opportunity = the API, the spec and the rules already exist, but the door is an account request, the result is thrown away, and the data around it stopped updating → open.**

## The fruit

| # | Name | Entity | Where the data lives | Open Data twin |
|---|---|---|---|---|
| 1 | Benefit Programs | `BenefitsProgram` | SODA + WP REST | ✅ `kvhd-5fmu` (Weekly) + `yjpx-srhp` |
| 2 | Benefits Screening | `ScreeningRequest` | Screening API (token-gated) | 🟡 href only (`qcqw-kzj6`) |
| 3 | Screening Result | `ScreeningResult` | API response (stateless) | ❌ gap |
| 4 | **Save & hand off a screen to apply** | `ScreeningReferral` | WordPress email/SMS | ❌ **net-new (citizen write)** |
| 5 | NYCgov Poverty Measure | `PovertyMeasureRecord` | SODA (to 2018) + Poverty Atlas | 🟡 stale (`cts7-vksw` + 13 earlier) |
| 6 | EquityNYC indicators | `EquityIndicator` | SODA + equity.nyc.gov | 🟡 stale (`8ek7-jxw6`, 2023) |
| 7 | Workforce metrics | `WorkforceMetric` | SODA + workforcedata.nyc.gov | 🟡 stale (`r2np-vamf`, 2022) |
| 8 | Social service sites | `SocialServiceSite` | SODA | 🟡 stale (`y9si-s7ab`, 2021) |

## APIs & vendors observed (see [apis-observed.md](apis-observed.md), [tech-stack.md](tech-stack.md))

- **NYC Benefits Screening API** — AWS API Gateway + CloudFront (Lambda per nyc.gov); OpenAPI 3.0; token-gated.
- **screeningapidocs** — GitHub Pages, swagger-ui + markdown from `CityOfNewYork/screeningapi-docs`; references `polyfill.io`.
- **access.nyc.gov** — WordPress on WP Engine behind Cloudflare; WPML (11 languages); open WP REST API; Drools screener via `admin-ajax.php`; reCAPTCHA Enterprise; Rollbar; Google Tag Manager.
- **Socrata SODA** — 33 assets, 2 fresh.
- Platform: informational site on the **NYC.gov shared "Livesite" platform** (Akamai, nginx, Dynatrace).

## Reverse-engineered entities

`BenefitsProgram` · `ScreeningRequest` · `ScreeningResult` (`screenBenefits`) · `PovertyMeasureRecord` · `EquityIndicator` · `WorkforceMetric` · `SocialServiceSite` · `ScreeningReferral` (net-new; `createScreeningReferral`) — join keys **program code** and **BBL**.

## Next

1. **JSON Schema** per entity, reconciling `kvhd-5fmu` columns with the published Screening API request/response — done ([schemas/](schemas/)).
2. **OpenAPI** opening the screen self-serve and stateful, programs by code, current poverty/equity/workforce/site data, and the net-new `POST /referrals` (`createScreeningReferral`) — done ([openapi/nycopportunity.yaml](openapi/nycopportunity.yaml)).
3. **MCP** artifact: `find_programs`, `get_program`, `screen_benefits`, `get_screening`, `list_my_screening_referrals`, `get_screening_referral`, `create_screening_referral`, `find_poverty_measure_records`, `find_equity_indicators`, `find_workforce_metrics`, `find_social_service_sites`, `get_social_service_site` — done ([mcp/nycopportunity-mcp.json](mcp/nycopportunity-mcp.json)).
