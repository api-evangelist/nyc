# ocs — Low-Hanging Fruit Assessment

Domain in the [NYC Exploration](../README.md) project. An outside-in [low-hanging-fruit assessment](https://apievangelist.com/2016/04/13/formalizing-my-approach-to-identifying-the-low-hanging-api-fruit/) of the **NYC Mayor's Office of Community Safety (OCS)**, through the full design-first method: assessment → tech/vendor inventory → APIs-observed → Open Data crosswalk → JSON Schemas → OpenAPI → MCP artifact.

## Files

- [low-hanging-fruit.md](low-hanging-fruit.md) / [fruit.json](fruit.json) — the fruit index (component offices, CMS partners, Family Justice Centers, B-HEARD, 311 Encampment routing, indicators, grants, and the net-new support-request write).
- [tech-stack.md](tech-stack.md) — technology & vendor inventory (AEM umbrella site + Livesite + two WordPress/WP Engine sites).
- [apis-observed.md](apis-observed.md) — Socrata SODA (no OCS label), incidental WordPress REST APIs, the 311 portal — and no OCS API.
- [crosswalk.md](crosswalk.md) — fruit ↔ APIs ↔ Open Data mapping with coverage verdicts.
- [opendata-ocs.md](opendata-ocs.md) / [opendata-ocs.json (OCS-labeled assets: none) and absorbed-offices-opendata.json](opendata-ocs.json) — 0 OCS assets; the 29 ENDGBV assets with column schemas; related non-OCS assets.
- [schemas/](schemas/) — `community-partner` · `service-location` · `crisis-response` · `safety-indicator` · `community-grant` · `support-request` (net-new write) (+ shared `_common`, geography/party/money `$ref`'d from [nyc-commons](../nyc-commons/)).
- [openapi/ocs.yaml](openapi/ocs.yaml) — OpenAPI 3.1 contract (10 paths, 11 operations) with the net-new `requestSupport`.
- [mcp/ocs-mcp.json](mcp/ocs-mcp.json) — design-first MCP server definition (11 agent tools; artifact, not a deployment).
- Live API: 5 read operations at https://api.nyc.apievangelist.com/ocs — try them on the [Live API tab](https://nyc.apievangelist.com/ocs/#live).

## What was found

OCS is the newest office in this project and the clearest case of an **umbrella with nothing underneath it yet**:

1. **No data of its own.** Established by **Executive Order No. 15 (March 2026)** under the Deputy Mayor for Community Safety, OCS has **0** NYC Open Data assets under its name (both `Mayor's Office of Community Safety (OCS)` and `Office of Community Safety (OCS)` return 0).
2. **Four absorbed offices, four stacks, four labels.** ONS (WordPress, WP Engine), OCMH (WordPress, WP Engine), OPHC (legacy Livesite `/site/stophate`) and ENDGBV (`nyc.gov/content/endgbv`) each kept their own site; the umbrella sits on the new NYC.gov AEM platform.
3. **The only open rows are ENDGBV's 29** — mostly research one-offs; the Family Justice Center directory and funding-grant tables are current, the Resource Directory is a 2019 snapshot labelled Weekly.
4. **The flagship programs are dark.** No dataset for B-HEARD, the Crisis Management System, ONS, OPHC or OCMH; the outcome series (shootings, hate crimes) are NYPD's.
5. **311 Encampment moved to DHS.** From October 2026, every Encampment SR goes to DHS; NYPD got 3,693 in September and none after.

**The gap is convergence, then a front door.** An agent asked "is there a violence-interruption group in my precinct, where's the nearest Family Justice Center, and can someone call me back — not the police?" gets one open dataset, one HTML list, and no way to ask.

| | **MOER/OER** | **OCS** |
|---|---|---|
| Platform | Livesite + SPEED (CARTO) + EPIC | AEM umbrella + Livesite + nyc.gov/content + 2× WordPress |
| Core problem | open data, workflow trapped in a legacy portal | no data of its own; absorbed offices un-merged; flagship programs unpublished |
| Modernization verb | **expose** | **converge** |

## Reverse-engineered entities

`CommunityPartner` · `ServiceLocation` · `CrisisResponse` (aggregate) · `SafetyIndicator` · `CommunityGrant` · `SupportRequest` (net-new citizen write; `requestSupport`) — discriminated by `office` (OCS/ONS/OCMH/OPHC/ENDGBV), joined on Borough/BBL/precinct.

## Method & caveats

Outside-in crawl with a browser UA, paced; robots.txt respected (OCMH declares `Crawl-delay: 600`, so it was fetched only twice). Open Data via the Socrata Discovery API (agency facet + keyword searches); 311 routing via a SODA group-by on `erm2-nwe9`. **Not verified:** budget code 058; the Commissioner's appointment date (Dr. Ayesha Delany-Brumsey's commissioner portrait is on the About page, but no appointment date was fetched); any announcement of the 311 Encampment change (the data shows it); whether any MOCJ dataset transferred to OCS; B-HEARD page body (fetched, not parsed). The ONS WordPress `mcp` REST namespace was observed in the route index only, not called.

## Status & next

- **Done (2026-12-18):** assessment ✅ · tech/vendor inventory ✅ · APIs-observed ✅ · Open Data crosswalk ✅ · JSON Schemas (6 + common) ✅ · OpenAPI 3.1 (11 ops) ✅ · MCP artifact (11 tools) ✅.
- **Next:** publish B-HEARD and CMS aggregates and the CMS partner roster as datasets under the OCS label; then front `requestSupport`.
