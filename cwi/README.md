# cwi — Low-Hanging Fruit Assessment

Domain in the [NYC Exploration](../README.md) project. An outside-in [low-hanging-fruit assessment](https://apievangelist.com/2016/04/13/formalizing-my-approach-to-identifying-the-low-hanging-api-fruit/) of the **NYC Commission on Women's Issues (CWI)** and its successor, the **Commission on Gender Equity (CGE)**. CWI was created by Executive Order 29 of 2002 (restructuring the 1975 Commission on the Status of Women) and replaced by CGE under Executive Order 10 of 2015; Local Law 67 of 2016 put CGE in the Charter and Local Law 45 of 2020 widened its scope. CGE is now part of the Mayor's Office of Equity & Racial Justice and works on three focus areas: economic justice, health and reproductive justice, and safety. The assessment runs the full design-first method: assessment → tech/vendor inventory → APIs-observed → Open Data crosswalk → JSON Schemas → OpenAPI → MCP artifact → bindings.

## Files

- [low-hanging-fruit.md](low-hanging-fruit.md) / [fruit.json](fruit.json): the fruit index. CWI's orphaned Women's Resource Network dataset, CGE's content-API site, reports, task forces, laws, events, forms, the related pay, WBE and maternal-health datasets, and the two writes.
- [tech-stack.md](tech-stack.md): technology & vendor inventory. The nyc.gov **content-API shell** (Akamai, nginx, Dynatrace, Webtrends, jQuery, Google Translate); **InDesign** PDFs; **nyc-mailform**, **Microsoft Forms** and the **a002-irm** ASP.NET registration app; **women.nyc** on CloudFront behind a **Radware** bot manager.
- [apis-observed.md](apis-observed.md): **Socrata SODA** with one 2018 dataset, and the undocumented **apps.nyc.gov content API** that serves every CGE page as JSON.
- [crosswalk.md](crosswalk.md): fruit ↔ APIs ↔ Open Data (1 CWI dataset, plus OTI's pay table, SBS's WBE list and DOHMH's maternal mortality).
- [opendata-cwi.md](opendata-cwi.md) / [opendata-cwi.json](opendata-cwi.json): the CWI asset with row counts, freshness and columns, and the related datasets other owners publish.
- [schemas/](schemas/): one JSON Schema per object: `resource-organization` · `workforce-pay-band` · `women-owned-business` · `pregnancy-mortality-stat` · `cge-report` · `gender-equity-law` · `task-force` · `cge-event` · `street-harassment-finding` · `workshop-request` · `pay-data-report` (+ shared `_common`, which `$ref`s nyc-commons for Borough, Coordinates, Address, BBL, BIN and CouncilDistrict).
- [openapi/cwi.yaml](openapi/cwi.yaml): OpenAPI 3.1 contract `$ref`ing each object (12 paths / 12 operations).
- [mcp/cwi-mcp.json](mcp/cwi-mcp.json): design-first MCP server definition (12 agent tools; an artifact, not a deployment).
- [bindings.json](bindings.json): each read operation bound to its Open Data source (5 bound, 5 no-source, 2 write).

## What was found

1. **The agency is gone; its dataset is not.** `nyc.gov/site/cwi/index.page` returns 404. The Socrata Discovery API still lists **1** asset under "Commission on Women's Issues (CWI)": `pqg4-dm6b`, the NYC Women's Resource Network Database, **1,147** organizations, last updated **2018-11-07** (2,975 days before 2026-12-30), with 49,524 downloads. There is **no** Open Data label for the Commission on Gender Equity.
2. **The directory is decaying in place.** It has no ID column (1,138 distinct names), 376 rows with no borough, the rest padded to nine characters, and a `women_s_groups` category that is empty in every row. In a 39-URL random sample of its websites, 28 answered 200, 6 returned 403, 1 returned 404 and 4 did not answer.
3. **CGE's site already runs on a JSON API.** `nyc.gov/site/genderequity` redirects to a shell page that jQuery fills from `apps.nyc.gov/content-api` (a nav tree with `lastmod` timestamps, and page bodies). It needs no authentication and has no documentation. Every page body is an HTML fragment, so the laws, task forces and reports inside are not structured data.
4. **CGE's output is all PDF.** The site links **202** distinct PDFs, and all of them load: annual reports for 2015-2017 and 2018-2025, task force reports, the 2020 Pay Equity Report, 12 monthly 2026 newsletters, and guides in 11 languages besides English. The 2024 street harassment survey (**3,736** responses) exists only as a 69-page PDF.
5. **The gender data CGE works from belongs to other agencies.** City pay by gender is OTI's Local Law 18 table (`423i-ukqr`). It holds 2018-2022 data only, and 77.7% of its rows are suppressed. Women-owned businesses are SBS's (6,433 WBE-certified firms), and maternal mortality is DOHMH's. CGE's pages link none of these tables. Local Law 173 of 2025 adds private-employer pay data, and no intake for it was found.

**The gap here is succession.** A renamed agency left its data behind and the new one publishes none. An agent asked "where can a woman in the Bronx find legal help?" gets a 2018 list from a commission that no longer exists. "How does City pay differ by gender?" has an answer in a table CGE does not point to, and that table stops at 2022.

**Reframe (vs. the earlier domains):** HPD = *expose*; MOFP = *complete*; CEC = *tabulate*; MOIA = *publish*. **CWI = revive**: re-home the orphaned directory under CGE, refresh it, and turn the content API CGE already runs into data.

## What the API adds

- **Bound reads (5):** the Women's Resource Network (`pqg4-dm6b`), City workforce pay bands by gender (`423i-ukqr`), women-owned businesses as a list and by account (`ci93-uc8s`, WBE filter, owner names and phones left out), and pregnancy-associated mortality (`27x4-cbi6`).
- **Modelled, no source (5):** reports, gender equity laws, task forces, events, street harassment survey findings.
- **Writes (2):** `submitWorkshopRequest`, which mirrors the real Microsoft Form, and `submitPayDataReport` (net-new, for Local Law 173 of 2025).
