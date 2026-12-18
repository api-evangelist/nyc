# Crosswalk — Website Fruit ↔ APIs ↔ NYC Open Data (DOP)

Maps the low-hanging fruit on **nyc.gov/site/probation** and **nyc.gov/site/neon** to (a) the **existing APIs** (Socrata SODA only; contact via the shared mailform relay; FOIL via citywide OpenRecords) and (b) the **18 DOP datasets** on NYC Open Data. Built 2026-12-18 from [fruit.json](fruit.json) × [opendata-dop.json](opendata-dop.json).

## The reframe

- **OER:** open, daily data but the workflow trapped in an owned legacy portal → *expose.*
- **DOP:** open, monthly **performance** data, but the **public service layer** — where the offices are, when the free Nutrition Kitchens open, which Arches partner mentors in your neighborhood — stopped updating in 2017 and now lives only as web prose → **refresh** the place data into live resources, consolidate the 16 parallel metric tables, and add the one write the public is invited to make but can't: volunteer or donate.

DOP's core work — pre-sentence investigations, supervision, violations — is court-ordered casework about individuals. It is correctly **not** public and is **not** modeled here as data or writes.

Coverage: ✅ open twin · 🟡 partial/stale · ❌ gap.

## Entity crosswalk

| Entity | Website | API today | Open Data | Cov. |
|---|---|---|---|---|
| `ProbationOffice` | `/about/locations.page`, `/about/contact-probation.page` | SODA (stale) | `tfbb-gszk` (2017), `su6u-afcg` (2017) | 🟡 stale, no hours/NeON flag |
| `CommunityProgram` | `/community/*`, `/site/neon/*`, `/services/arches.page`, Program Locator | none (Arches SODA stale) | `jign-uhe6` (2017) only | 🟡/❌ prose + PDF |
| `SupervisionMetric` | `/data/data.page` (MMR PDFs) | SODA ×8 | `y3gq-zv28`, `c49b-3kmd`, `u6p4-fsey`, `k72f-2ytm`, `wha7-46h5`, `sefr-5pmx`, `kkwv-djnk`, `vk9f-gvzq` | ✅ live, fragmented |
| `RearrestRate` | `/data/data.page` (LL90 PDF) | SODA ×4 | `gk9u-c3tv`, `c87b-2j3i`, `arhf-esqb`, `7m8q-jgtg` | ✅ live |
| `AnnualCaseSummary` | — | SODA ×2 (+1 stale) | `xsj8-452q`, `5dfs-vnre`; `tngj-drbu` (2013) | ✅ live |
| **`NeonVolunteerOffer`** | `/site/neon/programs/volunteer-donate.page` | **none — no form, no email** | — | ❌ **net-new** (citizen write) |

## Implications for the API-first + MCP proposal

1. **Refresh the place layer.** Offices, NeON sites and programs as live resources with hours ([OpenAPI](openapi/dop.yaml) `/offices`, `/programs`), replacing three 2017 datasets — and giving the Program Locator page a real backing.
2. **Consolidate the metrics.** 8 monthly supervision tables → one `SupervisionMetric` resource with `measure` + `category`; 4 rearrest tables → `RearrestRate`; fix field names (`region`, approved/disapproved).
3. **Add the net-new write** — `createNeonVolunteerOffer` — for an invitation the site already makes.
4. **Hold the privacy line.** Aggregates and public places only; the MCP server instructs agents never to infer an individual's probation status.
