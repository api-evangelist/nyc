# Crosswalk — Website/System Fruit ↔ APIs ↔ NYC Open Data (ENDGBV)

Maps the low-hanging fruit on **nyc.gov/content/endgbv**, the **NYC HOPE** microsite and **Services Finder**, to (a) the **existing APIs** (the apps.nyc.gov content API; the ArcGIS FeatureServer; Socrata SODA) and (b) the **29 ENDGBV datasets** on NYC Open Data. Built 2026-12-18 from [fruit.json](fruit.json) × [opendata-endgbv.json](opendata-endgbv.json).

> Survivor safety: every entity below is aggregate, program, facility or directory data. No survivor-level data is crosswalked or modeled.

## The reframe

- **OER:** data open, workflow trapped in a legacy portal → *expose.*
- **ENDGBV:** the data is *more* live than Open Data suggests — the site is rendered from a JSON API and the HOPE directory updates on ArcGIS — but it is **split**: the live directory and its frozen Open Data copy disagree, programs exist only as page HTML, and the aggregates are scattered over 29 assets of mixed vintage → **reconcile** them into one survivor-safe contract.

Coverage: ✅ open twin · 🟡 partial/stale/historical · ❌ gap.

## Entity crosswalk

| Entity | Website / System | API today | Open Data | Cov. |
|---|---|---|---|---|
| `ServiceProvider` | HOPE Services Finder | **ArcGIS FeatureServer** (live, 159) | `5ziv-wcy4` (306 rows, **2019-07-15**) | 🟡 stale twin |
| `FamilyJusticeCenter` | `/family-justice-centers` | content API (HTML) | `xggi-kgx9` (17c, 2026-11-25) | ✅ |
| `Program` | Programs nav (14) | content API (HTML) | — | ❌ gap |
| `CrisisContacts` | Home, Hotline pages; Finder config | HTML + config (number mismatch) | — | ❌ gap |
| `Indicator` | `/statistics` (23 PDFs), `/reports` | — | `augs-s4dd`, `7t9i-jsfp`, `qiwj-eg47`, `a35y-93e7` (+ historical suite) | ✅ / 🟡 |
| `FundingGrantSummary` | `/home+` | — | `amg7-28ja` (NEW) | ✅ |
| `ParticipantDemographicSummary` | — | — | `i62i-ybk3` (NEW) | ✅ (suppress small cells) |
| **`ProviderListingSubmission`** | Survey123 form | **form only** | — | ❌ **net-new** (B2G, survivor-safe) |

## The mismatch, concretely

| Source | Strength | Weakness |
|---|---|---|
| **Content API** | Public JSON for every page; nav carries `lastmod` | Undocumented; HTML blobs, not typed resources |
| **ArcGIS FeatureServer** | Live (edited 2026-12-18), rich filter flags, honors `address_display` in the app | GIS schema, not an API contract; staff-contact fields in the same layer |
| **Socrata (29 assets)** | Open, aggregate, BBL spine on directories; two fresh funding tables | Resource directory stale since 2019 despite *Weekly* label; most assets one-off historical |
| **Survey123 / event forms** | Working intake | No API; no status for the submitter |

## Implications for the API-first + MCP proposal

1. **One directory, from the live source**, with a public allow-list and confidential-address enforcement ([schemas/service-provider.json](schemas/service-provider.json)).
2. **Typed programs and FJCs** instead of HTML-in-JSON.
3. **Aggregates normalized** into `Indicator` rows (year × category × geography), plus the two Nov 2026 funding tables with small-cell suppression.
4. **Crisis contacts as contract** — a required block, and an MCP instruction to surface them first.
5. **Net-new write:** `submitProviderListing` — organization-level only, verification contact write-only, no survivor-facing write.
