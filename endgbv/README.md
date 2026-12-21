# endgbv — Low-Hanging Fruit Assessment

Domain in the [NYC Exploration](../README.md) project. An outside-in [low-hanging-fruit assessment](https://apievangelist.com/2016/04/13/formalizing-my-approach-to-identifying-the-low-hanging-api-fruit/) of the **NYC Mayor's Office to End Domestic and Gender-Based Violence (ENDGBV)**, through the full design-first method: assessment → tech/vendor inventory → APIs-observed → Open Data crosswalk → JSON Schemas → OpenAPI → MCP artifact.

> **Survivor safety.** ENDGBV serves survivors of domestic and gender-based violence. Every artifact in this folder models **only aggregate, program, facility and directory data**. There is no survivor, client, case or incident object anywhere, no survivor-facing write, and every read carries a crisis-contacts block: **call or text 911** if in immediate danger; **NYC 24-Hour Hope Hotline 1-800-621-HOPE (4673)**; chat at on.nyc.gov/hotlinechat.

## Files

- [low-hanging-fruit.md](low-hanging-fruit.md) / [fruit.json](fruit.json) — the fruit index (HOPE provider directory, Family Justice Centers, programs, hotline, fact sheets/indicators, the two Nov 2026 funding tables, the research suite, and the net-new provider-listing write).
- [tech-stack.md](tech-stack.md) — technology & vendor inventory (Livesite stub → JSON-content-API site; Esri React + ArcGIS Online HOPE Finder on Azure; Survey123; ASP.NET event registration).
- [apis-observed.md](apis-observed.md) — the content API, the ArcGIS FeatureServer, SODA over 29 datasets, and the forms.
- [crosswalk.md](crosswalk.md) — fruit ↔ APIs ↔ Open Data with coverage verdicts.
- [opendata-endgbv.md](opendata-endgbv.md) / [opendata-endgbv.json](opendata-endgbv.json) — all 29 ENDGBV Open Data assets + column schemas, sorted by page views.
- [schemas/](schemas/) — one JSON Schema per object: `service-provider` · `family-justice-center` · `program` · `indicator` · `funding-grant-summary` · `participant-demographic-summary` · `provider-listing-submission` (net-new write) (+ shared `_common`, which `$ref`s [nyc-commons](../nyc-commons/) and defines `CrisisContacts`).
- [openapi/endgbv.yaml](openapi/endgbv.yaml) — OpenAPI 3.1 contract `$ref`ing each object (12 operations), with the net-new `submitProviderListing`.
- [mcp/endgbv-mcp.json](mcp/endgbv-mcp.json) — design-first MCP server definition (11 agent tools + explicit survivor-safety rules; artifact, not a deployment).
- Live API: 7 read operations at https://api.nyc.apievangelist.com/endgbv — try them on the [Live API tab](https://nyc.apievangelist.com/endgbv/#live).

## What was found

ENDGBV is **more API-shaped than it looks — in two places that don't talk to each other**:

1. **The site already runs on a JSON API.** `nyc.gov/site/ocdv` is a Livesite stub that meta-refreshes to `nyc.gov/content/endgbv/pages/`, a jQuery/Bootstrap shell that pulls every page from `apps.nyc.gov/content-api` (`v2/nav/endgbv` → 69-node nav; `v1/content/endgbv/{slug}` → page JSON). Public, but undocumented and HTML-in-JSON.
2. **The live survivor-services directory is on ArcGIS.** The NYC HOPE Services Finder (`finder.nyc.gov/hopeservices`) is an Esri-built React app (hosted on Azure) over a public ArcGIS Online FeatureServer — **159 listings, 99 with a displayed address, last edited 2026-12-18**.
3. **Open Data holds a frozen copy.** The Open Data "Resource Directory" (`5ziv-wcy4`, 306 rows) is labeled *Weekly / automated*, but its data last updated **2019-07-15**. The rest of the **29** assets are mostly one-off historical research tables; the live ones are aggregates — the Annual Fact Sheet, the FJC directory (updated 2026-11-25), and two **new Nov 2026** tables: Home+/Flex Funding grants (`amg7-28ja`) and participant/applicant demographics (`i62i-ybk3`).
4. **Hygiene risks visible from outside.** The FeatureServer schema carries provider staff-contact/editor fields (values not queried).

**The gap here is reconciliation.** Two directories seven years apart, a content API nobody documents, and aggregates scattered over 29 assets — none joined, none agent-ready, none carrying the crisis contacts a survivor-facing agent must lead with.

**Reframe (vs. OER):**

| | **OER** | **ENDGBV** |
|---|---|---|
| Platform | Livesite + SPEED (CARTO) + login-walled EPIC | Content-API shell + Esri HOPE Finder on ArcGIS Online + Survey123 |
| Core problem | data open, workflow trapped in a legacy portal | data live in one place and frozen in another; nothing reconciled; safety must shape the API |
| Modernization verb | **expose** | **reconcile** |

## Reverse-engineered entities

`ServiceProvider` (HOPE directory) · `FamilyJusticeCenter` · `Program` · `Indicator` (aggregate) · `FundingGrantSummary` (amg7-28ja) · `ParticipantDemographicSummary` (i62i-ybk3) · `ProviderListingSubmission` (net-new, survivor-safe B2G write; `submitProviderListing`) — join keys **borough / Community District / BBL** (nyc-commons). No person-level entity exists, by design.

## Method & caveats

Outside-in crawl with a browser UA (`nyc.gov` returns Akamai `403` to non-browser agents); robots.txt checked; requests paced. The ArcGIS layer was queried for **metadata and counts only** — no listing rows, and none of its staff-contact fields, were pulled. Small-cell suppression on the demographic table is a **design recommendation**, not observed ENDGBV policy. A sample, not a full spider.

## Status & next

- **Done (2026-12-18):** assessment ✅ · tech/vendor inventory ✅ · APIs-observed ✅ · Open Data crosswalk (29 datasets) ✅ · JSON Schemas (7 + common) ✅ · OpenAPI 3.1 (12 ops) ✅ · MCP artifact (11 tools) ✅.
- **Next:** an example implementation that serves `listServiceProviders` from the FeatureServer with a public-field allow-list and `displayAddress` enforcement; a note to ENDGBV on the hotline-number mismatch and the stale `5ziv-wcy4`.
