# Crosswalk — Website Fruit ↔ APIs ↔ NYC Open Data (HRO / CDBG-DR)

This crosswalk maps the low-hanging fruit on **nyc.gov/site/housingrecovery** and **nyc.gov/site/cdbgdr** to two things. The first is the **existing APIs**: Socrata SODA and the `documents.js` array. The second is the **1 HRO dataset** on NYC Open Data, plus the related datasets owned by OMB and SBS. Built 2026-12-30 from [fruit.json](fruit.json) × [opendata-hro.json](opendata-hro.json).

## The reframe: finished program, open grant

- **HPD:** a private, owned REST API behind an Angular app → *expose.*
- **MOFP:** both datasets current, each missing what the office holds → *complete.*
- **CEC:** counted, but kept as prose, images and vendor pages → *tabulate.*
- **MOIA:** live CSVs only its own widgets read → *publish.*
- **CWI:** renamed, with the data left behind under the old name → *revive.*
- **HRO:** the housing program is done and its data stopped; the grant runs to 2029 and a second grant has no data → **closeout.**

Coverage: ✅ strong open twin · 🟡 stale/partial (disconnect) · ❌ gap (no API, no data).

## Entity crosswalk

| Entity | Website | API today | Open Data | Cov. |
|---|---|---|---|---|
| `BuildItBackMilestone` | 10-Year Report (PDF); Sandy page prose | SODA | `ru7m-mpyz` (HRO, 408, 2022-10-14) | 🟡 final, but labelled monthly |
| `CdbgDrProgramAllocation` | Sandy Programs page; Action Plan PDF | SODA | `js7p-g9f6` (OMB, 210, 2026-10-13) | ✅ Sandy only |
| `CdbgDrReimbursement` | QPR PDFs | SODA | `38pn-tyf4` (OMB, 274, 2026-10-13) | ✅ Sandy only |
| `SandyAgencyCost` | — | SODA | `h5f7-3btz` (OMB, 23, 2021-05-04) | 🟡 says quarterly, last 2021 |
| `SandyInundationArea` | — | SODA | `5xsi-dfpx` (SBS, 492, 2015) | ✅ historical |
| `CdbgDrDocument` | Action Plan / QPR pages | documents.js (JS array) | — | ❌ gap |
| `IdaProgramBudget` | Ida Programs page; Ida Action Plan PDF | — | — | ❌ gap |
| `HroReport` | News & Reports page; 13 PDFs | — | — | ❌ gap |
| `DamageReport` | Report Damage Portal | Dynamics portal | — | ❌ write |
| `BackHomeIntake` | Back Home Portal | Dynamics portal | — | ❌ write |
| `ActionPlanComment` | Participate page | email | — | ❌ net-new |

## Operation ↔ source

| Operation | Status | Source |
|---|---|---|
| `GET /build-it-back/milestones` | bound | `ru7m-mpyz` (key `(geo_type, geo_value)`, 408 distinct of 408; no single-column ID, so no item route) |
| `GET /cdbg-dr/sandy/programs` | bound | `js7p-g9f6` (key `(pub_dt, prg)`, 210 of 210) |
| `GET /cdbg-dr/sandy/reimbursements` | bound | `38pn-tyf4` (key `(pub_dt, yr, qurt)`, 274 of 274) |
| `GET /sandy/agency-costs` | bound | `h5f7-3btz` (key `(pub_dt, agy_nm)`, 23 of 23) |
| `GET /sandy/inundation-zone` | bound | `5xsi-dfpx` (no key: `id` = 0 on all 492 rows) |
| `GET /cdbg-dr/documents` | no-source | documents.js + Ida QPR links |
| `GET /cdbg-dr/ida/programs` | no-source | Ida Programs page + Action Plan PDF |
| `GET /reports` | no-source | HRO PDFs |
| `POST /damage-reports` | write | mirrors reportdamage.nyc.gov |
| `POST /back-home/intakes` | write | mirrors backhome.nyc.gov |
| `POST /cdbg-dr/comments` | write | net-new (today an email box) |

## Related domains in this project

- [`omb/`](../omb/): grant manager for CDBG-DR and owner of `js7p-g9f6`, `38pn-tyf4` and `h5f7-3btz`.
- [`hpd/`](../hpd/): led Build It Back Multifamily and partners on Resilient Acquisitions and the Back Home Unit.
- [`nycem/`](../nycem/): runs the Report Damage Portal with HRO and owns the Hazard Mitigation actions database.
- [`mocej/`](../mocej/): leads Resilient Acquisitions and owns the flood maps.

## Gaps that matter

1. **Ida has no tables.** $310,817,000 is being spent with QPRs and an Action Plan as PDFs only.
2. **The document list is code.** Action Plan amendments and QPRs exist only as a JavaScript array and PDFs.
3. **The finished table is labelled live.** `ru7m-mpyz` is correct and final, but says it is a monthly update.
