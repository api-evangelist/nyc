# Low-Hanging Fruit Index — Office of Citywide Event Coordination and Management (CECM)

**Agency:** Mayor's Office of Citywide Event Coordination and Management (CECM), including the Street Activity Permit Office (SAPO). CECM "provides oversight on all event permitting activities", coordinates the primary permitting agencies (SAPO, Parks, MOME, NYPD), runs the Citywide Event Management System (CEMS) that connects them with support agencies, community boards and BIDs, and through SAPO issues permits for street festivals, block parties, farmers markets, plaza events and other events on streets, sidewalks and pedestrian plazas. SAPO began in the Community Assistance Unit (Mayor Dinkins' EO 14, 1990), and SAPO staff are now housed in CECM. Its rules are 50 RCNY Chapter 1, still filed under "Community Assistance Unit".
**Assessed:** 2026-12-29
**Method:** Outside-in crawl (browser UA, paced ~1 request/second). I fetched 47 `nyc.gov/site/cecm/` pages (all 200), parsed four PDFs with `pdftotext` (SAPO rules, FY2026 Local Law 80 Open Culture report, holiday embargo memo, 214-page permitting guide), and fingerprinted CEMS (`nyceventpermits.nyc.gov`), its JavaScript bundles, `plaza-table.js` with its CSV, and CityPay (GET only). I sent the one Find Events JSON request the public page sends on load. I verified the Open Data label `Office of Citywide Event Coordination and Management (CECM)` via the Socrata Discovery API (2 assets) and searched the catalog for related feeds. Nothing was submitted, no login was attempted and no account was created.

Companion artifacts: [tech-stack.md](tech-stack.md), [apis-observed.md](apis-observed.md), [crosswalk.md](crosswalk.md), [opendata-cecm.md](opendata-cecm.md).

## Headline findings

1. **The events are on Open Data automatically, straight from CEMS.** The Discovery API returns exactly **2** CECM assets. `tvpp-9vvx` NYC Permitted Event Information has **5,737** occurrences of 2,081 events and refreshes daily (2026-12-29). `bkfu-528j` Historical has **2,906,868** occurrences of 425,694 events since 2008. Both carry permits from Parks, SAPO, NYPD (parades), MOME (film permits affecting streets 5+ days), Hudson River Park Trust, Governors Island, EDC and Brooklyn Bridge Park.
2. **The current and historical sets do not add up to the whole.** They share **2** row keys. `tvpp-9vvx` keeps only occurrences that have not ended (start 2024-06-30 to 2027-12-30, although its description says "within the next month"). `bkfu-528j` was last refreshed **2026-07-28** although it says "Automation: Yes": September to November 2026 holds **1,087** rows, against **83,520** for the same months of 2025. Events approved after late July that have already ended are in neither dataset.
3. **`event_id` is not a key.** One event spans many rows. `event_id` + start time is unique in both sets (5,737 of 5,737; no duplicate over all 2,906,868 historical rows server-side), so the bindings expose it as `occurrenceId`. **26,082** historical rows (13,876 in 2025) and 156 current rows end before they start.
4. **Nothing before approval is public.** The rules route each application through CEMS to NYPD, FDNY, DSNY, DOT, the community board and any plaza partner (50 RCNY § 1-04(j)). The board "shall notify the applicant in writing", and the applicant has **five business days** to answer, or to appeal a SAPO denial to CECM's Executive Director at 253 Broadway (§ 1-04(h), § 1-06). Boards may require an in-person presentation and neighbor signatures. None of this is visible outside a login: a resident sees a street fair only after it is permitted.
5. **Complaints do not reach the permit.** The FAQ says to call 311 or use the contact form. 311 has no CECM or SAPO agency code. Its only street-event category, "Street Fair Vendor", has **2,574** requests since 2020 (838 in 2025, 725 in 2026 to date), goes to DCWP, and carries no `event_id`.

