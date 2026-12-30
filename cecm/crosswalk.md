# Crosswalk — Website Fruit ↔ APIs ↔ NYC Open Data (CECM)

This crosswalk maps the low-hanging fruit on **nyc.gov/site/cecm** and in the CEMS system it links to two things: (a) the **existing APIs**, meaning Socrata SODA, the undocumented CEMS Find Events JSON and CECM's plaza CSV, and (b) the **2 CECM datasets** on NYC Open Data, plus the related Parks, DOT and 311 feeds. Built 2026-12-29 from [fruit.json](fruit.json) × [opendata-cecm.json](opendata-cecm.json).

## The reframe: the hub is open, the meeting is not

- **HPD:** a private, owned REST API behind an Angular app → *expose.*
- **MOIA:** current tables kept as CSV/PDF files, Open Data frozen → *publish.*
- **MOFP:** datasets current, but each a subset of what the office holds → *complete.*
- **MOECM:** every placement on Open Data, but not the one flag the law turns on → *flag.*
- **CECM:** every approved event flows from CEMS to Open Data automatically, but the steps where applicants, community boards, agencies and residents meet stay behind a login, on paper or in a mail form → **convene.**

Coverage: ✅ strong open twin · 🟡 stale/partial (disconnect) · ❌ gap (no API, no data).

## Entity crosswalk

| Entity | Website / system | API today | Open Data | Cov. |
|---|---|---|---|---|
| `PermittedEventOccurrence` (current) | CEMS Find Events | SODA + **undocumented JSON** | `tvpp-9vvx` (CECM, 5,737 rows, 2026-12-29) | ✅ (Find Events omits sports permits) |
| `PermittedEventOccurrence` (historical) | — | SODA | `bkfu-528j` (CECM, 2,906,868 rows, 2026-07-28) | 🟡 **disconnect**: no refresh since 2026-07-28, so ended events after then are in neither set |
| `PermitArea` | (CEMS location picker, not public) | SODA | `c5vm-g2dk` (DPR, 3,370 rows) | ✅ joins `cemsid` (2,236 of 6,552 current refs) |
| `PedestrianPlaza` | plaza pages + **plazas.csv** | **undocumented CSV** | `k5k6-6jex` (DOT, 93 rows) | 🟡 **disconnect**: level A-D only in the CSV; page counts (52) ≠ CSV (90) ≠ DOT (93) |
| `EventType` (fees, deadlines) | fees, deadlines, 14 type pages; rules PDF | **HTML/PDF** | — | ❌ gap; sources disagree |
| `PermitApplication` | E-Apply (login) | **login-only web app** | — (approved ones surface in `tvpp-9vvx`) | ❌ **net-new** |
| `PermitReview` | process + status pages; rules § 1-04 | **CEMS internal + letters** | — | ❌ **net-new** |
| `ApplicantResponse` | process page; rules § 1-04(h), § 1-06; FAQ | **letters** | — | ❌ **net-new** |
| `EventConcern` | contact form; FAQ → 311 | **mail form** | 311 has no CECM routing | ❌ **net-new** |
| `StreetFairVendorComplaint` | — | SODA | `erm2-nwe9` subset (311 → DCWP, 2,574 rows) | ✅ (not linked to a permit) |
| `CommunityNotice` | community notices page | **HTML/PDF** | — | ❌ gap |
| `PermitEmbargo` | memo PDF | **PDF** | — | ❌ gap |

## Fruit → API → dataset

| Fruit | API | Dataset | Operation |
|---|---|---|---|
| NYC Permitted Event Information | SODA / FindEvents | `tvpp-9vvx` | `listPermittedEvents`, `getEventOccurrence` (bound) |
| NYC Permitted Event Information - Historical | SODA | `bkfu-528j` | `listHistoricalEvents` (bound) |
| Parks Permit Areas | SODA | `c5vm-g2dk` (DPR) | `listPermitAreas` (bound) |
| Pedestrian plazas + plazas.csv | SODA / CSV | `k5k6-6jex` (DOT) | `listPedestrianPlazas` (partial) |
| 311 Street Fair Vendor | SODA | `erm2-nwe9` (311/DCWP) | `listStreetFairVendorComplaints`, `getStreetFairVendorComplaint` (bound) |
| E-Apply pending applications | login | — | `listPermitApplications`, `getPermitApplication` (no-source) |
| Board and agency recommendations | CEMS internal | — | `listPermitReviews` (no-source) |
| Fees / deadlines / rules | — | — | `listEventTypes` (no-source) |
| Community notices | — | — | `listCommunityNotices` (no-source) |
| Holiday embargo | — | — | `listPermitEmbargoes` (no-source) |
| E-Apply application | login web app | — | `submitPermitApplication` (write) |
| Board recommendation + written notice | CEMS + letter | — | `submitCommunityBoardRecommendation` (write) |
| Applicant comments / appeal | letter | — | `submitApplicantResponse` (write) |
| Contact form complaint | nyc-mailform | — | `submitEventConcern` (write) |

## The resident test, and what each source can support

| Question | Open Data alone | CECM site / CEMS | Result |
|---|---|---|---|
| What is permitted on my block this weekend? | ✅ `tvpp-9vvx` by borough + community board + precinct (no geometry) | ✅ Find Events (no sports) | answerable |
| What ran on my block last October? | ❌ for Oct 2026 (gap); ✅ for Oct 2025 and earlier | ❌ | gap since 2026-07-28 |
| Is a street fair proposed for my block, and what did my board say? | ❌ | ❌ (CEMS internal) | not answerable |
| What will a Level C plaza event in Manhattan cost, and when is it due? | ❌ | 🟡 rules PDF + plazas.csv | PDF only |
| I complained about an event: did it reach the permit? | ❌ (311 has no CECM code) | ❌ | not answerable |

## Joins

- **`event_id`** joins `tvpp-9vvx`, `bkfu-528j` and CEMS Find Events (`EventId`). It is an event, not a row. Use `event_id` + start time (`occurrenceId`).
- **`cemsid`** joins event rows to Parks permit areas (`c5vm-g2dk.cemsid`). It is a comma list, and it also points at athletic fields that have no public `cemsid`.
- **Community board** is a number within the borough on event rows ("05,"; "64" is Central Park in Parks data). Parks and DOT use `borocd` (e.g. 355, 302), and 311 uses "05 MANHATTAN". The bindings keep each as published.
- **Plaza name** joins CECM's plazas.csv to DOT's `plazaname` for 69 of 90 plazas, and to SAPO event locations ("Times Square: 42/43 Broadway Pedestrian Plaza …") only by text.
- **No address, BBL, BIN or coordinates** on any CECM row. SAPO locations parse into on/from/to streets (129 of 150 current SAPO rows). The 311 complaints are the only geocoded records here.
