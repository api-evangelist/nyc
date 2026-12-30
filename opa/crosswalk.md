# Crosswalk — Website Fruit ↔ APIs ↔ NYC Open Data (OPA)

This crosswalk maps the low-hanging fruit on **nyc.gov/site/opa** to two things. The first is the **existing APIs**: Socrata SODA and three login portals. The second is the **2 OPA datasets** on NYC Open Data, plus related DCAS and Comptroller assets. Built 2026-12-30 from [fruit.json](fruit.json) × [opendata-opa.json](opendata-opa.json).

## The reframe: the rows are public, the totals are not

- **HPD:** a private, owned REST API behind an Angular app → *expose.*
- **MOFP:** both datasets current, each missing what the office holds → *complete.*
- **CEC:** counted, but kept as prose, images and vendor pages → *tabulate.*
- **MOIA:** live CSVs only its own widgets read → *publish.*
- **CWI:** renamed, with the data left behind under the old name → *revive.*
- **HRO:** the housing program is done and its data stopped → *closeout.*
- **OPA:** every employee's pay is published by name, and no totals are → **aggregate.**

Coverage: ✅ strong open twin · 🟡 stale/partial (disconnect) · ❌ gap (no API, no data).

## Entity crosswalk

| Entity | Website | API today | Open Data | Cov. |
|---|---|---|---|---|
| `PayrollRecord` | Open Data link on home page | SODA | `k397-673e` (OPA, 7,337,410, 2026-10-29) | 🟡 FY2026 agency names blank |
| `AgencyPayrollSummary` | — | SODA aggregate query only | — (computable from `k397-673e`) | ❌ gap |
| `TitlePaySummary` | — | SODA aggregate query only | — (computable; DCAS `nzjr-3966` ranges) | ❌ gap |
| `AutoFringeBenefit` | — | SODA | `8k4x-9mp5` (OPA, 29,573, 2026-04-17) | 🟡 names in wrong column |
| `PayCalendar` | Holiday & Pay Calendar page | — | — | ❌ PDF |
| `OpaForm` | Forms pages | — | — | ❌ PDF (1 link 404) |
| `TrainingClass` | Training Calendar page | — | — | ❌ PDF |
| `W2DuplicateRequest` | W-2 page | NYCAPS ESS (PeopleSoft) | — | ❌ write |
| `DirectDepositEnrollment` | Direct deposit pages | NYCAPS ESS + PDF | — | ❌ write |
| `RecordsRequest` | Record Requests page | letter | — | ❌ net-new |

## Cross-domain joins

| From | To | Key | Measured |
|---|---|---|---|
| `k397-673e.title_description` | DCAS `nzjr-3966.descr` ([`../dcas/`](../dcas/) `listCivilServiceTitles`) | upper-cased title text | 567 of 1,557 distinct FY2026 payroll titles match exactly; payroll has no title code |
| `k397-673e` | DCAS `ye3c-m4ga` Civil List | agency + title (no shared ID) | Not joined; both named, person-level |
| `k397-673e.payroll_number` | `8k4x-9mp5.cypayroll_num` | payroll number | Fringe carries it only for 2014, 2015, 2020 |

No other domain in this project binds `k397-673e` (`grep -l k397-673e */bindings.json` returned nothing before this folder).

## Gaps that matter

1. **No aggregates.** The common questions (overtime by agency, pay by title) require a named, person-level table.
2. **FY2026 agency names are blank**, and FY2015-FY2017 have no payroll number, so no column keys agency across all years.
3. **Payroll and DCAS titles do not join cleanly**, because payroll publishes title text and no title code.
