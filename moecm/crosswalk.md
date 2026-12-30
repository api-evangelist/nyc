# Crosswalk — Website Fruit ↔ APIs ↔ NYC Open Data (MOECM)

This crosswalk maps the low-hanging fruit on **nyc.gov/site/ethnicmedia** and the tools it links to two things: (a) the **existing APIs**, meaning Socrata SODA and the directory CSV, and (b) the **3 MOECM datasets** on NYC Open Data, plus LMEC's Latin Media Organizations. Built 2026-12-29 from [fruit.json](fruit.json) × [opendata-moecm.json](opendata-moecm.json).

## The reframe: published, but not flagged

- **HPD:** a private, owned REST API behind an Angular app → *expose.*
- **OSE:** the registry open, the verification partner-only → *expose.*
- **MOIA:** current tables kept as CSV/PDF files, Open Data frozen since 2020 → *publish.*
- **MOFP:** both datasets current and linked, but each a subset of what the office holds → *complete.*
- **MOECM:** every placement on Open Data to the dollar, but not whether it counted toward the law's goal; that verdict is in PDFs → **flag.**

Coverage: ✅ strong open twin · 🟡 stale/partial (disconnect) · ❌ gap (no API, no data).

## Entity crosswalk

| Entity | Website | API today | Open Data | Cov. |
|---|---|---|---|---|
| `AdPlacement` | annual reports (aggregates) | SODA | `n56u-3hzv` (MOECM, 23,680 rows, 2025-12-31) | 🟡 **disconnect**: no ECM flag; FY2024 'Digital' ambiguous for scope |
| `AgencyEcmCompliance` (FY2020-22) | FY2020-22 reports, FY2022 dashboard | SODA | `9tn4-3mgm` (MOECM, 142 rows, 2023-02-17) | 🟡 FY2022 has no share and no in-scope total |
| `AgencyAdSpendSummary` (FY2023-25) | per-agency dashboard PDFs | **PDF** | — | ❌ **disconnect**: computed by MOECM, published as PDF; FY2023 misprinted |
| `AdSpendWaiver` | Waived City Agencies page; FY2022 PDF | HTML | — | ❌ gap (names only after FY2022) |
| `DirectoryOutlet` | directory search | SODA + **CSV** | `gc4z-q69i` (MOECM, 293 rows, 2025-09-30) | ✅ (kept twice; 3 names drift) |
| `LatinMediaOrganization` | — (LMEC, defunct page not checked) | SODA | `9z9b-6hvk` (LMEC, 91 rows, 2017-09-16) | 🟡 frozen |
| **`DirectoryApplication`** | guidelines + checklist; IRM form (closed) | **form + mail** | — (accepted outlets feed `gc4z-q69i`) | ❌ **net-new** |
| **`AdPlacementReport`** | — (quarterly collection, not public) | **unpublished channel** | — (feeds `n56u-3hzv` and the dashboards) | ❌ **net-new** |

## Fruit → API → dataset

| Fruit | API | Dataset | Operation |
|---|---|---|---|
| LL83 City Agency Advertising Spend | SODA | `n56u-3hzv` | `listAdPlacements` (partial) |
| Citywide Marketing Directory | SODA / CSV | `gc4z-q69i` | `listDirectoryOutlets`, `getDirectoryOutlet` (bound) |
| FY2020-22 historical | SODA | `9tn4-3mgm` | `listAgencyEcmCompliance` (partial) |
| FY2023-25 dashboards, annual reports | — | — | `listAgencyAdSpendSummaries` (no-source) |
| Waived City Agencies | — | — | `listAdSpendWaivers` (no-source) |
| Latin Media Organizations | SODA | `9z9b-6hvk` | `listLatinMediaOrganizations` (bound) |
| Directory application | IRM form (closed) | — | `submitDirectoryApplication` (write) |
| Quarterly reporting | not public | — | `submitAdPlacementReport` (write) |

## The LL83 test, and what each source can support

| Question | Open Data alone | MOECM PDFs | Result |
|---|---|---|---|
| Total and in-scope spend per agency, FY2023-25 | ✅ (FY2023, FY2025 exact; FY2024 in-scope not separable) | ✅ | reconciles to within dollars |
| ECM spend per agency, FY2023-25 | ❌ no flag; name join recovers 14-31% of in-scope spend vs published 40-57% | ✅ | PDF only |
| Agencies at or above 50%, FY2023-25 | ❌ | ✅ (FY2023 column misprinted) | 21/38, 13/32, 19/29 (computed from the PDFs' own ECM and in-scope columns) |
| Agencies at or above 50%, FY2020-21 | ✅ `ecm_spend` | ✅ (35/40, 30/33) | Open Data: 34/40, 33/38 |
| FY2022 | ❌ no share, no in-scope total | 🟡 split by administration | not tested |

## Joins

- **Agency acronym** joins `n56u-3hzv`, `9tn4-3mgm`, the waiver lists and the dashboards to the agency domains in this project, after normalization (50 raw spellings in `n56u-3hzv`; `DOE` → NYCPS and `DSS/HRA` → DSS in `9tn4-3mgm`). The dashboards use full names; FY2023's also prints acronyms.
- **Outlet name** should join `n56u-3hzv` to `gc4z-q69i` and does not: the same outlet is spelled differently in each (FY2025 spend "Telemundo" / directory "Telemundo 47", "Univision" / "Univision NY", "El Diario La Prensa" / "El Diario", "WZRC-AM" / "WZRC AM1480"; the directory also prefixes owners, "(iHeart) 106.7 Lite-FM / WLTW-FM"), and the directory is a single current edition, so an outlet dropped or added since a placement ran cannot be told apart.
- **LMEC** carries BBL, BIN, NTA and coordinates; nothing MOECM publishes does.
