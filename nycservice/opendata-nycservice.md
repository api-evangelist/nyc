# NYC Open Data — NYC Service Datasets

This file covers every NYC Open Data asset whose **Dataset-Information_Agency = "NYC Service"**. The label was verified via the Socrata Discovery API on 2026-12-29: a `Dataset-Information_Agency=NYC Service` query returns exactly **6** assets, all of type `dataset`. A free-text search for "NYC Service" turned up no other asset carrying the label, and no file or link (`href`) assets. Rows are sorted by lifetime page views; staleness is measured against 2026-12-29. Machine-readable: [opendata-nycservice.json](opendata-nycservice.json).

The pattern is a corpus that stopped. **None of the 6 assets is automated.** The two opportunity feeds, the only assets that describe what a resident can do today, were last updated **3,077** and **2,643** days ago. The newest asset is a one-off 2024 survey. Meanwhile the live system (HandsOn Connect over Salesforce) lists **204** current occurrences from **84** organizations, and none of them appears here. See [crosswalk.md](crosswalk.md).

| Views | ID | Name | Rows | Cols | Data updated | Days stale | Stated frequency |
|--:|---|---|--:|--:|---|--:|---|
| 16,573 | `i4kb-6ab6` | NYC Community Based Organizations | 162 | 18 | 2019-10-04 | 2,643 | Every 6 months |
| 7,139 | `bquu-z2ht` | NYC Service: Volunteer Opportunities (Historical) | 665 | 36 (+5 computed) | 2018-07-27 | 3,077 | As needed |
| 5,692 | `72r6-mtgs` | 2019 Volunteers Count Report - Neighborhoods | 544 | 218 | 2021-01-27 | 2,162 | Historical data |
| 5,322 | `shpd-5q9m` | Volunteer Opportunities and Finding Organizations | 460 | 24 | 2019-10-04 | 2,643 | Every 6 months |
| 1,374 | `yunp-vs8g` | 2019 Volunteers Count Report - Boroughs | 544 | 23 | 2021-01-27 | 2,162 | Historical data |
| 495 | `irna-apch` | 2024 Survey of Volunteerism | 94,800 | 9 | 2025-11-24 | 400 | Historical data |

Two assets (`i4kb-6ab6`, `shpd-5q9m`) still promise **"Every 6 months"** and have missed roughly fourteen refreshes.

## Volunteer opportunities: two frozen feeds

- **`bquu-z2ht` (Historical):** 665 rows from the previous NYC Service platform. Every `created_date` is in 2011 (a `$where created_date not like '%2011%'` count returns 0). Keyed on `opportunity_id` (integer) with `display_url` paths like `/opportunities/5211` that no longer resolve on the current site. Fields include `title`, `summary`, `category_desc`, `org_title`, `vol_requests`, `hours`, `recurrence_type`, `start_date_date` / `end_date_date`, `status`, plus the geography spine.
- **`shpd-5q9m`:** 460 rows. **The column labels are shifted.** `opportunity_id` holds the opportunity *title* (e.g. "Adult Education and Job Readiness Projects with New York Cares"), `content_id` holds the HTML *description*, and `requirements` holds HTML. No column is a usable key. It also carries address, `website`, `borough`, lat/long, `community_board`, `council_district`, `census_tract`, `bin`, `bbl` and `nta`.

## Partner organizations: `i4kb-6ab6`

162 community-based organizations: `organization_name`, `mission`, `volunteer_program_description`, address, `website`, and the geography spine. There is no ID column, so the organization name is the only key, and it is the only field shared with the live site's Salesforce Accounts.

## 2019 Volunteers Count: `yunp-vs8g` + `72r6-mtgs`

The same 544 organization-level survey rows (`year_surveyed` = 2019 for all 544), published twice. The Boroughs version has 23 columns, with `total_vounteers` [sic], youth/adult/older-adult splits, organization type, interest areas, populations and boroughs served. The Neighborhoods version has **218** columns: the same fields plus **195 wide per-NTA columns** (`bk_bath_beach` … `si_westerleigh`). In the Boroughs file `total_vounteers` is typed **text**; in Neighborhoods it is a number. The 2014–2018 editions exist only as documents in the reports library.

## 2024 Survey of Volunteerism: `irna-apch`

A long-format crosstab with 94,800 rows over **31** distinct questions (`generic_qid`, `qtext`, `selected_choice`, `valid_submissions`, `option_weight`, `cross_qid`, `cross_analysis_category`, `cross_analysis_weight`, `cross_analyzed_respondent`). It is the only asset newer than 2021, and it is aggregate survey output rather than operational data.
