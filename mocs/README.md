# mocs — Low-Hanging Fruit Assessment

Domain in the [NYC Exploration](../README.md) project. An outside-in [low-hanging-fruit assessment](https://apievangelist.com/2016/04/13/formalizing-my-approach-to-identifying-the-low-hanging-api-fruit/) of the **NYC Mayor's Office of Contract Services (MOCS)**, through the full design-first method: assessment → tech/vendor inventory → APIs-observed → Open Data crosswalk → JSON Schemas → OpenAPI → MCP artifact.

## Files

- [low-hanging-fruit.md](low-hanging-fruit.md) / [fruit.json](fruit.json) — the fruit index (solicitations, PASSPort vendors, contracts, Doing Business, discretionary awards, City Record notices, and the net-new bid/proposal submission write).
- [tech-stack.md](tech-stack.md) — technology & vendor inventory (NYC.gov shared site + PASSPort on Ivalua + PASSPort Public on S3 + The City Record Online on IIS/ASP.NET). Cross-reference: [TECHNOLOGY.md](../TECHNOLOGY.md) / [technology.html](../technology.html).
- [apis-observed.md](apis-observed.md) — the three PASSPort Public JS data bundles, Socrata SODA over 47 MOCS assets, and the login-walled PASSPort application with no API.
- [crosswalk.md](crosswalk.md) — fruit ↔ APIs ↔ Open Data mapping with coverage verdicts.
- [opendata-mocs.md](opendata-mocs.md) / [opendata-mocs.json](opendata-mocs.json) — all 47 MOCS Open Data assets with columns, freshness, and the DCAS-owned City Record dataset.
- [schemas/](schemas/) — `solicitation` · `vendor` · `contract` · `doing-business-entity` · `discretionary-award` · `city-record-notice` · `proposal-submission` (net-new write) (+ shared `_common`, which `$ref`s [nyc-commons](../nyc-commons/) for money, address, agency and borough).
- [openapi/mocs.yaml](openapi/mocs.yaml) — OpenAPI 3.1 contract (12 operations) `$ref`ing each object, with the net-new `submitProposal`.
- [mcp/mocs-mcp.json](mcp/mocs-mcp.json) — design-first MCP server definition (12 agent tools; artifact, not a deployment).
- Live API: 9 read operations at https://api.nyc.apievangelist.com/mocs — try them on the [Live API tab](https://nyc.apievangelist.com/mocs/#live).

## What was found

1. **The live data already leaves PASSPort, as JavaScript.** PASSPort Public (`a0333-passportpublic.nyc.gov`, static on S3) loads `rfxData.js` (12,772 solicitations), `vendorData.js` (37,813 vendors) and `contractData.js` (64,369 contracts). `rfxData.js` had `Last-Modified: 2026-12-18`. That is 34 MB of positional arrays, with no API and no pagination, and none of it is on NYC Open Data.
2. **The Open Data shelf is frozen.** 47 MOCS-labeled assets; **45** have no data update in over a year. Only the Doing Business tables are live (Monthly).
3. **The transaction system is a vendor product.** PASSPort (launched 2017) runs on **Ivalua** and is login-walled. Vendor enrollment and bid/proposal submission are UI-only.
4. **Adjacent records sit elsewhere.** The City Record Online dataset (`dg92-zbpx`) is labeled **DCAS**. Spend and payments are in the Comptroller's [Checkbook NYC](https://www.checkbooknyc.com/) ([comptroller.nyc.gov](https://comptroller.nyc.gov/)).

**The gap is shape, not supply.** The rows exist and are refreshed daily. They are bundled for a DataTables dashboard rather than published as resources.

| | **DDC** | **MOCS** |
|---|---|---|
| Platform | NYC.gov Livesite + citywide PASSPort, City Record, Checkbook | NYC.gov site + PASSPort (Ivalua) + PASSPort Public (S3 JS bundles) + CROL |
| Core problem | thin, historical data; transactions on systems DDC does not own | live data published daily, but as JS bundles; Open Data stale; write locked in a vendor UI |
| Modernization verb | **surface** | **unbundle** |

## Reverse-engineered entities

`Solicitation` (EPIN) · `Vendor` (PASSPort Supplier-ID, FMS vendor code) · `Contract` (contract id → Checkbook) · `DoingBusinessEntity` · `DiscretionaryAward` · `CityRecordNotice` (DCAS-published) · `ProposalSubmission` (net-new B2G write; `submitProposal`).

## Method & caveats

Outside-in crawl with a browser UA; `robots.txt` on nyc.gov disallows only `/html/misc/`. Ivalua was identified from a stylesheet path (`/dist/css/ivalua.min.css`) on the PASSPort login page. PASSPort Public column names came from its `rfx.js` / `vendor.js` DataTables config; `contract.js` exposed no column titles, so `Contract` fields are modeled from observed rows and `5w2t-dbac`. The public RFx browse route returned 200, but its content was not inspected. The brief's figure of "31 stale assets" was **not reproduced**: the measured count is 45. `ProposalSubmission` status values are modeled, not observed. This is a sample, not a full spider.

## Status & next

- **Done (2026-12-18):** assessment ✅ · tech/vendor inventory ✅ · APIs-observed ✅ · Open Data crosswalk (47 + 1) ✅ · JSON Schemas (7 + common) ✅ · OpenAPI 3.1 (12 ops) ✅ · MCP artifact (12 tools) ✅.
- **Next:** a thin SODA-style API over the three PASSPort Public bundles (no PASSPort change needed); then `submitProposal` against PASSPort.
