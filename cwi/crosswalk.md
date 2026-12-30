# Crosswalk — Website Fruit ↔ APIs ↔ NYC Open Data (CWI / CGE)

This crosswalk maps the low-hanging fruit on **nyc.gov/content/genderequity** and the tools it links to two things. The first is the **existing APIs**: Socrata SODA and the apps.nyc.gov content API. The second is the **1 CWI dataset** on NYC Open Data, plus the related datasets owned by OTI, SBS, DOHMH and DCAS. Built 2026-12-30 from [fruit.json](fruit.json) × [opendata-cwi.json](opendata-cwi.json).

## The reframe: renamed, not re-homed

- **HPD:** a private, owned REST API behind an Angular app → *expose.*
- **MOFP:** both datasets current, each missing what the office holds → *complete.*
- **CEC:** counted, but kept as prose, images and vendor pages → *tabulate.*
- **MOIA:** live CSVs only its own widgets read → *publish.*
- **CWI:** the commission was renamed and its data left behind under the old name; the successor serves its site as JSON and publishes no datasets → **revive.**

Coverage: ✅ strong open twin · 🟡 stale/partial (disconnect) · ❌ gap (no API, no data).

## Entity crosswalk

| Entity | Website | API today | Open Data | Cov. |
|---|---|---|---|---|
| `ResourceOrganization` | — (CWI site 404; CGE does not link it) | SODA | `pqg4-dm6b` (CWI, 1,147, 2018-11-07) | 🟡 **orphaned**, 2,975 days stale |
| `WorkforcePayBand` | 2020 Pay Equity Report (PDF); Pay Equity Cabinet prose | SODA | `423i-ukqr` (OTI, 96,168, data 2018-2022) | 🟡 not CGE's, not linked, stops at 2022 |
| `WomenOwnedBusiness` | — (SBS's program) | SODA | `ci93-uc8s` (SBS, 6,433 WBE) | ✅ not CGE's |
| `PregnancyMortalityStat` | Health & Reproductive Justice prose | SODA | `27x4-cbi6` (DOHMH, 328) | ✅ not CGE's |
| `CgeReport` | Reports / Research / Publications pages; 202 PDFs | content API (HTML) | — | ❌ gap |
| `GenderEquityLaw` | focus-area bullets (34 laws, 2021-2025) | content API (HTML) | — | ❌ gap (Legistar holds the laws) |
| `TaskForce` | focus-area prose | content API (HTML) | — | ❌ gap |
| `CgeEvent` | Get Involved, recap pages | content API (HTML) | — | ❌ gap |
| `StreetHarassmentFinding` | 2024 Survey Report PDF (3,736 responses) | — | — | ❌ **disconnect**: surveyed, published as a PDF only |
| **`WorkshopRequest`** | Request a Workshop → Microsoft Forms | — | — | ❌ write |
| **`PayDataReport`** | 2025 Annual Report (LL 173/174 of 2025) | — | — | ❌ **net-new** |

## Operation ↔ source

| Operation | Status | Source |
|---|---|---|
| `GET /resource-network` | bound | `pqg4-dm6b` (no item route: no unique key) |
| `GET /workforce/pay-bands` | bound | `423i-ukqr` |
| `GET /women-owned-businesses` | bound | `ci93-uc8s` where `certification LIKE '%WBE%'` |
| `GET /women-owned-businesses/{accountNumber}` | bound | `ci93-uc8s.account_number` (11,703 distinct of 11,703) |
| `GET /health/pregnancy-associated-mortality` | bound | `27x4-cbi6` |
| `GET /reports` | no-source | content API + PDFs |
| `GET /laws` | no-source | focus-page HTML; Legistar |
| `GET /task-forces` | no-source | focus-page HTML |
| `GET /events` | no-source | Get Involved HTML; a002-irm; Right To Be |
| `GET /street-harassment/survey-findings` | no-source | 2024 Survey Report PDF |
| `POST /workshop-requests` | write | mirrors the Microsoft Form |
| `POST /pay-data-reports` | write | net-new (Local Law 173 of 2025) |

## Related domains in this project

- [`endgbv/`](../endgbv/): ENDGBV co-chairs the Street Harassment Prevention Advisory Board with CGE and owns 29 Open Data assets on domestic and gender-based violence. None of them is a street harassment table.
- [`sbs/`](../sbs/): owns the M/WBE program and `ci93-uc8s`.
- [`dcas/`](../dcas/): co-chairs the Pay Equity Cabinet and owns `dbpt-pbmd` (EEO-4).
- [`dohmh/`](../dohmh/): owns `27x4-cbi6`.

## Gaps that matter

1. **No owner for the directory.** The only women's-services dataset carries a defunct agency's name.
2. **No CGE dataset at all.** Every CGE number (60 events, 8,717 materials, 3,736 survey responses, 670+ technical-assistance hours) is prose in a PDF.
3. **Pay equity is split across owners.** The City's own pay table belongs to OTI and stops at 2022, and the new private-employer mandate has no intake we could find. CGE coordinates the study of both and publishes neither.