> **Reframe:** HPD = *expose* a private owned API; MOIA = *publish* what it keeps as files; MOFP = *complete* what it publishes; MOECM = *flag* what it publishes. **CECM = convene.** CEMS is already the City's shared event hub and already publishes every approved event. The work is to open the room where applicants, community boards, agencies and residents meet: pending applications, recommendations, responses and concerns, each tied to the same `event_id`. Also restart the historical refresh.

## The fruit

| # | Name | Entity | Where the data lives | Open Data twin |
|---|---|---|---|---|
| 1 | NYC Permitted Event Information | `PermittedEventOccurrence` | SODA (from CEMS) | ✅ `tvpp-9vvx` |
| 2 | NYC Permitted Event Information - Historical | `PermittedEventOccurrence` | SODA (from CEMS) | 🟡 `bkfu-528j` (stalled 2026-07-28) |
| 3 | CEMS Find Events | `PermittedEventOccurrence` | undocumented JSON | ✅ `tvpp-9vvx` (no sports) |
| 4 | E-Apply | `PermitApplication` | login-only web app | ❌ **net-new write** |
| 5 | Check Application Status | `PermitApplication` | HTML (status behind login) | ❌ gap |
| 6 | Permit process (review, denial, appeal) | `PermitReview` / `ApplicantResponse` | HTML + letters | ❌ **net-new writes** |
| 7 | SAPO rules (50 RCNY Ch. 1) | `EventType` | PDF (wkhtmltopdf) + rules site | — |
| 8 | Fees page | `EventType` | HTML | ❌ gap |
| 9 | Permit deadlines page | `EventType` | HTML | ❌ gap |
| 10 | Permit type pages (14) | `EventType` | HTML | ❌ gap |
| 11 | Pedestrian plazas + `plazas.csv` | `PedestrianPlaza` | HTML + undocumented CSV | 🟡 `k5k6-6jex` (DOT; no level) |
| 12 | Parks Permit Areas (DPR) | `PermitArea` | SODA | ✅ `c5vm-g2dk` |
| 13 | Community Notices | `CommunityNotice` | HTML + 4 PDFs | ❌ gap |
| 14 | Holiday permit embargo | `PermitEmbargo` | PDF memo | ❌ gap |
| 15 | FY2026 Local Law 80 Open Culture report | `PermittedEventOccurrence` | PDF (2 pages) | 🟡 reconciles with `bkfu-528j` |
| 16 | Comprehensive Event Permitting Guide 2026 | `EventType` | PDF (214 pages) | — |
| 17 | Newsletter archive | `CommunityNotice` | 19 PDFs | — |
| 18 | Contact CECM form | `EventConcern` | nyc-mailform | ❌ **net-new write** |
| 19 | 311 "Street Fair Vendor" (311/DCWP) | `StreetFairVendorComplaint` | SODA | ✅ `erm2-nwe9` subset |
| 20 | CityPay SAPO payments | `PermitApplication` | payment app | — |
| 21 | Enforcement page | `EventConcern` | HTML | — |
| 22 | Mayor's Executive Order page | — | HTML (stale, 2021) | — |
| 23 | Submit a permit application | `PermitApplication` | — | **net-new** |
| 24 | Record a community board recommendation | `PermitReview` | — | **net-new** |
| 25 | File comments or an appeal | `ApplicantResponse` | — | **net-new** |
| 26 | Report a concern about an event | `EventConcern` | — | **net-new** |

## Notes on the fruit

