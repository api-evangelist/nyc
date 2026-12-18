# Crosswalk — Website/System Fruit ↔ APIs ↔ NYC Open Data (MOCEJ)

Built 2026-12-18 from [fruit.json](fruit.json) × [opendata-mocej.json](opendata-mocej.json). Coverage: ✅ open twin · 🟡 partial/stale/not-MOCEJ-owned · ❌ gap.

## The reframe

- **OER (moer):** data open and live, workflow trapped in an owned portal → *expose.*
- **MOCEJ:** data abundant and heavily viewed, but **41 of 46 assets stale**, the operational building laws (LL84/LL97) now **run and published by DOB**, and the website already speaks JSON nobody documented → **curate**: refresh-or-retire the catalog, document the content API, link out to DOB for compliance, and add the one MOCEJ-owned write (EJ plan comments).

## Entity crosswalk

| Entity | Website / System | API today | Open Data | Cov. |
|---|---|---|---|---|
| `BuildingBenchmark` (LL84) | Buildings page → DOB | SODA | MOCEJ `7x5e-2fxh` (2022, stale); **DOB** `5zyy-y8am` (2023+, current), `fvp3-gcb2` | 🟡 custody split with DOB |
| LL97 compliance (covered buildings, reports) | Buildings page → DOB LL97 page | **BEAM portal (DOB)** | — (DOB CBL is an xlsx/portal list; not MOCEJ) | 🟡 DOB-owned — see [../dob/](../dob/README.md) |
| `EmissionsInventoryEntry` | reports-and-publications | SODA | `wq7q-htne` (citywide), `b7aj-ck5a` (municipal) — Annually, last 2025-12-16 | ✅ (just past 1 yr) |
| `ClimateProjection` | climate-threats | SODA | `hmdk-eidg`, `38ps-fnsg` (every 3 years; 2024) | ✅ (on cadence) |
| `FloodVulnerability` | coastal-surge / tidal flooding pages | SODA | `mrjc-v9pm` + map `4vym-qrg3` (2024) | 🟡 stale |
| Future floodplains / SLR layers | climate-threats | SODA | ~25 assets; 2013–2019 maps; `29fz-v4rp`, `xbxf-ev5m` (2026-09); FIRM/PFIRM/LiMWA (2026) | 🟡 mixed |
| `ClimateResource` | `/resources` | **content-api (undocumented JSON)** | — | 🟡 API exists, undocumented |
| Clean Heat / fuel oil / 2010 ZIP energy | — | SODA | `8isn-pgv3`, `psr5-vz6y`, `75g4-kk7x`, `ae3f-9i8x`, `uedp-fegm`, `2pmt-skyq` | 🟡 historical |
| **`EJPlanComment`** | environmental-justice page | **Google Forms + hearings** | — | ❌ **net-new** |

## Implications

1. **Refresh-or-retire.** Publish per-asset status; mark superseded PlaNYC 2013 SLR maps as such.
2. **Hand LL84/LL97 to DOB explicitly** — the MOCEJ contract exposes benchmarks read-only by BBL and links to DOB/BEAM for filing.
3. **Document `apps.nyc.gov/content-api`** as the resources API.
4. **Add `submitEJPlanComment`** — a citizen write with a hard deadline (2027-03-19).
