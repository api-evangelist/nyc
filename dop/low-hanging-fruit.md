# Low-Hanging Fruit Index — DOP

**Agency:** New York City Department of Probation (DOP) — budget code 781
**Assessed:** 2026-12-18
**Method:** Outside-in crawl (browser UA — `nyc.gov` returns `403` to non-browser agents). Fingerprinted `nyc.gov/site/probation` and `nyc.gov/site/neon` (nginx + Akamai + NYC.gov "Livesite" v22 + Dynatrace + Webtrends). Read Data, Services, Adult/Family Court, Locations, Contact, FAQ, FOIL, Arches, NeON, Nutrition Kitchen, Volunteer/Donate, Program Locator and complaint-form pages. Verified the Open Data agency label `Department of Probation (DOP)` via the Socrata Discovery API (**18** assets, columns pulled; **14** updated since July 2026) and spot-queried SODA. Aggregate data only.

Companion artifacts: [tech-stack.md](tech-stack.md), [apis-observed.md](apis-observed.md), [crosswalk.md](crosswalk.md), [opendata-dop.md](opendata-dop.md).

## Headline findings

1. **Performance data is open and fresh.** 14 of 18 datasets refreshed Sept–Oct 2026: monthly caseload by program, closings by reason/type, investigations, rearrest rates, and annual adult/juvenile summaries.
2. **The "where do I go" layer froze in 2017.** The most-viewed dataset, **Directory of DOP Office Locations** (`tfbb-gszk`, 3,347 views), was last updated 2017-09-16; Arches partners (`jign-uhe6`) and court contacts (`su6u-afcg`) are 2017; Target Community District (`tngj-drbu`) is 2013. Current hours, NeON sites and five Nutrition Kitchens exist only as prose and a PDF.
3. **No DOP API.** Shared Livesite chassis; the Program Locator is a search box with no identifiable data source; the FAQ contains lorem ipsum; the CRC page is "under construction."
4. **Fragmentation and drift in the open feeds.** 16 near-identical metric tables; display "Region" = field `borough`; empty rows.
5. **Net-new write:** `NeonVolunteerOffer` — the Volunteer/Donate page has no form, email or intake.

> **Reframe:** OER = open data, workflow trapped in an owned portal → *expose.* **DOP = open, monthly performance numbers, but a public service directory frozen in 2017 → refresh.** Refresh the place layer into live resources, consolidate the metrics, and add the one write the public is invited to make.

## The fruit

| # | Name | Entity | Where the data lives | Open Data twin |
|---|---|---|---|---|
| 1 | Probation Office & NeON Locations | `ProbationOffice` | locations page (prose) | 🟡 `tfbb-gszk` (2017) |
| 2 | Supervision Caseload by Program Type | `SupervisionMetric` | SODA | ✅ `y3gq-zv28`, `c49b-3kmd` |
| 3 | Supervision Closings | `SupervisionMetric` | SODA | ✅ 4 tables |
| 4 | Investigations | `SupervisionMetric` | SODA | ✅ `kkwv-djnk`, `vk9f-gvzq` |
| 5 | Rearrest Rates | `RearrestRate` | SODA + MMR/LL90 PDFs | ✅ 4 tables |
| 6 | Annual Case Summaries | `AnnualCaseSummary` | SODA | ✅ `xsj8-452q`, `5dfs-vnre` |
| 7 | Community Programs (NeON, Kitchens, Closets, Arches) | `CommunityProgram` | prose + PDF | 🟡 `jign-uhe6` (2017) |
| 8 | DOP Program Locator | `CommunityProgram` | search UI | ❌ backing unverified |
| 9 | **Volunteer / Donate to NeON** | `NeonVolunteerOffer` | page with no intake | ❌ **net-new** |
| 10 | Court & Contact Information | `ProbationOffice` | contact page | 🟡 `su6u-afcg` (2017) |
| 11 | Target Community Districts | `AnnualCaseSummary` | SODA | 🟡 `tngj-drbu` (2013) |
| 12 | Performance Reports (MMR/PMMR, LL89/90) | `RearrestRate` | PDF | — |

## Reverse-engineered entities

`ProbationOffice` · `CommunityProgram` · `SupervisionMetric` · `RearrestRate` · `AnnualCaseSummary` · `NeonVolunteerOffer` (net-new; `createNeonVolunteerOffer`). Geography from nyc-commons. **No entity models an individual probation client.**

## Next

1. JSON Schema per entity — done ([schemas/](schemas/)).
2. OpenAPI 3.1 — done ([openapi/dop.yaml](openapi/dop.yaml)), 10 operations.
3. MCP artifact — done ([mcp/dop-mcp.json](mcp/dop-mcp.json)), 10 tools.
