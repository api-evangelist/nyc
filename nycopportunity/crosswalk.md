# Crosswalk — Website/System Fruit ↔ APIs ↔ NYC Open Data (NYC Opportunity)

Maps the low-hanging fruit on **nyc.gov/site/opportunity**, **ACCESS NYC**, the **NYC Benefits Screening API** and the data tools to (a) the **existing APIs** (Screening API; WordPress REST; Socrata SODA) and (b) the **33 NYC Opportunity assets** on NYC Open Data. Built 2026-12-18 from [fruit.json](fruit.json) × [opendata-nycopportunity.json](opendata-nycopportunity.json).

## The reframe

- **HRA:** open caseload data and open-source rules, but screen → eligibility → apply not bound into one API → *connect.*
- **OER:** open data, no API, workflow trapped in a legacy portal → *expose.*
- **NYC Opportunity:** the **API already exists** — documented, OpenAPI-described, with open-source rules — but it is **gated behind an account request, stateless**, and surrounded by Open Data that **stopped updating** (31 of 33 assets over a year stale; poverty measure ends at 2018) → **open.**

A developer or agent asking "what might this household qualify for, what does SNAP require, and can you send this to HRA so I can apply?" has open content for the second clause, a locked API for the first, and **nothing at all** for the third.

Coverage: ✅ open twin · 🟡 partial/stale/gated · ❌ gap.

## Entity crosswalk

| Entity | Website / System | API today | Open Data | Cov. |
|---|---|---|---|---|
| `BenefitsProgram` | access.nyc.gov/programs | WP REST `/wp/v2/programs` (incidental) | **`kvhd-5fmu`** (34c, **Weekly**) + `yjpx-srhp`; superseded `2j8u-wtju` | ✅ live |
| `ScreeningRequest` | access.nyc.gov/eligibility | **Screening API** `POST /eligibilityPrograms` (token-gated) | `qcqw-kzj6` (href only) | 🟡 gated |
| `ScreeningResult` | screener results page | Screening API response (stateless) | — | ❌ not stored |
| **`ScreeningReferral`** | "share results" email/SMS | WordPress `smnyc-email`/`smnyc-sms` (internal) | — | ❌ **net-new** (citizen write; → HRA `createApplication`) |
| `PovertyMeasureRecord` | Poverty Research Unit, povertyatlas.nyc.gov | none | 14 files 2005–**2018** (`cts7-vksw` latest, 61c) | 🟡 stale |
| `EquityIndicator` | equity.nyc.gov | none | `8ek7-jxw6` (11c, 2023-01) | 🟡 stale |
| `WorkforceMetric` | workforcedata.nyc.gov | none | `r2np-vamf` (7c, 2022-02) | 🟡 stale |
| `SocialServiceSite` | — | none | `y9si-s7ab` (40c, BBL/BIN) + `x882-mwt5`, `3t6s-yb67`, `2bvn-ky2h` (2021-05); FY2018 suite (2019) | 🟡 stale |

## The mismatch, concretely

| Source | Strength | Weakness |
|---|---|---|
| **NYC Benefits Screening API** | Real, owned, OpenAPI-documented, sandbox + bulk, open-source rules | Account request + token; 401 unauthenticated; stateless; docs load `polyfill.io` |
| **Socrata SODA (33 assets)** | Weekly program content keyed by program code; deep poverty microdata | 31 of 33 stale; poverty ends at 2018; frequency labels contradict dates |
| **WordPress REST** | Open, current program content (77) | Undocumented CMS side effect; not a contract |
| **Data tools** | Good public presentation of poverty/equity/workforce | No API |

## Cross-agency

- **[HRA](../hra/)** — HRA's `program.json` already cites `kvhd-5fmu`; HRA's `screenEligibility` models the same screen. This domain is the **owner** of the screen and content; HRA owns the determination and the application (`createApplication` / `apply_for_benefits`). `ScreeningReferral` is the bridge.

## Implications for the API-first + MCP proposal

1. **Open the screen.** Self-serve keys in front of the existing API; same rules, same spec ([OpenAPI](openapi/nycopportunity.yaml) `screenBenefits`).
2. **Make it stateful.** Store `ScreeningResult` with an id and rules version (`getScreening`).
3. **Programs by code** — one owned `/programs/{programCode}` instead of SODA + WordPress.
4. **Refresh and expose the data** — current Poverty Measure, EquityNYC, workforce and service sites as resources with honest freshness.
5. **Add the one net-new write** — `createScreeningReferral`, handing off to HRA.
6. **MCP server** so an agent can answer "what might this family of four qualify for?", "what documents does SNAP need?", and — the point — "save this and send it to HRA so I can apply."
