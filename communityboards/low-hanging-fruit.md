# Low-Hanging Fruit Index — NYC Community Boards

**Agency:** NYC Community Boards (all 59), budget code 499
**Assessed:** 2026-12-18
**Method:** Outside-in crawl with a browser user agent. `nyc.gov` returns an Akamai `403` to non-browser agents. Robots rules and the `Crawl-delay: 10` on the WordPress multisite were honored. The CAU directory (`ruf7-3wgc`) was pulled and all 59 listed websites classified by platform. A sample of 14 boards (2–3 per borough) was fingerprinted. WordPress REST was probed. The DCP Community Profiles bundle was read, and the needs-statements repo listed through the GitHub API. The Brooklyn, Queens and Manhattan BP membership pages were checked. Open Data was searched through the Socrata Discovery API: 19 relevant assets, with SODA row counts.

Companion artifacts: [tech-stack.md](tech-stack.md), [apis-observed.md](apis-observed.md), [crosswalk.md](crosswalk.md), [opendata-communityboards.md](opendata-communityboards.md).

## Headline findings

1. **59 boards run on at least five web platforms.** 33 are on NYC.gov Livesite. 9 are on a `cb<borough>.cityofnewyork.us` WordPress multisite (WP Engine + Cloudflare; QN3 is on SiteGround instead). 10 run independent sites, and the sampled ones are WordPress. 6 are legacy nyc.gov URLs that redirect. 1 has no website listed.
2. **The most machine-readable surface is an accident.** WordPress `/wp-json` is open on the multisite boards. Brooklyn CB10's The Events Calendar REST returns real upcoming board meetings, and it is the only meeting feed in the domain. Livesite boards have nothing comparable.
3. **No board publishes its own data.** The directory comes from CAU, budget requests from OMB, profiles and boundaries from DCP, and rosters from the Borough Presidents (mostly stale). OMB's budget-request register is strong: 95,389 rows across 26 publications.
4. **The board's defining act has no dataset.** No open dataset carries a board's ULURP recommendation. Only Borough President votes (MN, BK) and DCP ZAP project data exist.
5. **DCP's profile stack is brittle.** Its indicator CSVs returned `403` on the day of the crawl. Needs statements are PDFs in a GitHub repo.

> **Reframe:** a single agency with locked data → *expose.* **Community boards: 59 bodies on five-plus platforms whose data is all published by somebody else → federate.** One BoroCD-keyed contract over CAU + OMB + DCP + BP sources, plus a shared write path.

## The fruit

| # | Name | Entity | Where the data lives | Open Data twin |
|---|---|---|---|---|
| 1 | Board directory | `CommunityBoard` | CAU SODA | 🟡 `ruf7-3wgc` (CAU) |
| 2 | Which board is mine? | `CommunityBoard` | DCP boundaries | ✅ `5crt-au7u` |
| 3 | Meetings & public sessions | `BoardMeeting` | 59 sites; WP events REST on some | ❌ (🟡 WP multisite) |
| 4 | Budget requests & responses | `BudgetRequest` | OMB SODA | ✅ `vn4m-mk4t` (OMB) |
| 5 | ULURP recommendations | `LandUseRecommendation` | Board PDFs | ❌ gap |
| 6 | District profile & needs statements | `CommunityDistrictProfile` | DCP app + GitHub | 🟡 |
| 7 | **Apply to serve on a board** | `BoardMembershipApplication` | 5 BP intakes (JotForm/PDF) | ❌ **net-new (citizen write)** |

Supporting: member rosters (BX `wbau-xy7g`, QN `rps4-dwwk`/`8z5h-tzdr`, MN `3gkd-ddzn`, BK `dy27-rrad`) and participatory budgeting `wwhr-5ven`.

## Reverse-engineered entities

`CommunityBoard` · `BoardMeeting` · `BudgetRequest` · `LandUseRecommendation` · `CommunityDistrictProfile` · `BoardMembershipApplication` (net-new write; `submitBoardMembershipApplication`). Join key: **BoroCD** (nyc-commons `CommunityDistrict`).

## Next

1. JSON Schemas — done ([schemas/](schemas/)).
2. OpenAPI 3.1 with 12 operations, including `findBoardForLocation` and the net-new `POST /membership-applications` — done ([openapi/communityboards.yaml](openapi/communityboards.yaml)).
3. MCP artifact with 12 tools — done ([mcp/communityboards-mcp.json](mcp/communityboards-mcp.json)).
