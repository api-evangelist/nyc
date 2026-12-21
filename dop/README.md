# dop — Low-Hanging Fruit Assessment

Domain in the [NYC Exploration](../README.md) project. An outside-in [low-hanging-fruit assessment](https://apievangelist.com/2016/04/13/formalizing-my-approach-to-identifying-the-low-hanging-api-fruit/) of the **NYC Department of Probation (DOP)** (budget code 781), through the full design-first method: assessment → tech/vendor inventory → APIs-observed → Open Data crosswalk → JSON Schemas → OpenAPI → MCP artifact.

## Files

- [low-hanging-fruit.md](low-hanging-fruit.md) / [fruit.json](fruit.json) — the fruit index (offices, community programs, supervision metrics, rearrest rates, annual summaries, and the net-new NeON volunteer/donate write).
- [tech-stack.md](tech-stack.md) — technology & vendor inventory (two NYC.gov "Livesite" sites, shared mailform relay, Socrata).
- [apis-observed.md](apis-observed.md) — Socrata SODA over 18 datasets is the only API; no DOP API.
- [crosswalk.md](crosswalk.md) — fruit ↔ APIs ↔ Open Data with coverage verdicts.
- [opendata-dop.md](opendata-dop.md) / [opendata-dop.json](opendata-dop.json) — all 18 DOP assets + column schemas + last-updated dates.
- [schemas/](schemas/) — `probation-office` · `community-program` · `supervision-metric` · `rearrest-rate` · `annual-case-summary` · `neon-volunteer-offer` (net-new write) (+ shared `_common`, which `$ref`s nyc-commons).
- [openapi/dop.yaml](openapi/dop.yaml) — OpenAPI 3.1, 10 operations, each object `$ref`'d.
- [mcp/dop-mcp.json](mcp/dop-mcp.json) — design-first MCP server definition (10 tools; artifact, not a deployment).
- Live API: 7 read operations at https://api.nyc.apievangelist.com/dop — try them on the [Live API tab](https://nyc.apievangelist.com/dop/#live).

## What was found

1. **The numbers are open and fresh.** 14 of DOP's 18 datasets were refreshed in Sept–Oct 2026 — monthly caseload, closings, investigations, rearrest rates; twice-yearly annual summaries.
2. **The service directory froze in 2017.** The most-viewed dataset (`tfbb-gszk`, office locations) and the Arches and court-contact datasets were last updated in 2017; current hours, NeON sites and the free Nutrition Kitchens exist only as prose and a PDF.
3. **No API, no write.** Shared Livesite chassis, an email-relay form, a Program Locator with no identifiable data source, and a Volunteer/Donate page with no way to volunteer or donate.

| | **OER** | **DOP** |
|---|---|---|
| Platform | Livesite + SPEED (CARTO) + owned EPIC portal | Livesite ×2 + shared mailform + Socrata |
| Core problem | open data, workflow trapped in a legacy portal | fresh performance data, stale place/program data, no intake |
| Modernization verb | **expose** | **refresh** |

## Privacy

DOP's core work concerns individuals under court supervision. Its open data is aggregate only, and so is everything modeled here. No schema, operation or tool reads or writes an individual's probation record.

## Method & caveats

Outside-in crawl with a browser UA, paced, robots.txt respected (only `/html/misc/` disallowed). Open Data via the Socrata Discovery API and SODA spot queries. **Unverified:** the Program Locator's backing data source; NYC OpenRecords (linked from DOP's FOIL page) returned 403 to our crawler. A sample, not a full spider.

## Status & next

- **Done (2026-12-18):** assessment ✅ · tech/vendor inventory ✅ · APIs-observed ✅ · Open Data crosswalk (18 datasets) ✅ · JSON Schemas (6 + common) ✅ · OpenAPI 3.1 (9 paths / 10 ops) ✅ · MCP artifact (10 tools) ✅.
- **Next:** an example implementation of `/offices` and `/programs` from the live pages, and `createNeonVolunteerOffer`.
