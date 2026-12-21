# communityboards — Low-Hanging Fruit Assessment

A domain in the [NYC Exploration](../README.md) project. This is an outside-in [low-hanging-fruit assessment](https://apievangelist.com/2016/04/13/formalizing-my-approach-to-identifying-the-low-hanging-api-fruit/) of **NYC's 59 Community Boards** (budget code 499), the most local layer of city government. The boards advise on land use (ULURP), liquor licenses, budget priorities and service delivery. The assessment runs the full design-first method: assessment → tech/vendor inventory → APIs-observed → Open Data crosswalk → JSON Schemas → OpenAPI → MCP artifact.

## Files

- [low-hanging-fruit.md](low-hanging-fruit.md) / [fruit.json](fruit.json) — the fruit index: directory, district lookup, meetings, budget requests, ULURP recommendations, district profiles, and the net-new membership application.
- [tech-stack.md](tech-stack.md) — a platform census of all 59 boards and fingerprints of 14 of them: Livesite, the WordPress multisite, independent WordPress sites, legacy redirects, SiteGround.
- [apis-observed.md](apis-observed.md) — SODA, incidental WordPress/Events Calendar REST, DCP's Profiles stack (CSVs returned 403), and the BP JotForm.
- [crosswalk.md](crosswalk.md) — fruit ↔ APIs ↔ Open Data, with cross-links to [dcp](../dcp/), OMB and [council.nyc.gov](../council.nyc.gov/).
- [opendata-communityboards.md](opendata-communityboards.md) / [.json](opendata-communityboards.json) — 19 board-relevant assets. All of them are published by other offices.
- [schemas/](schemas/) — `community-board` · `board-meeting` · `budget-request` · `land-use-recommendation` · `community-district-profile` · `board-membership-application` (net-new write), plus a shared `_common` that `$ref`s nyc-commons `CommunityDistrict`.
- [openapi/communityboards.yaml](openapi/communityboards.yaml) — the OpenAPI 3.1 contract, 12 operations.
- [mcp/communityboards-mcp.json](mcp/communityboards-mcp.json) — a design-first MCP definition with 12 tools.
- Live API: 6 read operations at https://api.nyc.apievangelist.com/communityboards — try them on the [Live API tab](https://nyc.apievangelist.com/communityboards/#live).

## What was found

**Community boards have no data of their own, and that is the problem to solve.** Each of the 59 boards picks its own web platform. The verified census: 33 Livesite, 9 on the WordPress multisite, 10 independent, 6 legacy redirects, 1 none. Everything machine-readable about the boards is published by CAU, OMB, DCP, the Borough Presidents or the Council. The richest asset is OMB's budget-request register (95,389 rows). The boards' defining act, the ULURP recommendation, has no dataset at all. The only live board-level JSON is incidental WordPress REST, including real meeting events on Brooklyn CB10.

| | **MOER** | **Community Boards** |
|---|---|---|
| Platform | Livesite + SPEED (CARTO) + EPIC portal | 59 boards on Livesite, a WP multisite, independent WP sites and legacy redirects |
| Core problem | data open, but no API, and the workflow is locked | no board owns its data; it is spread across five-plus publishers |
| Modernization verb | expose | **federate** |

## Method & caveats

This is a sample, not a spider. 14 of 59 boards were fingerprinted. The census of the other 45 relies on the CAU directory's `CB Website` field, which is partly stale. QN3 served a SiteGround captcha, so its content was not reached. Three things were **not verified**: whether DCP ZAP records board ULURP votes; the Manhattan, Bronx and Staten Island BP application intakes; and the Charter rules on appointments (up to 50 members, half nominated by Council Members), which are stated from background knowledge. There is no `omb/` folder yet, so the OMB cross-link is pending.

## Status & next

- **Done (2026-12-18):** all 7 steps. 19 OD assets · 6 schemas + common · 12 operations · 12 tools.
- **Next:** a reference federator that reads the CAU directory, the OMB register and the WP events feeds into one BoroCD-keyed API.
