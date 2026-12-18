# Crosswalk — Website/System Fruit ↔ APIs ↔ NYC Open Data (OCS)

Maps the fruit on **nyc.gov/communitysafety** and its four component-office sites to (a) the APIs that exist and (b) NYC Open Data. Built 2026-12-18 from [fruit.json](fruit.json) × [opendata-ocs.json (OCS-labeled assets: none) and absorbed-offices-opendata.json](opendata-ocs.json).

## The reframe

- **OER:** open, live data; workflow trapped in an owned legacy portal → *expose.*
- **OCS:** an umbrella created in March 2026 with **no data under its own name**, over four offices (ONS, OCMH, OPHC, ENDGBV) that kept separate sites, stacks and data labels, and whose flagship programs (B-HEARD, CMS) publish nothing → **converge.**

Coverage: ✅ open twin · 🟡 partial / not OCS-labelled / stale · ❌ gap.

## Entity crosswalk

| Entity | Website / System | API today | Open Data | Cov. |
|---|---|---|---|---|
| `CommunityPartner` (CMS) | `/key-initiatives/crisis-management-system` (HTML bullets) | none | — | ❌ |
| `CommunityPartner` (PATH, ENDGBV) | `/key-initiatives/…` | none | — | ❌ |
| `ServiceLocation` (FJC) | `nyc.gov/content/endgbv` | SODA | `xggi-kgx9` (17c, 5 rows, 2026-11-25) | ✅ ENDGBV label |
| `ServiceLocation` (Resource Directory) | ENDGBV | SODA | `5ziv-wcy4` (35c, "Weekly", data 2019-07-15) | 🟡 stale |
| `CrisisResponse` (B-HEARD) | `mentalhealth.cityofnewyork.us/b-heard` | WP REST (page text only) | — | ❌ |
| `CrisisResponse` (CMS) | `/key-initiatives` | none | — | ❌ |
| `CrisisResponse` (Encampment) | 311 | SODA | `erm2-nwe9` complaint_type `Encampment` | 🟡 OTI/DHS |
| `SafetyIndicator` (DV/GBV) | ENDGBV | SODA | `7t9i-jsfp`, `augs-s4dd`, `qiwj-eg47`, `a35y-93e7` | ✅ ENDGBV label |
| `SafetyIndicator` (violence, hate) | — | SODA (NYPD) | `5ucz-vwe8`, `bqiq-cu78` | 🟡 NYPD |
| `CommunityGrant` | press releases; ENDGBV | SODA (ENDGBV only) | `amg7-28ja`, `i62i-ybk3` | 🟡 OPHC grants press-only |
| **`SupportRequest`** | contact form (media/partnership/general) | none | — | ❌ **net-new** |

## 311 Encampment re-routing (verified via SODA, `erm2-nwe9`)

| Month 2026 | NYPD | DHS |
|---|--:|--:|
| Jun | 3,323 | 1,383 |
| Jul | 3,927 | 1,319 |
| Aug | 4,198 | 792 |
| Sep | 3,693 | 1,679 |
| Oct | 0 | 3,997 |
| Nov | 0 | 4,340 |
| Dec (to 12-17) | 0 | 2,356 |

Query: `$select=agency,date_extract_m(created_date),count(*)` `$where=complaint_type='Encampment' AND created_date>='2026-06-01'`. The data shows the switch after September; an official announcement and OCS's role in it were **not** fetched/verified.

## The mismatch, concretely

| Source | Strength | Weakness |
|---|---|---|
| ENDGBV Open Data | 29 assets, FJC directory BBL-keyed and current | label isn't OCS; most tables are one-off reports; one "Weekly" feed dead since 2019 |
| OCS site (AEM) | clear structure of offices and initiatives | CMS roster is HTML bullets; no data, no API |
| ONS / OCMH WordPress | public REST indexes | content only; plugin/authoring routes exposed |
| NYPD / 311 data | live, high-demand | not OCS's; police framing of community-safety outcomes |

## What to build

1. Converge: one `office`-discriminated model (this folder's schemas) fed by ENDGBV datasets + newly published CMS roster and B-HEARD/CMS aggregates under an OCS label.
2. Fix `5ziv-wcy4` (refresh or relabel its frequency).
3. Add `requestSupport` — non-police, non-emergency, privacy-minimizing.
