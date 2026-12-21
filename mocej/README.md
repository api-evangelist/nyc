# mocej — Low-Hanging Fruit Assessment

Domain in the [NYC Exploration](../README.md) project. An outside-in [low-hanging-fruit assessment](https://apievangelist.com/2016/04/13/formalizing-my-approach-to-identifying-the-low-hanging-api-fruit/) of the **NYC Mayor's Office of Climate and Environmental Justice (MOCEJ)**, through the full design-first method: assessment → tech/vendor inventory → APIs-observed → Open Data crosswalk → JSON Schemas → OpenAPI → MCP artifact.

## Files

- [low-hanging-fruit.md](low-hanging-fruit.md) / [fruit.json](fruit.json) — the fruit index (LL84 benchmarking, GHG inventories, climate projections, flood vulnerability + future floodplains, the reports/publications library, LL97 (DOB-run), and the net-new EJNYC public-comment write).
- [tech-stack.md](tech-stack.md) — technology & vendor inventory (NYC.gov Livesite chassis rendering a JS SPA from the citywide `apps.nyc.gov/content-api`; LL97 filing on DOB's BEAM portal; NYC Accelerator; Google Forms for EJ engagement).
- [apis-observed.md](apis-observed.md) — the open data surface (Socrata SODA over 46 assets) + an undocumented-but-real JSON content API — and no MOCEJ data API.
- [crosswalk.md](crosswalk.md) — fruit ↔ APIs ↔ Open Data mapping with coverage verdicts, and the MOCEJ/DOB ownership split.
- [opendata-mocej.md](opendata-mocej.md) / [opendata-mocej.json](opendata-mocej.json) — all 46 MOCEJ-labeled Open Data assets + column lists, sorted by page views, with staleness.
- [schemas/](schemas/) — one JSON Schema per object: `building-benchmark` · `emissions-inventory-entry` · `climate-projection` · `flood-vulnerability` · `climate-resource` · `ej-plan-comment` (net-new write) (+ shared `_common`). BBL/BIN/geography `$ref`'d from [nyc-commons](../nyc-commons/).
- [openapi/mocej.yaml](openapi/mocej.yaml) — OpenAPI 3.1 contract `$ref`ing each object (10 operations), including the net-new `submitEJPlanComment`.
- [mcp/mocej-mcp.json](mcp/mocej-mcp.json) — design-first MCP server definition (9 agent tools; artifact, not a deployment).
- Live API: 6 read operations at https://api.nyc.apievangelist.com/mocej — try them on the [Live API tab](https://nyc.apievangelist.com/mocej/#live).

## What was found

MOCEJ is a **policy office whose data outlived its operations**:

1. **A big, mostly stale catalog.** 46 Open Data assets carry the MOCEJ label (233,076 lifetime views) — but **41 of 46** have not had their data updated in over a year (measured on Socrata `data_updated_at` vs. 2026-12-18). Many are 2013-era PlaNYC sea-level-rise maps and 2010 ZIP-level energy tables.
2. **The live building-climate laws moved to DOB.** LL84 benchmarking for 2023-onward (`5zyy-y8am`, 69,631 views, updated 2026-12-15) is published by **DOB**, while MOCEJ still holds the orphaned 2022 edition (`7x5e-2fxh`). **Local Law 97** — the law MOCEJ's own Buildings page leads with — is filed with **DOB** on the **BEAM** portal (`nyc.beam-portal.org`). See [../dob/](../dob/README.md).
3. **The website already runs on a JSON API — undocumented.** `nyc.gov/site/climate` returns 404; the live site is `nyc.gov/content/climate/pages/` (reached from `climate.cityofnewyork.us`), a jQuery SPA that renders every page from `apps.nyc.gov/content-api` (nav v2, content v1, content-references, tag search). 125 content references, 42 of them reports/publications. Real JSON, zero documentation.
4. **The one MOCEJ-owned write is public engagement.** EJNYC All In — the City's first Environmental Justice Plan draft — opens public review 2027-01-04 → 2027-03-19, with registration and sign-ups via Google Forms. No structured comment API.

**The gap here is currency and custody, not existence.** MOCEJ has the most-viewed climate data in the city, but most of it is frozen, and the parts that changed hands (LL84/LL97) left no forwarding contract.

| | **OER (moer)** | **MOCEJ** |
|---|---|---|
| Platform | Livesite + SPEED (CARTO) + EPIC portal | Livesite chassis + JS SPA on citywide `content-api` |
| Core problem | data open & live, workflow trapped in an owned portal | data plentiful but stale; operational laws now run by DOB |
| Modernization verb | **expose** | **curate** |

## Reverse-engineered entities

`BuildingBenchmark` (LL84) · `EmissionsInventoryEntry` (citywide + municipal GHG) · `ClimateProjection` · `FloodVulnerability` (census tract) · `ClimateResource` (reports/publications/initiatives) · `EJPlanComment` (net-new write; `submitEJPlanComment`) — join keys **BBL/BIN** (nyc-commons) and census-tract **GEOID**.

## Method & caveats

Outside-in crawl with a browser UA (paced; `robots.txt` disallows only `/html/misc/`). Headers fingerprinted on `nyc.gov/content/climate/pages/`, `apps.nyc.gov/content-api`, `nyc.beam-portal.org`, `accelerator.nyc`. Open Data via the Socrata Discovery API (agency facet exact match, 46 results). The brief cited **25** stale assets; this assessment counts **41** by `data_updated_at` > 365 days — the 25 figure was not reproduced. Not verified: MOCEJ's internal systems, the EJNYC mapping tool behind `arcg.is/0L9iyr0`, and BEAM's vendor (Django-style CSRF cookie seen; vendor not identified).

## Status & next

- **Done (2026-12-18):** assessment ✅ · tech/vendor inventory ✅ · APIs-observed ✅ · Open Data crosswalk (46 assets) ✅ · JSON Schemas (6 + common) ✅ · OpenAPI 3.1 (10 ops) ✅ · MCP artifact (9 tools) ✅.
- **Next:** reconcile LL84 custody with [dob/](../dob/README.md); publish a refresh-or-retire decision for the 41 stale assets; stand up `submitEJPlanComment` before the 2027 hearings.
