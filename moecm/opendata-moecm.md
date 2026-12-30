# NYC Open Data — Mayor's Office of Ethnic and Community Media (MOECM) Datasets

This file covers every NYC Open Data asset whose **Dataset-Information_Agency = "Mayor's Office of Ethnic and Community Media (MOECM)"**. The label was verified via the Socrata Discovery API on 2026-12-29: the `attribution` query returns `n56u-3hzv` (the other two spell the attribution with a curly apostrophe, "Mayor’s Office …"), and the `Dataset-Information_Agency` facet returns exactly **3** assets, all of type `dataset`. Free-text searches for "MOECM", "ethnic media", "community media", "Local Law 83", "advertising", "marketing directory" and "Latin Media" found no other MOECM asset. Staleness is measured against 2026-12-29. Machine-readable: [opendata-moecm.json](opendata-moecm.json).

The pattern is **published, but not flagged**. The placement-level spend is current through FY2025 and reconciles with MOECM's PDFs; the directory is on Open Data and on the site. What is missing is the link between them: which placements counted as ECM. See [crosswalk.md](crosswalk.md).

| Views | ID | Name | Rows | Cols | Covers | Data updated | Days stale | Stated frequency | Automated |
|--:|---|---|--:|--:|---|---|--:|---|---|
| 10,516 | `gc4z-q69i` | Citywide Marketing Directory | 293 | 10 | directory as of 2025-04-01 (+4 later) | 2025-09-30 | 455 | Annually | No |
| 3,821 | `9tn4-3mgm` | Local Law 83 – FY 2020-2022 Historical ECM Agency Ad Spend by Agency | 142 | 6 | FY2020 → FY2022 | 2023-02-17 | 1,411 | Historical data | No |
| 3,659 | `n56u-3hzv` | Local Law 83 - City Agency Advertising Spend | 23,680 | 14 | FY2023 → FY2025 | 2025-12-31 | 363 | Annually | No |

Downloads: 8,468, 4,681 and 3,097. All three are filed under **City Government**. None carries an address, BBL, BIN or coordinates.

## Local Law 83 - City Agency Advertising Spend: `n56u-3hzv`

"MOECM functions as financial oversight for all City of New York media placement spend … This dataset as well as the dashboards found in this portal reflects the media placement spend of city agencies that had marketing campaigns and their individual alignment with LL83's goals." Created 2023-11-24; "Date Made Public: 11/27/2023".

- Columns: `fiscal_year`, `media_placement_vendor_name`, `city_agency`, `ad_campaign_name`, `campaign_purpose`, `media_outlet_name_city_agency_submission_`, `media_outlet_name_standardized_`, `media_type_agency_submission_`, `media_type_standardized_`, `language`, `run_start_date`, `run_end_date`, `quarter`, `net_spend_amount_`.
- Rows by year: FY2023 **10,793**, FY2024 **7,293**, FY2025 **5,594**. `fiscal_year` is text ("FY 2025"); `run_*_date` are M/D/YYYY text; `net_spend_amount_` is number-typed (no "$" text found; 16 negative values).
- **Spend reconciles.** Sums: FY2023 **$70,398,276**, FY2024 **$28,809,453**, FY2025 **$31,700,064**. MOECM's dashboards: $70,398,086, $28,810,280, $31,700,859. For the 12 FY2025 agencies checked, in-scope and total spend match the dashboard to within $20.
- **Spend by medium, FY2025:** Out of Home $6,396,394; Radio $5,957,232; Social Media $4,111,456; TV $3,148,811; Programmatic $2,688,440; Print $2,575,827; Digital Out of Home $2,229,055; Digital Publications $1,972,566; Search $1,335,496; Sports $1,185,000; Job Posting $92,471; Promotional $7,316. FY2023-24 use a coarser vocabulary (`Other`, `Digital`).
- **No ECM column.** The only way to approximate the split is a name join to `gc4z-q69i`, which covers 14.0% / 23.4% / 31.4% of in-scope spend (FY2023/24/25) against MOECM's published 40% / 51% / 57%. Names differ between the two datasets for the same outlet, and the directory is one current edition.
- 50 raw `city_agency` values; 118 vendors (44 in FY2025); 933 standardized outlets; 1,286 campaign names; 138 `campaign_purpose` values; 198 `language` values.
- FY2025's largest placement vendors by spend: Bandujo Advertising + Design $6,434,105; Malone Creative Group $6,196,895; Sound Communications $5,059,332.
- No row ID.

## Citywide Marketing Directory: `gc4z-q69i`

"Local Law 83 of 2021 establishes a goal for City agencies to spend at least 50% of their print, digital, radio and TV advertising budgets with Ethnic and Community Media (ECM) outlets. This is a directory of approved ethnic and community media outlets with which spend counts positively towards the 50% spend goal." Created 2020-11-04.

