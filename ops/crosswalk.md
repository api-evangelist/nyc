# Crosswalk — Website/System Fruit ↔ APIs ↔ NYC Open Data (OPS)

## The reframe

OPS's Open Data is not the gap — it is the most cross-cutting corpus in the city. The gap is that it is delivered as reports (PDF, static site) instead of an agency-keyed API, and that resident feedback is not captured as data at all.

## Entity crosswalk

| Entity | Website / System | API today | Open Data | Cov. |
|---|---|---|---|---|
| `PerformanceIndicator` | MMR PDFs, DMMR | SODA only | `rbed-zzin` (28c) + historical `jhjm-vsp8`, `fxdy-q85h`, `n6uf-ruxa`, `gsj6-6rwm`, `phxt-vb3r` | ✅ open, huge |
| `AgencyServiceGoal` | MMR PDFs, DMMR | — | FY17–21 snapshots only | 🟡 frozen |
| `AgencyResource` | MMR PDFs | SODA | `4qmi-txnk`, `nvzu-6t9y`, `2jrp-puwz`, `w4ne-9ea9` | ✅ annual |
| `CapitalProject` | Dashboard page, Power BI | SODA | `fb86-vt7u`, `gyhf-rsr3`, `qj5n-h5qp`, `95tx-snak`, `n7gv-k5yt` | ✅ |
| `FacilityInspection` | Programs page | SODA | `xrwg-eczf` | ✅ BBL-keyed |
| **`CustomerServiceFeedback`** | ASP.NET survey form | **none** | — | ❌ **net-new** |
| MMR additional tables (fleet, procurement, internal controls, rulemaking, paid absence) | PDF | — | — (spending/budget only) | ❌ PDF-only |

## MMR agency code → project folder (from `rbed-zzin`, 2026-12-18)

46 of 56 codes link to an assessed agency. The `x-project-domain` map lives in [schemas/_common.json](schemas/_common.json).

| Code | Folder | Rows | Code | Folder | Rows |
|---|---|--:|---|---|--:|
| NYPD | [nypd](../nypd/) | 137,196 | DSNY | [dsny](../dsny/) | 93,289 |
| DOE | [schools.nyc.gov](../schools.nyc.gov/) | 63,757 | FDNY | [fdny](../fdny/) | 60,606 |
| DEP | [dep](../dep/) | 41,310 | DOHMH | [dohmh](../dohmh/) | 40,161 |
| HRA | [hra](../hra/) | 38,425 | HPD | [hpd](../hpd/) | 26,013 |
| DOB | [dob](../dob/) | 25,984 | DPR | [nycgovparks.org](../nycgovparks.org/) | 25,197 |
| DCWP | [dcwp](../dcwp/) | 19,963 | ACS | [acs](../acs/) | 18,678 |
| DOT | [dot](../dot/) | 17,012 | NYCHA | [nycha](../nycha/) | 13,903 |
| DYCD | [dycd](../dycd/) | 10,516 | DCAS | [dcas](../dcas/) | 10,168 |
| DOF | [dof](../dof/) | 10,125 | LPC | [lpc](../lpc/) | 8,687 |
| TLC | [tlc](../tlc/) | 8,602 | DHS | [dhs](../dhs/) | 7,695 |
| EDC | [edc](../edc/) | 7,486 | DOC | [doc](../doc/) | 7,399 |
| OATH | [oath](../oath/) | 7,227 | NYCHH | [hhc](../hhc/) | 7,070 |
| CCRB | [ccrb](../ccrb/) | 6,210 | DFTA | [dfta](../dfta/) | 6,112 |
| OTI | [oti](../oti/) | 5,902 | CCHR | [cchr](../cchr/) | 5,900 |
| CUNY | [cuny](../cuny/) | 5,642 | OCME | [ocme](../ocme/) | 5,007 |
| SBS | [sbs](../sbs/) | 4,859 | DCP | [dcp](../dcp/) | 4,687 |
| DORIS | [doris](../doris/) | 4,590 | LAW | [law](../law/) | 4,320 |
| DOI | [doi](../doi/) | 4,293 | DDC | [ddc](../ddc/) | 4,266 |
| BIC | [bic](../bic/) | 3,915 | BOE | [vote.nyc](../vote.nyc/) | 3,105 |
| NYCEM | [nycem](../nycem/) | 3,105 | NYPL | [nypl](../nypl/) | 3,091 |
| DVS | [dvs](../dvs/) | 2,287 | DCLA | [dcla](../dcla/) | 2,295 |
| 3-1-1 | [nyc311](../nyc311/) | 2,161 | SCA | [sca](../sca/) | 2,060 |
| BPL | [bklynlibrary](../bklynlibrary/) | 2,025 | QPL | [queenslibrary](../queenslibrary/) | 2,025 |

Unmapped (10): DOP (Probation, not assessed) and initiatives BBB, CARE, FAST, GVB, HON, NNY, RCVY, SNYC, VZ. Not in the MMR: MOER and most mayoral offices, borough presidents, DAs.

## Implications for the API-first + MCP proposal

- `GET /agencies/{agency}/indicators` is the link target every agency's OpenAPI/MCP in this project can cite.
- CORE scores and Capital Projects carry the same agency key, so one join yields "performance + spend + front-door quality" per agency.
- `POST /feedback` adds the missing resident signal beside those numbers.
