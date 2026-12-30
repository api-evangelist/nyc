# NYC Open Data — Civic Engagement Commission (CEC) Datasets

This file covers every NYC Open Data asset whose **Dataset-Information_Agency = "Civic Engagement Commission (CEC)"**. The label was verified via the Socrata Discovery API on 2026-12-29: the `Dataset-Information_Agency` facet and the `attribution` query both return exactly **2** assets, both of type `dataset`. Free-text searches for "Civic Engagement Commission", "participatory budgeting", "People's Money", "poll site", "language access", "interpreter", "community board" and "limited english" found no other asset under the label. Staleness is measured against 2026-12-29. Machine-readable: [opendata-cec.json](opendata-cec.json).

The pattern is **frozen and unlinked**. Both CEC assets are the same 2015-2019 American Community Survey extract, published 2021-05-05 and last updated 2022-04-25, though each says "Annually". No page on CEC's site links to either. Nothing CEC runs today (The People's Money, the Voter Language Assistance sites, meetings, trainings) is on Open Data. See [crosswalk.md](crosswalk.md).

| Views | ID | Name | Rows | Cols | Covers | Data updated | Days stale | Stated frequency | Automated |
|--:|---|---|--:|--:|---|---|--:|---|---|
| 11,045 | `ajin-gkbp` | Population and Languages of the Limited English Proficient (LEP) Speakers by Community District | 8,024 | 9 | ACS 2015-2019 | 2022-04-25 | 1,709 | Annually | No |
| 5,207 | `9ji4-nien` | Population of the Limited English Proficient (LEP) Speakers by Community District | 59 | 9 | ACS 2015-2019 | 2022-04-25 | 1,709 | Annually | No |

Downloads: 2,951 and 1,715. Both are filed under **City Government**. Neither carries an address, BBL, BIN or coordinates; both key on `borough_cd_code`.

## Population and Languages of LEP Speakers by Community District: `ajin-gkbp`

"This dataset, derived from the Census Bureau's American Community Survey (ACS), includes information on over 1.7 million limited English proficient (LEP) residents and a subset of that population called limited English proficient citizens of voting age (CVALEP) at the Community District level."

- Columns: `acs_5_year_data_time_period`, `borough`, `borough_cd_code`, `community_district_name`, `language`, `lep_population_estimate`, `of_lep_population`, `cvalep_population_estimate`, `of_cvalep_population`.
- **59 districts x 136 languages = 8,024 rows**, every one `2015-2019`. `borough_cd_code` + `language` is unique. Rows by borough: Brooklyn 2,448, Queens 1,904, Manhattan 1,632, Bronx 1,632, Staten Island 408.
- Citywide LEP by language: Spanish **856,530**, Chinese (incl. Mandarin, Cantonese) 330,921, Russian 108,237, Bengali 59,237, Korean 40,331, Haitian 39,008, Yiddish 30,964, Arabic 28,803, Polish 23,406, Italian 22,687. 25 languages have zero LEP speakers citywide; each district has between 23 and 59 languages with any.
- `of_lep_population` / `of_cvalep_population` are each language's percent of the district's LEP / CVALEP total (they sum to 99.8-100.3 per district).
- Language sums differ from `9ji4-nien`'s district totals in **8** districts (citywide 1,777,871 vs 1,777,994), presumably rounding of separate ACS tables.
- The labels are ACS's (`Haitian`, `Chinese (incl. Mandarin, Cantonese)`), not the VLA program's ("Haitian Creole", "Chinese (Cantonese, Mandarin)").

## Population of LEP Speakers by Community District: `9ji4-nien`

Same description, one row per district.

- Columns: `acs_5_year_data_time_period`, `borough`, `borough_cd_code`, `community_district_name`, `community_district_population`, `total_lep_population_estimate`, `of_population_that_is_lep`, `total_cvalep_population`, `of_population_that_is_cvalep`.
- 59 rows; `borough_cd_code` unique. Citywide: population **8,171,680**, LEP **1,777,994**, CVALEP **894,884**.
- **Mixed units.** `of_population_that_is_lep` is a whole percent (4 to 50); `of_population_that_is_cvalep` is a fraction (0.02 to 0.31). District 101: LEP 3,151 of 60,978 = "5"; CVALEP 1,789 = "0.03".
- Most LEP residents: 407 Flushing, Bay Terrace (121,215; 49%). Highest share: 307 Sunset Park, Windsor Terrace (50%).
- The VLA methodology (amended 2026-04-30) now uses **2019-2023** ACS CVALEP counts by language and says the data "will be updated every three years". This dataset was not updated with it.

## Civic datasets other owners publish

CEC's pages and programs touch these. None is CEC's; each owner is named as Socrata attributes it.

| ID | Name | Owner | Rows | Data updated | Freq. | Bound here |
|---|---|---|--:|---|---|---|
| `rixx-fc37` | Historical Voter Turnout | Campaign Finance Board (CFB) | 107,447 | 2026-12-17 | Annually | ✅ `listVoterTurnout` |
| `mifw-tguq` | Voting/Poll Sites | Board of Elections (BOENY) | 1,231 | 2018-10-29 | As needed | 🟡 `listPollSites`, `getPollSite` (no language services) |
| `wwhr-5ven` | Participatory Budgeting Projects | City Council (NYCC) (attribution blank) | 1,491 | 2017-05-12 | As needed | ✅ `listCouncilPbBallotItems` |
| `qm5f-frjb` | Participatory Budgeting Project Tracker | City Council (NYCC) | 678 | 2018-03-15 | As needed | — |
| `wa6b-r9jh` | Participatory Budgeting Survey Data | City Council (NYCC) | 92,156 | 2019-07-23 | As needed | — |
| `i3a3-qxkf` | Election District Poll Sites | Board of Elections (BOENY) | 5,901 | 2018-10-29 | As needed | — |
| `9hhx-gjf8` | NYC Open Data Plan: Historical Civic Engagements 2023-2025 | Office of Technology and Innovation (OTI) | 300 | 2025-09-15 | Historical | — (no CEC rows) |
| `keb3-v9xt` | NYC Open Data Plan: Civic Engagement Activities (Historical) | OTI | 238 | 2024-10-29 | Historical | — (no CEC rows) |

`rixx-fc37` covers 21 elections (2017 City Primary to 2025 General) at eight geography levels, including 59 community-district CDTAs that join CEC's LEP data. `mifw-tguq` is eight years old; BOE's current poll sites are served by its own finder. The two OTI "civic engagement" sets record agencies' open-data outreach; 41 agencies appear in `9hhx-gjf8`, and CEC is not one of them, although CEC runs "Discovering NYC Open Data" trainings for community boards.

Not found on Open Data: any People's Money data (ideas, ballots, vote counts, projects, voting sites), the VLA poll sites, languages and utilization, the CVALEP allotment table, Commission meetings, community board trainings, and TRIE neighborhoods.
