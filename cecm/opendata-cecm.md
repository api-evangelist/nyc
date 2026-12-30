# NYC Open Data — Office of Citywide Event Coordination and Management (CECM) Datasets

This file covers every NYC Open Data asset whose **Dataset-Information_Agency = "Office of Citywide Event Coordination and Management (CECM)"**. The label was verified via the Socrata Discovery API on 2026-12-29: the `Dataset-Information_Agency` facet returns exactly **2** assets, both of type `dataset`. The `attribution` query returns only `tvpp-9vvx`, because `bkfu-528j` has a null attribution. Free-text searches for "CECM", "Citywide Event Coordination", "Event Coordination", "SAPO", "street activity", "permitted event", "street fair", "block party", "special event", "parade", "weekend walks", "events" and "CEMS" found no other CECM asset. Staleness is measured against 2026-12-29. Machine-readable: [opendata-cecm.json](opendata-cecm.json).

The pattern is **an open hub with the meeting rooms closed**. CEMS publishes every approved event automatically. What it does not publish is anything before approval: applications, recommendations, comments and appeals. The historical feed has also stopped refreshing. See [crosswalk.md](crosswalk.md).

| Views | ID | Name | Rows | Cols | Covers | Data updated | Days stale | Stated frequency | Automated |
|--:|---|---|--:|--:|---|---|--:|---|---|
| 66,302 | `tvpp-9vvx` | NYC Permitted Event Information | 5,737 | 13 | occurrences not yet ended (start 2024-06-30 → 2027-12-30) | 2026-12-29 | 0 | Daily | Yes |
| 20,045 | `bkfu-528j` | NYC Permitted Event Information - Historical | 2,906,868 | 13 | 2007-12-31 → 2026-12-27 | 2026-07-28 | 154 | As needed | Yes |

Downloads: 30,074 and 9,708. Both are filed under **City Government**. Neither has an address, BBL, BIN or coordinates: locations are free text.

## NYC Permitted Event Information: `tvpp-9vvx`

"This list contains information on approved event applications that will occur within the next month. Please note that Permitted Film Events only reflect those permits which will impact one or more streets for at least five days." Created 2013-11-06; "Date Made Public: 11/19/2013".

- Columns: `event_id`, `event_name`, `start_date_time`, `end_date_time`, `event_agency`, `event_type`, `event_borough`, `event_location`, `event_street_side`, `street_closure_type`, `community_board`, `police_precinct`, `cemsid`.
- **5,737 rows, 2,081 distinct `event_id`.** A row is one occurrence (a day or a time slot) of an event. `event_id` + `start_date_time` is unique on all 5,737 rows, and that pair is the key of the proposed `getEventOccurrence` route.
- **"Within the next month" is not what it holds.** Starts by month: 2024-06 1, 2026-09 1, 2026-11 9, 2026-12 375, 2027-01 4,190, and then 1,141 rows from 2027-02 through 2027-12. The set behaves as "approved and not yet ended". For example, a Parks closure that started 2024-06-30 is still listed because it ends 2026-12-31.
- By agency: Parks Department 5,562, Street Activity Permit Office 150, Mayor's Office of Media & Entertainment 14, Police Department 10, Hudson River Park Trust 1. By type: Sport - Youth 2,407, Special Event 2,151, Sport - Adult 1,005, Street Event 62, Farmers Market 39, Plaza Partner Event 24, Theater Load in and Load Outs 14, Religious Event 13, Production Event 12, Parade 4, others 6.
- `community_board`, `police_precinct` and `cemsid` are comma-terminated lists ("03,", "25, 28,"). 97 rows name more than one board, and 440 rows name more than one `cemsid`. `cemsid` is null on 127 rows (117 of them SAPO).
- `street_closure_type` is "N/A" on 5,577 rows. The rest: Sidewalk and Curb Lane Closure 65, Full Street Closure 32, Curb Lane Only 23, Pedestrian Plaza 23, Partial Sidewalk Closure 16, Sidewalk and Street Closure 1.
- 156 rows end before they start.
- No organizer, sponsor or contact column.

## NYC Permitted Event Information - Historical: `bkfu-528j`

"This list contains information on approved event applications from 2008 … For a current list of events, please refer to NYC Permitted Event Information dataset." Created 2017-09-11. Same 13 columns as `tvpp-9vvx`.

- **2,906,868 rows, 425,694 distinct `event_id`.** A server-side `GROUP BY event_id, start_date_time HAVING count > 1` returns nothing, and no start time has non-zero seconds, so the minute-level `occurrenceId` is also unique.
- Rows by start year: 2008 52, 2009 120, 2010 99, 2011 17, 2012 2,924, 2013 69,827, 2014 185,561, 2015 194,249, 2016 208,532, 2017 216,893, 2018 225,388, 2019 233,110, **2020 56,091**, 2021 264,779, 2022 286,881, 2023 281,700, 2024 275,986, 2025 278,449, 2026 126,209. Real coverage starts in 2013.
- By agency: Parks 2,771,475; SAPO 120,956; NYPD 9,424; MOME 2,660; Hudson River Park Trust 1,418; Trust for Governor's Island 914; EDC 20; Brooklyn Bridge Park 1. By type, 46 values: Sport - Youth 1,570,328, Sport - Adult 669,993, Special Event 540,364, Street Event 24,847, Block Party 22,978, Farmers Market 22,485, Production Event 11,682, Parade 7,249, … Weekend Walk 256, Grid Request 1.
- `street_closure_type` (9 values) and `event_street_side` (6 values) are both mapped in full. `event_borough` is blank on 209 rows.
- **26,082 rows end before they start**, for example a 2013 race with start 19:00 and end 16:00 on the same day. By year: 2014 has 4,454, **2025 13,876** and 2026 4,581.

