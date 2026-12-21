# nycopportunity — Low-Hanging Fruit Assessment

Domain in the [NYC Exploration](../README.md) project. An outside-in [low-hanging-fruit assessment](https://apievangelist.com/2016/04/13/formalizing-my-approach-to-identifying-the-low-hanging-api-fruit/) of the **NYC Mayor's Office for Economic Opportunity (NYC Opportunity)**, through the full design-first method: assessment → tech/vendor inventory → APIs-observed → Open Data crosswalk → JSON Schemas → OpenAPI → MCP artifact. Companion to [hra/](../hra/), which owns the benefits *application*.

## Files

- [low-hanging-fruit.md](low-hanging-fruit.md) / [fruit.json](fruit.json) — the fruit index (benefit programs, benefits screening, screening results, the NYCgov Poverty Measure, EquityNYC, workforce metrics, social-service sites, and the net-new ScreeningReferral write).
- [tech-stack.md](tech-stack.md) — technology & vendor inventory (NYC.gov "Livesite"; ACCESS NYC on WordPress/WP Engine behind Cloudflare; the Screening API on AWS API Gateway + CloudFront; docs on GitHub Pages; Next.js/React data tools).
- [apis-observed.md](apis-observed.md) — the **existing, documented but token-gated** Benefits Screening API, the incidental WordPress REST API, Socrata SODA over 33 assets, and the internal Drools screener endpoint.
- [crosswalk.md](crosswalk.md) — fruit ↔ APIs ↔ Open Data mapping with coverage verdicts.
- [opendata-nycopportunity.md](opendata-nycopportunity.md) / [opendata-nycopportunity.json](opendata-nycopportunity.json) — all 33 Open Data assets + column schemas, with freshness.
- [schemas/](schemas/) — individual JSON Schema per object: `benefits-program` · `screening-request` · `screening-result` · `poverty-measure-record` · `equity-indicator` · `workforce-metric` · `social-service-site` · `screening-referral` (net-new write) (+ shared `_common`, geography `$ref`'d from [nyc-commons](../nyc-commons/)).
- [openapi/nycopportunity.yaml](openapi/nycopportunity.yaml) — OpenAPI 3.1 contract `$ref`ing each object, with `screenBenefits` and the net-new `createScreeningReferral`.
- [mcp/nycopportunity-mcp.json](mcp/nycopportunity-mcp.json) — design-first MCP server definition (12 agent tools; artifact, not a deployment).
- Live API: 7 read operations at https://api.nyc.apievangelist.com/nycopportunity — try them on the [Live API tab](https://nyc.apievangelist.com/nycopportunity/#live).

## What was found

NYC Opportunity is **the agency that already built the API**:

1. **There is a real, documented API.** The **NYC Benefits Screening API** (`screeningapi.cityofnewyork.us`) runs household composition through the ACCESS NYC eligibility rules for 35+ programs (40+ per nyc.gov) and returns program codes. It has a published **OpenAPI 3.0** file ([CityOfNewYork/screeningapi-docs](https://github.com/CityOfNewYork/screeningapi-docs)), a sandbox host and a bulk CSV endpoint; the rules are open source ([NYCOpportunity/ACCESS-NYC-Rules](https://github.com/NYCOpportunity/ACCESS-NYC-Rules), with a Python replatform in [benefits-screening-rules](https://github.com/NYCOpportunity/benefits-screening-rules)).
2. **But it is closed in practice.** Access is by account request + `/authToken`; live and sandbox both answer **401/403** unauthenticated. It is **stateless** — no screening result is ever stored. Its docs site still loads `polyfill.io`, a CDN domain compromised in 2024.
3. **The program content is open and live.** `kvhd-5fmu` (Weekly, 78 rows) and the access.nyc.gov **WordPress REST API** (77 programs) carry the same content, keyed by program code.
4. **Everything else has stopped.** **31 of 33** Open Data assets are over a year stale; the **NYCgov Poverty Measure** ends at data year **2018** on Open Data.

**The gap here is access and currency, not invention.** The hard parts — rules, API, spec — exist. Open the API self-serve, make it stateful, refresh the data, and add the one missing write: carry a screen into an application.

**Reframe (vs. HRA / OER):**

| | **HRA** | **OER** | **NYC Opportunity** |
|---|---|---|---|
| Core problem | screen, eligibility and application not bound into one API | open data, no API, workflow trapped in a portal | an API exists and is documented, but gated, stateless, and surrounded by stale data |
| Modernization verb | **connect** | **expose** | **open** |

## Reverse-engineered entities

`BenefitsProgram` · `ScreeningRequest` · `ScreeningResult` (`screenBenefits`) · `PovertyMeasureRecord` · `EquityIndicator` · `WorkforceMetric` · `SocialServiceSite` · `ScreeningReferral` (net-new citizen write; `createScreeningReferral`, handing off to [HRA](../hra/) `createApplication`) — join keys **program code (S2R###)** and **BBL** (nyc-commons).

## Method & caveats

Outside-in crawl (browser UA; `nyc.gov` returns Akamai `403` to non-browser agents; access.nyc.gov `Crawl-delay: 10` respected). Fingerprinted from headers and markup; the Screening API was probed only unauthenticated (no account requested), so its authenticated behavior is taken from the published OpenAPI file, not observed. Open Data label verified via the Socrata Discovery API; all 33 assets pulled with columns. "Stale" = `data_updated_at` more than 365 days before 2026-12-18. Not verified: that the live API still serves the same contract as the published spec; whether the polyfill.io reference is still executed in browsers (the tag is present in the HTML); the latest NYCgov poverty data year (not captured from povertyatlas.nyc.gov).

## Status & next

- **Done (2026-12-18):** assessment ✅ · tech/vendor inventory ✅ · APIs-observed ✅ · Open Data crosswalk (33 assets) ✅ · JSON Schemas (8 + common) ✅ · OpenAPI 3.1 (12 paths / 13 ops) ✅ · MCP artifact (12 tools) ✅.
- **Next:** a self-serve key + stored results in front of the existing Screening API, and the `createScreeningReferral` → HRA handoff; then the next domain from [../domains.md](../domains.md).
