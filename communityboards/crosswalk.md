# Crosswalk — Board Fruit ↔ APIs ↔ NYC Open Data (Community Boards)

This file maps the low-hanging fruit across the 59 boards' sites to (a) the **APIs that exist today** (SODA, incidental WordPress REST, DCP's Profiles stack) and (b) the **19 board-relevant Open Data assets**. Built 2026-12-18 from [fruit.json](fruit.json) × [opendata-communityboards.json](opendata-communityboards.json).

## The reframe

- **A single agency** (for example MOER): one owner, one platform, data that it either publishes or doesn't → *expose*, *surface*.
- **Community boards**: **59 owners on five-plus platforms, and none of them publishes its own data.** What is known about boards is scattered across CAU (directory), OMB (budget requests), DCP (boundaries, profiles, needs statements), five Borough Presidents (rosters, applications, BP ULURP votes) and the Council (participatory budgeting). → **federate.** Build one BoroCD-keyed contract over all those sources, and give the boards a shared write path.

BoroCD (nyc-commons `CommunityDistrict.borocd`) is the join key that holds this together. It appears, under one name or another, in `ruf7-3wgc`, `vn4m-mk4t`, `5crt-au7u`, ZAP `hgx4-8ukb` (`community_district`), PB `wwhr-5ven`, and nearly every agency dataset that carries a "Community Board" column.

Coverage key: ✅ open twin · 🟡 partial / derived / not board-owned · ❌ gap.

## Entity crosswalk

| Entity | Website / System | API today | Open Data | Cov. |
|---|---|---|---|---|
| `CommunityBoard` | 59 board sites | SODA | `ruf7-3wgc` (CAU, 59 rows) + boundaries `5crt-au7u` | 🟡 open but CAU-owned, website field stale |
| `BoardMeeting` | Board calendars (HTML/PDF; WP events) | WP Events Calendar REST on BK CB10 only | cadence text in `ruf7-3wgc` | ❌ / 🟡 on WP multisite |
| `BudgetRequest` | Needs statements; OMB register | SODA | `vn4m-mk4t` (95,389 rows), `f9xn-fiww` | ✅ (OMB-owned) |
| `LandUseRecommendation` | Board resolutions (PDF) | none | BP only: `gt5i-dmde`, `4j6i-9rmr`; ZAP `hgx4-8ukb` has no board vote | ❌ |
| `CommunityDistrictProfile` | communityprofiles.planning.nyc.gov | CARTO SQL / GitHub; CSVs 403 | `xi7c-iiu2`, `dbdt-5s7j`, `xn3r-zk6y` | 🟡 |
| `BoardMembershipApplication` | Five BP intakes (BK JotForm + PDF) | none | rosters `wbau-xy7g` (BX), `rps4-dwwk` (QN), `8z5h-tzdr`, `3gkd-ddzn`, `dy27-rrad` | ❌ **net-new** |

## Cross-links

- [../dcp/](../dcp/) — boundaries, ZAP/ULURP, Community Profiles, needs statements.
- [OMB](../omb/) — the budget-request register `vn4m-mk4t` and geographic report `f9xn-fiww`; OMB models the net-new `CommunityBoardBudgetRequest` write.
- [../council.nyc.gov/](../council.nyc.gov/) — Council Members nominate half of board appointees; participatory budgeting `wwhr-5ven`; final ULURP vote.
- Borough Presidents — [../manhattanbp/](../manhattanbp/) · [../bronxbp/](../bronxbp/) · [../brooklynbp/](../brooklynbp/) · [../queensbp/](../queensbp/) · [../statenislandbp/](../statenislandbp/) — appointments, rosters, BP ULURP recommendations.
- [../nyc311/](../nyc311/) — every service request is tagged by community board, which feeds the boards' district service cabinets.
