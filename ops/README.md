# ops — Low-Hanging Fruit Assessment

Domain in the [NYC Exploration](../README.md) project. An outside-in [low-hanging-fruit assessment](https://apievangelist.com/2016/04/13/formalizing-my-approach-to-identifying-the-low-hanging-api-fruit/) of the **NYC Mayor's Office of Operations (OPS)**, through the full design-first method: assessment → tech/vendor inventory → APIs-observed → Open Data crosswalk → JSON Schemas → OpenAPI → MCP artifact.

## Files

- [low-hanging-fruit.md](low-hanging-fruit.md) / [fruit.json](fruit.json) — the fruit index (MMR indicators, MMR PDFs, Dynamic MMR, services & goals, agency resources, Capital Projects Dashboard, CORE inspections, the net-new customer-service feedback write, plus Open Data sweep items).
- [tech-stack.md](tech-stack.md) — technology & vendor inventory (NYC.gov shared platform + Dynamic MMR on Gatsby/Strapi/S3/CloudFront + ASP.NET survey form + Power BI).
- [apis-observed.md](apis-observed.md) — Socrata SODA over 43 assets; DMMR page-data JSON (not an API); no OPS API.
- [crosswalk.md](crosswalk.md) — fruit ↔ APIs ↔ Open Data, and the **MMR agency-code → project-folder** map (46 of 56 codes).
- [opendata-ops.md](opendata-ops.md) / [opendata-ops.json](opendata-ops.json) — all 43 OPS Open Data assets + column schemas, sorted by page views.
- [schemas/](schemas/) — `performance-indicator` · `agency-service-goal` · `agency-resource` · `capital-project` · `facility-inspection` · `customer-service-feedback` (net-new write) (+ shared `_common`, which `$ref`s [nyc-commons](../nyc-commons/)).
- [openapi/ops.yaml](openapi/ops.yaml) — OpenAPI 3.1 contract `$ref`ing each object (10 operations), with the net-new `submitCustomerServiceFeedback`.
- [mcp/ops-mcp.json](mcp/ops-mcp.json) — design-first MCP server definition (10 agent tools; artifact, not a deployment).
- Live API: 8 read operations at https://api.nyc.apievangelist.com/ops — try them on the [Live API tab](https://nyc.apievangelist.com/ops/#live).

## What was found

OPS is **the City measuring itself**, and that changes what an API here is for:

1. **The measurement is open and huge.** `rbed-zzin` (MMR Agency Performance Indicators) holds **836,746** rows, **6,426** indicator ids and **56** agency codes, FY2016–FY2027 (SODA counts, 2026-12-18). 43 OPS-labeled assets in all.
2. **It links to everyone else.** **46 of the 56** agency codes are agencies already assessed in this project (NYPD, DSNY, DOE, FDNY, 311, HPD …). An OPS API is the performance layer each of those agency APIs could link to — `GET /agencies/{agency}/indicators` beside every agency's own resources.
3. **But it ships as documents.** The MMR page links **230** distinct PDFs; the Dynamic MMR is a Gatsby static site whose data is baked into page-data JSON; 20 of 43 Open Data assets are frozen "Historical data" snapshots.
4. **Feedback has no data trail.** The NYC Customer Service Survey is an ASP.NET event-registration form (14 languages) — no open twin, no API.

| | **MOER** | **OPS** |
|---|---|---|
| Core problem | open data, workflow trapped in a login-walled portal | open data that measures every agency, delivered as PDFs/static site; feedback not captured as data |
| Modernization verb | **expose** | **measure** |

## Reverse-engineered entities

`PerformanceIndicator` · `AgencyServiceGoal` · `AgencyResource` · `CapitalProject` · `FacilityInspection` (CORE) · `CustomerServiceFeedback` (net-new write) — join key **MMR agency code** (mapped to project folders in `_common.json`), plus BBL for CORE facilities.

## Method & caveats

Browser-UA crawl of nyc.gov/site/operations (robots.txt disallows only `/html/misc/`), dmmr.nyc.gov and the survey form; Socrata Discovery API for the agency facet; SODA aggregates for counts. **Unverified:** a dedicated language-access or customer-service *report* was not found on the OPS pages crawled (customer service appears as programs; language-access fields in the feedback schema are proposals). The survey's question set was not enumerated beyond its language picker, so `CustomerServiceFeedback` fields are a design proposal. `DesiredDirection` enum values are inferred.

## Status & next

- **Done (2026-12-18):** assessment ✅ · tech/vendor ✅ · APIs-observed ✅ · crosswalk (43 assets) ✅ · JSON Schemas (6 + common) ✅ · OpenAPI 3.1 (10 ops) ✅ · MCP (10 tools) ✅.
- **Next:** wire `x-project-domain` links from each agency folder's MCP to `get_agency_indicators`.
