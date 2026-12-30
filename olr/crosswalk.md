# Crosswalk — Website Fruit ↔ APIs ↔ NYC Open Data (OLR)

This crosswalk maps the low-hanging fruit on **nyc.gov/site/olr** to two things. The first is the **existing APIs**: Socrata SODA and vendor portals. The second is **OLR's 1 dataset** on NYC Open Data, plus related DCAS and OPA assets. Built 2026-12-30 from [fruit.json](fruit.json) × [opendata-olr.json](opendata-olr.json).

## The reframe: every contract is posted, none is listed as data

- **HPD:** a private, owned REST API behind an Angular app → *expose.*
- **MOFP:** both datasets current, each missing what the office holds → *complete.*
- **CEC:** counted, but kept as prose, images and vendor pages → *tabulate.*
- **CWI:** renamed, with the data left behind under the old name → *revive.*
- **OPA:** every employee's pay is published by name, and no totals are → *aggregate.*
- **OLR:** 94 current agreements as 98 PDF links, with no table behind them → **index.**

Coverage: ✅ strong open twin · 🟡 stale/partial (disconnect) · ❌ gap (no API, no data).

## Entity crosswalk

| Entity | Website | API today | Open Data | Cov. |
|---|---|---|---|---|
| `CollectiveBargainingAgreement` | Recent / Archived Agreements | — | — | ❌ PDF only |
| `RepresentedTitle` | — | SODA | `nzjr-3966` (DCAS, 1,626 represented of 3,399, 2026-12-02) | ✅ (DCAS-owned) |
| `HealthPlan` | Summary of Plans | — | — | ❌ PDF |
| `MayoralPersonnelOrder` | Mayoral Personnel Orders | — | — | ❌ PDF, 2015 only |
| `DcpPlanFinance` | — | SODA | `w65z-zif5` (OLR, 40, 2025-04-30) | 🟡 ends 2023 |
| `DcpFee` | Plan Fees page | — | — | ❌ prose |
| `FsaEnrollment` | FSA pages | — | — | ❌ PDF form |
| `HealthBenefitsChange` | Health pages | LeapFile upload | — | ❌ write |

## Cross-domain joins

| From | To | Key | Measured |
|---|---|---|---|
| Agreement labels (e.g. "COBA Unit Agreement", "UFT MOA", "PBA MOU") | DCAS `nzjr-3966.barg_unit` | union short name | Several labels match a `barg_unit` code by eye (ADWA, ALE, CCA, CEA, COBA, CWA, DEA, LBA, OSA, PBA, SBA, SOA, UFT, UPOA, USA, USCA); local-level agreements (e.g. CWA L1180, DC37 L983) need `union_cd`. Not joined programmatically: OLR publishes no codes. |
| `nzjr-3966.descr` | OPA `k397-673e.title_description` ([`../opa/`](../opa/)) | upper-cased title text | ../opa/ measured 567 of 1,557 distinct FY2026 payroll titles matching exactly; payroll has no union column. |
| `nzjr-3966` | [`../dcas/`](../dcas/) `listCivilServiceTitles` | same dataset | Also bound there; ../dcas/ declares `id: "title"`, but `title` has 2,643 distinct values in 3,399 rows. |

No other domain in this project references `w65z-zif5` (`grep -l w65z-zif5 */bindings.json */*.md` outside `olr/` returned nothing).

## Gaps that matter

1. **No agreement table.** "Which contracts expire this year" or "which contract covers this title" can only be answered by reading PDFs.
2. **No shared key.** OLR's labels, DCAS's union codes and OPA's payroll titles do not share an identifier.
3. **Stale benefit data.** The DCP table ends at 2023; no health plan or premium data is published.