- Columns: `updated`, `outlet`, `type_of_media`, `languages_served`, `geographic_focus_standard`, `communities_standard`, `community_submission`, `outlet_website`, `outlet_email`, `outlet_phone`.
- `outlet` is unique (293 of 293). `updated`: 2025-04-01 (289), 2025-07-01 (1), 2025-10-01 (3).
- `type_of_media`: Digital Publication 79, Print 70, TV 61, Digital Publication | Print 43, Radio 30, other combinations 10.
- `languages_served`: 42 languages after splitting on " | "; English 208, Spanish 57, Traditional Bengali 16, Hindi 13, Urdu 13, Arabic 13.
- `geographic_focus_standard`: "N/A" for 117 outlets, "NYC - Five Boroughs" for 72; one row reads "Bronx  Brooklyn | Queens" (missing separator).
- `communities_standard`: 19 values, led by Hyper Local 73, Latino 50, South Asian 41.
- Website, email and phone are filled on every row; they are the outlets' general business contacts as the City publishes them (not reproduced here).
- The directory page serves a separate CSV copy (293 rows, Last-Modified 2025-10-06): 290 names identical, 3 differing (two by encoding damage, one by a " Publication" suffix).

## Local Law 83 – FY 2020-2022 Historical ECM Agency Ad Spend by Agency: `9tn4-3mgm`

"Fiscal Year 2022 spans over two administrations. The first half … was per Executive Order 47. The second half … was per Local Law 83." Created 2020-10-16.

- Columns: `fiscal_year`, `agency_name`, `agency_acronym`, `ecm_spend` (share), `ecm_spend_1` ($), `total_ad_spend` ($).
- Rows: FY2020 **51**, FY2021 **45**, FY2022 **46**. (`fiscal_year`, `agency_acronym`) is unique.
- `ecm_spend` is null for 11 FY2020 rows, 7 FY2021 rows and **all 46** FY2022 rows.
- For FY2020-21, `ecm_spend` equals `ecm_spend_1 / total_ad_spend` on every row with a share, so `total_ad_spend` behaves as in-scope spend there, although its description says it covers "both in-scope and out-of-scope media". FY2022 `total_ad_spend` sums to $260,952,727 (the FY2022 report's total spend) and is all media.
- Sums: FY2020 ECM $9,899,366 of $11,793,255; FY2021 $15,425,466 of $19,154,099; FY2022 $23,060,327 of $260,952,727.
- Spelling drift: "Children’s"/"Children's"; CFB as both "Campaign Finance Board" and "Consumer Finance Board"; "Public Enagement Unit".

## Testing the 50% goal

Local Law 83 (Charter § 3303) says each mayoral agency "shall seek to direct at least 50 percent of its total spending on advertising" to ECM outlets, with waivers. MOECM measures it on **in-scope** spend only (print, digital publications, radio, TV), excluding waived spend and out-of-scope media (out-of-home, social, search, job boards, programmatic and others). The test below uses only what the data supports, and all of it is self-reported by agencies and placement vendors.

| FY | Rule | Citywide ECM share of in-scope (published) | Agencies ≥ 50% | Source of the agency count |
|---|---|---|---|---|
| 2020 | EO47 (print, digital) | — | **34 of 40** with a share (report: 35 of 40) | Open Data `9tn4-3mgm` |
| 2021 | EO47 | — | **33 of 38** with a share (report: 30 of 33) | Open Data `9tn4-3mgm` |
| 2022 | EO47 then LL83 | not computable from Open Data | not tested | — |
| 2023 | LL83 | 40% (recomputed 39.5%) | **21 of 38** (recomputed; PDF column prints ≥ 62% for all 38) | FY2023 dashboard PDF |
| 2024 | LL83 | 51% (recomputed 50.8%) | **13 of 32** | FY2024 dashboard PDF |
| 2025 | LL83 | 57% (recomputed 56.8%) | **19 of 29** (report: 19 of 29) | FY2025 dashboard PDF |

"Recomputed" means ECM ÷ in-scope from the same PDF's own columns. The citywide share passed 50% in FY2024 and FY2025. Agencies with in-scope spend below 50%: 17 of 38 (FY2023), 19 of 32 (FY2024) and 10 of 29 (FY2025). Open Data alone can test FY2020-21 and supply the in-scope and total denominators for FY2023 and FY2025, but not the ECM numerator for any LL83 year.

## Related feed: Latin Media Organizations: `9z9b-6hvk` (LMEC)

Owned by the **Latin Media & Entertainment Commission**, not MOECM. 91 rows, created 2011-10-24, last updated **2017-09-16**, category "Recreation"; 4,506 views, 7,405 downloads. Columns include business type (Advertising 19, Production Company 19, Magazine/Newspaper/Publishing 12 …), company name and description, street address, borough (Manhattan 72; "New York" 6; "Jackson Heights" 1), postcode, BBL (87 rows), BIN, NTA, latitude/longitude (88 rows), council district, and contact name, title, phone and fax. It is bound read-only in [bindings.json](bindings.json) without the contact-person columns. Its sibling `799n-b76v` Latin Cultural Organizations (2017-08-11) is out of scope. MOME's Open Data (`tg4x-b46p` Film Permits and others) has no advertising or ECM content.
