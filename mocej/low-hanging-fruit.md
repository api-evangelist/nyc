# Low-Hanging Fruit Index — MOCEJ

**Agency:** New York City Mayor's Office of Climate and Environmental Justice (MOCEJ)
**Assessed:** 2026-12-18
**Method:** Outside-in crawl (browser UA, paced). `nyc.gov/site/climate/` returns **404**; the live site is `nyc.gov/content/climate/pages/` (from `climate.cityofnewyork.us`), a jQuery SPA on the NYC.gov Livesite chassis rendering from the citywide `apps.nyc.gov/content-api`. Followed the Buildings page to DOB's LL97 page and the **BEAM** portal; read the Environmental Justice page. Pulled all **46** assets for the agency label via the Socrata Discovery API.

Companion artifacts: [tech-stack.md](tech-stack.md), [apis-observed.md](apis-observed.md), [crosswalk.md](crosswalk.md), [opendata-mocej.md](opendata-mocej.md).

## Headline findings

1. **Big catalog, mostly frozen.** 46 assets, 233,076 views — **41 of 46** with data over a year old.
2. **The live laws moved to DOB.** LL84 2023+ (`5zyy-y8am`) is DOB's; MOCEJ holds 2022 (`7x5e-2fxh`). LL97 reports are filed on DOB's **BEAM** (`nyc.beam-portal.org`). See [../dob/](../dob/README.md).
3. **An undocumented API already exists.** `apps.nyc.gov/content-api` serves every MOCEJ page and 125 content references as JSON.
4. **The MOCEJ-owned write is civic:** comments on **EJNYC All In** (public review 2027-01-04 → 2027-03-19), today Google Forms and hearings.

> **Reframe:** OER = open, live data but a locked workflow → *expose.* **MOCEJ = abundant but stale data, operational laws handed to DOB, and a JSON site nobody documented → curate.**

## The fruit

| # | Name | Entity | Where it lives | Open Data twin |
|---|---|---|---|---|
| 1 | LL84 Benchmarking | `BuildingBenchmark` | SODA (MOCEJ 2022 / DOB 2023+) | 🟡 custody split |
| 2 | LL97 compliance | — (DOB) | BEAM (DOB) | 🟡 DOB-owned |
| 3 | GHG Inventories | `EmissionsInventoryEntry` | SODA | ✅ `wq7q-htne`, `b7aj-ck5a` |
| 4 | Climate Projections | `ClimateProjection` | SODA | ✅ `hmdk-eidg`, `38ps-fnsg` |
| 5 | Flood Vulnerability + floodplains | `FloodVulnerability` | SODA | 🟡 `mrjc-v9pm` + stale SLR layers |
| 6 | Reports & publications | `ClimateResource` | content-api (undocumented) | ❌ no dataset |
| 7 | **Comment on EJNYC All In** | `EJPlanComment` | Google Forms + hearings | ❌ **net-new** |

Supporting: LL87 audits, Clean Heat, fuel-oil sales, 2010 ZIP gas/steam — historical.

## Reverse-engineered entities

`BuildingBenchmark` · `EmissionsInventoryEntry` · `ClimateProjection` · `FloodVulnerability` · `ClimateResource` · `EJPlanComment` (net-new; `submitEJPlanComment`) — join keys **BBL/BIN** and census-tract **GEOID**.

## Next

1. JSON Schemas — done ([schemas/](schemas/)).
2. OpenAPI — done ([openapi/mocej.yaml](openapi/mocej.yaml)).
3. MCP — `find_building_benchmarks`, `get_building_benchmark`, `find_emissions_inventory`, `find_climate_projections`, `find_flood_vulnerability`, `get_flood_vulnerability`, `find_climate_resources`, `get_climate_resource`, `submit_ej_plan_comment` — done ([mcp/mocej-mcp.json](mcp/mocej-mcp.json)).
