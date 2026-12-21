# omb — Low-Hanging Fruit Assessment

Domain in the [NYC Exploration](../README.md) project. An outside-in [low-hanging-fruit assessment](https://apievangelist.com/2016/04/13/formalizing-my-approach-to-identifying-the-low-hanging-api-fruit/) of the **NYC Mayor's Office of Management and Budget (OMB)**, through the full design-first method: assessment → tech/vendor inventory → APIs-observed → Open Data crosswalk → JSON Schemas → OpenAPI → MCP artifact.

## Files

- [low-hanging-fruit.md](low-hanging-fruit.md) / [fruit.json](fruit.json) — the fruit index (budget publications, expense budget, four-year financial plan, revenue, capital, the community board budget request register, and the net-new community board budget request write).
- [tech-stack.md](tech-stack.md) — technology & vendor inventory (NYC.gov Content API SPA + static PDF/XLSX/CSV downloads + Socrata).
- [apis-observed.md](apis-observed.md) — Socrata SODA over 79 datasets, the undocumented NYC.gov Content API, the static download tree, and the one web form.
- [crosswalk.md](crosswalk.md) — fruit ↔ APIs ↔ Open Data mapping with coverage verdicts, and the boundary with the Comptroller and IBO.
- [opendata-omb.md](opendata-omb.md) / [opendata-omb.json](opendata-omb.json) — all 79 OMB Open Data assets + column schemas, sorted by page views.
- [schemas/](schemas/) — one JSON Schema per object: `budget-publication` · `expense-budget-line` · `financial-plan-line` · `revenue-budget-line` · `capital-budget-line` · `community-board-budget-request` (register + net-new write) (+ shared `_common`). Money, fiscal year, geography and BBL `$ref`'d from [nyc-commons](../nyc-commons/).
- [openapi/omb.yaml](openapi/omb.yaml) — OpenAPI 3.1 contract `$ref`ing each object, with the net-new `submitCommunityBoardBudgetRequest`.
- [mcp/omb-mcp.json](mcp/omb-mcp.json) — design-first MCP server definition (10 agent tools; artifact, not a deployment).
- Live API: 7 read operations at https://api.nyc.apievangelist.com/omb — try them on the [Live API tab](https://nyc.apievangelist.com/omb/#live).

## What was found

1. **The data is abundant.** OMB publishes **79** Open Data datasets — the **Expense Budget** (`mwzb-yiwb`, 40,362 views) is among the most-used fiscal tables in the city, alongside the Capital Budget, Revenue Budget & Financial Plan, four-year Expense Financial Plan, headcount, debt, monthly Financial Plan Statements, a 12-table Climate Budgeting suite, and the Register of Community Board Budget Requests.
2. **But it is publication-shaped.** **0 of 79** assets are automated; most update `Other` (29) or `Annually` (28). Each release is a new snapshot with `Publication Date` and budget condition as columns.
3. **The narrative is PDF.** Every release page is a list of PDF volumes plus XLSX files (November 2026 Financial Plan: 8 PDFs + 5 XLSX).
4. **The site already runs on an API.** `nyc.gov/content/omb` is the NYC.gov Content API SPA — the same chassis as [IBO](../ibo/) — so every page is JSON at `apps.nyc.gov/content-api/v1/content/omb/<slug>`. Undocumented, and the body is HTML.
5. **No write.** The only public write is the "Email the Budget Director" form. Community board budget requests are published as a register but have no submission API.

**Reframe (vs. neighbors):**

| | **Comptroller** | **IBO** | **OMB** |
|---|---|---|---|
| Role | what the City *spent* (Checkbook NYC, audits) | independent re-analysis | what the City *plans* to spend |
| Core problem | — | undocumented content API + wide tables | 79 manual snapshots + PDF releases + undocumented content API |
| Verb | — | **formalize** | **structure** |

## Reverse-engineered entities

`BudgetPublication` · `ExpenseBudgetLine` · `FinancialPlanLine` · `RevenueBudgetLine` · `CapitalBudgetLine` · `CommunityBoardBudgetRequest` (register + net-new B2G write; `submitCommunityBoardBudgetRequest`) — join keys **fiscal year + budget condition + agency number + unit of appropriation**; BBL for CB requests.

## Method & caveats

Outside-in crawl with a browser UA (nyc.gov returns 403 to non-browser agents); robots.txt disallows only `/html/misc/`. Pages read through the Content API JSON; one PDF HEAD-checked. Open Data label and all 79 assets verified via the Socrata Discovery API on 2026-12-18. Not verified: the system community boards currently use to enter budget requests, and the internal OMB budget systems (not publicly visible). `revenue-budget-line` and `capital-budget-line` normalize several tables; see `opendata-omb.json` for exact columns.

## Status & next

- **Done (2026-12-18):** assessment ✅ · tech/vendor inventory ✅ · APIs-observed ✅ · Open Data crosswalk (79 datasets) ✅ · JSON Schemas (6 + common) ✅ · OpenAPI 3.1 (10 ops) ✅ · MCP artifact (10 tools) ✅.
- **Next:** a reference implementation over SODA for `listFinancialPlanLines` with condition/publication resolution; then the next domain from [../domains.md](../domains.md).