## Do the two sets overlap or leave a gap?

| Check | Result |
|---|---|
| Row keys (`event_id` + start) in both | **2** of 5,737 current rows (one is the 2024-06-30 Parks closure) |
| Current `event_id`s also in historical | 23 of 2,081 (339 historical rows), mostly multi-month events with August 2026 occurrences |
| Last historical start before the refresh | 2026-07-28 22:00. After it, historical holds only events approved by then: Aug 2026 27,959 rows, Sep 630, Oct 381, Nov 76, Dec 17 |
| Same months a year earlier | Sep 2025 31,751, Oct 32,689, Nov 19,080, Dec 6,465 |
| Current set's earliest active occurrences | it holds only rows that have not ended (2026-12 has 375 rows; 38 started before 2026-12-29) |

**They are complementary, not cumulative, and there is a gap.** `tvpp-9vvx` drops an occurrence once it ends. `bkfu-528j` stopped refreshing on 2026-07-28. So an event that was approved after late July 2026 and has already ended, such as most September to November 2026 street events, sports permits and block parties, is in **neither** dataset. Using the 2025 months as a yardstick, that is on the order of 80,000 occurrences for September to November alone, but that figure is an estimate and not a count. The "Automation: Yes" flag on the historical set does not match a 154-day-old refresh.

## Cross-checks against CECM's own figures

- The FY2026 Local Law 80 Open Culture report says SAPO "approved 23 permits for Open Culture". `bkfu-528j` has **23** distinct SAPO Open Culture events with starts from 2025-07-01 to 2026-06-30. They match.
- The same report says "SAPO approved over 6,400 permits for Fiscal year 2026". `bkfu-528j` has **6,352** distinct SAPO events in that window. That is close, but under the report's figure. A permit and an event may not map one to one, and that was not checked.
- SAPO events per year in the historical set (distinct `event_id`): 2019 5,423; 2020 1,183; 2021 4,771; 2022 6,659; 2023 5,740; 2024 6,062; 2025 6,318. In FY2026 the most common SAPO types were Street Event 2,050, Block Party 1,468, Production Event 1,115, Plaza Event 360 and Religious Event 313.
- On 2026-12-29 the CEMS Find Events search (`POST /cems/api/web/FindEvents`, the request the public page sends when it loads) returned 55 events active that day. `tvpp-9vvx` has 139 active occurrences. 54 events are in both. The 85 that appear only in the dataset are mostly Sport - Youth (45) and Sport - Adult (15), a type the search form does not offer.

## Related feeds (other owners)

| ID | Name | Owner | Rows | Updated | Why it is here |
|---|---|---|--:|---|---|
| `c5vm-g2dk` | Parks Permit Areas | DPR | 3,370 | 2026-12-14 | "a single geographic area for which an event permit can be requested in the Citywide Event Management System (CEMS)". It joins `cemsid`. 2,236 of 6,552 current `cemsid` references resolve; the rest point at athletic fields (`qnem-b8re` has no `cemsid` column). Bound. |
| `k5k6-6jex` | NYC DOT Pedestrian Plazas - Polygon | DOT | 93 | 2026-12-02 | The plazas SAPO permits. It has no permit level. CECM's undocumented `/assets/cecm/data/plazas.csv` has 90 plazas with level A-D (A 2, B 20, C 28, D 40) and availability; 69 of its names match DOT exactly. Bound as partial. |
| `erm2-nwe9` | 311 Service Requests from 2020 to Present | 311 / OTI | 2,574 (filtered) | 2026-12-29 | Descriptor "Street Fair Vendor" (Consumer Complaint, DCWP 2,535 / DCA 39) is the only 311 category about street events: 2020 61, 2021 170, 2022 91, 2023 268, 2024 421, 2025 838, 2026 725. No 311 agency code is CECM or SAPO. Bound with `where`. |
| `tg4x-b46p` | Film Permits | MOME | 21,316 | 2026-12-29 | MOME's own permits, released with an intentional three-month delay. Already bound in [../mome/](../mome/), so it is not rebound here. Only film permits that affect streets for 5+ days reach `tvpp-9vvx`. |
| `6v4b-5gp4`, `w3wp-dpdi` | Public Programs Division Special Events; NYC Parks Public Events – Upcoming 14 Days | DPR | — | 2026-12-26; 2026-12-29 | Parks' own programming, not permits. `w3wp-dpdi` is bound in [../nycgovparks.org/](../nycgovparks.org/). |
| `uiay-nctu` | Open Streets Locations | DOT | — | 2026-12-01 | DOT's program. Open Street Partner Event rows (1,592 historical) are its SAPO-permitted side. Not bound here. |

Not found on Open Data: NYPD parade or sound permits (no dataset matched "parade"), DOT Weekend Walks (256 "Weekend Walk" rows exist in `bkfu-528j`, but DOT has no dataset), SAPO applications, community board recommendations, the fee schedule and the plaza levels.