- **Two seams in the event data.** (a) A row is an occurrence: `community_board`, `police_precinct` and `cemsid` are comma-terminated lists ("03,", "25, 28,"), and `event_location` joins several spaces with commas. (b) Locations are text. SAPO uses "STREET between A and B", which parses for 129 of 150 current SAPO rows. Parks uses "Park: Facility", which resolves through `cemsid` to `c5vm-g2dk` for 2,236 of 6,552 current references; the rest are athletic fields with no public `cemsid`.
- **Find Events and Open Data are the same data, not the same view.** For 2026-12-29, Find Events returned 55 events; `tvpp-9vvx` has 139 active occurrences; 54 are in both. Find Events has no sports type, so 45 Sport - Youth and 15 Sport - Adult occurrences never appear. Its date picker stops at 2027-04-28.
- **SAPO volume.** Distinct SAPO events per year in `bkfu-528j`: 2019 5,423; 2020 1,183; 2021 4,771; 2022 6,659; 2023 5,740; 2024 6,062; 2025 6,318. In FY2026: Street Event 2,050, Block Party 1,468, Production Event 1,115, Plaza Event 360, Religious Event 313, Single Block Festival 243, Plaza Partner Event 211, Street Festival 160, Open Street Partner Event 150.
- **Fees and deadlines are published three times and differ.** The fees page caps Production Events with curb lane or sidewalk at "$1,000 if over 3 days"; the § 1-08(c) table does not. The deadlines page omits Civic (14 days) and Charitable (30 days) events, which § 1-03(c) sets. Plaza fees run from $1,000 (Level D, outer boroughs, medium or small) to $31,000 (Level A, large) per plaza block. Street events cost $3,100 / $11,000 / $25,000; Extra Large events up to $66,000 per location; festivals 20% of vendor fees; and everything has a $25 non-refundable processing fee.
- **Plazas are counted three ways.** The plazas page says 4 Bronx, 20 Brooklyn, 21 Manhattan and 7 Queens plazas (52), and none in Staten Island. CECM's own `plazas.csv`, which drives the borough tables, has 7 / 30 / 36 / 17 (90). DOT's `k5k6-6jex` has 93, including one in Staten Island. One CSV row still carries a Times Square availability restriction for "May 5th – November 5th, 2020".
- **Stale pages.** The Street Festival page: "You may only apply, if your event took place in 2016" (the office history dates the moratorium to events "not held in 2012"). The E-Apply login: 2021 COVID-19 limits ("outdoor social gathering limit is 500 people"). The Mayor's Executive Order page: 2021's Key to NYC (EO 225). The home page: a hidden Livesite exception, and on 2026-12-29 a cached "TODAY NOV 28".
- **How residents and boards are told.** Community boards are notified through CEMS that an application is available for review (§ 1-04(g)). Residents get approved events on Open Data and Find Events, two live community notices (Times Square New Year's Eve, Dyker Heights Lights), a monthly newsletter (19 issues archived), and links to Notify NYC and 311. Embargoes are a memo to agencies (2026-11-25 to 2027-01-03).
- **Reconciliation.** The FY2026 Local Law 80 report's 23 Open Culture permits match `bkfu-528j` (23 distinct SAPO Open Culture events in FY2026). Its "over 6,400" SAPO permits compare with 6,352 distinct SAPO events. Its 26 applicants (19 granted, 7 not) are not in any dataset.

## Net-new writes (only where a real manual process was observed)

| Write | Replaces | Evidence |
|---|---|---|
| `submitPermitApplication` → `PermitApplication` | E-Apply account + questionnaire + uploads + $25 CityPay fee; offline by phone, certified check or money order | E-Apply page, permit process page, FAQ, `/cems/Login` |
| `submitCommunityBoardRecommendation` → `PermitReview` | Board or plaza-partner review in CEMS, in-person presentations, neighbor signatures, and the written notice to the applicant | 50 RCNY § 1-04(g)-(i); Check Application Status page |
| `submitApplicantResponse` → `ApplicantResponse` | Written comments within 5 business days of a board or plaza-partner recommendation; written appeal to the Executive Director, 253 Broadway, within 5 business days | § 1-04(h)(1), § 1-06; permit process page; FAQ |
| `submitEventConcern` → `EventConcern` | Contact CECM nyc-mailform (complaint, photo upload) and 311 calls that have no CECM routing | contact page, FAQ, Enforcement page, 311 `erm2-nwe9` |

No write is proposed for the fee payment (CityPay already takes it online), the newsletter sign-up, or embargoes and notices, which CECM publishes rather than receives.
