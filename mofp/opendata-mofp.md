# NYC Open Data — Mayor's Office of Food Policy (MOFP) Datasets

This file covers every NYC Open Data asset whose **Dataset-Information_Agency = "Mayor's Office of Food Policy (MOFP)"**. The label was verified via the Socrata Discovery API on 2026-12-29: both the `attribution` query and the `Dataset-Information_Agency` query return exactly **2** assets, both of type `dataset`. Free-text searches for "food policy", "food", "food pantry", "emergency food", "community food connection", "SNAP", "farmers market", "Health Bucks", "GrowNYC", "greenmarket", "school food", "home delivered meals", "food waste", "food scraps", "Local Law 50", "food standards", "FRESH" and "supermarket" found no other asset under the label. Staleness is measured against 2026-12-29. Machine-readable: [opendata-mofp.json](opendata-mofp.json).

The pattern is **current, but incomplete**. Unlike most mayoral offices in this project, both MOFP assets are fresh and linked from MOFP's own pages. Both are `Automation: No`. What is missing is what MOFP holds elsewhere: spend and supplier origin (in its dashboard workbook), Food Standards compliance and the Local Law 52 metrics (in PDFs). See [crosswalk.md](crosswalk.md).

| Views | ID | Name | Rows | Cols | Covers | Data updated | Days stale | Stated frequency | Automated |
|--:|---|---|--:|--:|---|---|--:|---|---|
| 8,221 | `4kc9-zrs2` | Emergency Food Supply Gap | 786 | 9 | analysis years 2022 → 2025 | 2026-01-02 | 361 | Annually | No |
| 4,885 | `usrf-za7k` | City Agency Food Procurement (Good Food Purchasing Initiative) | 54,340 | 16 | FY2019 → FY2025 | 2026-10-29 | 61 | Annually (data change "As needed") | No |

Downloads: 2,324 and 6,282. Both are filed under **City Government**. Neither carries an address, BBL, BIN or coordinates.

## Emergency Food Supply Gap: `4kc9-zrs2`

"Tracks neighborhood-by-neighborhood levels of unmet food need, alongside the various supplies of food going into each neighborhood. Data is analyzed by Neighborhood Tabulation Area (NTA)." Socrata `publicationDate` is 2024-10-30; the custom field says "Date Made Public: 1/8/2025". The FAQ (2025-03-27) says NYC Opportunity runs the analysis with MOFP, from FeedNYC supply data and Feeding America demand data.

- Columns: `year`, `nta`, `nta_name`, `supply_gap_lbs`, `food_insecure_percentage`, `unemployment_rate`, `vulnerable_population`, `weighted_score`, `rank`.
- Rows by year: 2022 **195**, 2023 **197**, 2024 **197**, 2025 **197**. `nta` is unique within a year.
- **Two NTA vintages.** 2022 uses 2010 NTA codes (4 characters, `BK09` … `SI99`); 2023-2025 use 2020 codes (6 characters, `BK0101` … `SI0305`). 392 distinct codes in all. Washington Heights is `MN35`/`MN36` in 2022 and `MN1202`/`MN1201` afterwards.
- 2022 has 7 null `weighted_score` values and 186 distinct ranks over 195 rows; 2023-2025 have 197 distinct ranks each.
- Citywide sum of `supply_gap_lbs`: 2022 −10,885,221; 2023 64,751,088; 2024 66,593,605; 2025 **78,783,748**. NTAs with a positive gap: 121, 145, 146, **142**.
- 2025 top three by rank: Washington Heights (South) `MN1201`, Soundview-Bruckner-Bronx River `BX0901`, Bensonhurst `BK1101`.
- Percentages are fractions (`0.262888860837351`).

## City Agency Food Procurement: `usrf-za7k`

"An item-by-item list of food items purchased by the City … collected as part of the City's Good Food Purchasing (GFP) initiative." Created 2023-03-22; `publicationDate` 2026-10-29.

- Columns: `agency`, `time_period`, `food_type`, `wri_category`, `wri_category_secondary`, `product_type`, `product_name`, `brand_name`, `distributor`, `vendor`, `mwbe`, `mbe`, `wbe`, `ny_state_spend`, `of_units`, `total_weight_in_lbs`.
- Rows by fiscal year: 2019 3,838 · 2020 12,853 · 2021 5,348 · 2022 7,610 · 2023 7,548 · 2024 7,673 · 2025 9,470. Total weight FY2025: **238,238,128 lbs**.
- `agency` (9 values): Health + Hospitals 22,897 · Department of Homeless Services 14,967 · NYC Public Schools - Office of Food and Nutrition Services 6,591 · Department for the Aging - Home Delivered Meals 4,797 · ACS 2,096 · DOC 1,261 · HRA 990 · DYCD 443 · NYC Public Schools - Division of Early Childhood Education 298. By FY2025 weight, NYCPS OFNS leads (149,244,406 lbs), then HRA (49,621,909).
- 1,497 distinct vendors, 245 distributors, 75 WRI categories. `mwbe = Y` on 2,545 rows; `ny_state_spend = Y` on 24,365.
- **Same rows as the dashboard workbook** (37,197 FY19-23 + 17,143 FY24-25), but **without** the workbook's `Origin Detail` and without any spend. The workbook's `Spend Reported by Vendor` sheet sums to $200,344,491 (FY19) … $341,584,222 (FY25).
- Two categorization eras: `wri_category` is null on all 37,197 FY2019-FY2023 rows; `product_name` is `N/A` on all 17,143 FY2024-FY2025 rows.
- `food_type` has 19 raw values including case variants (`vegetable oils` ×2, `Legumes/Nuts/Seeds` ×301) and `N/A` (1,533) / `N/a` (1).
- 57 rows have negative `of_units` and 28 negative weight (returns/credits). No row ID; identical lines repeat.

## Food datasets other agencies own

MOFP's pages send people to these. None is MOFP's; each owner is named as Socrata attributes it.

| ID | Name | Owner | Rows | Data updated | Freq. | Bound here |
|---|---|---|--:|---|---|---|
| `mpqk-skis` | Community Food Connection (Quarterly Report) | Department of Social Services (DSS) | 120 | 2026-11-18 | Quarterly | ✅ `listEmergencyFoodServiceCounts` |
| `tc6u-8rnp` | Directory of SNAP Centers | Human Resources Administration (HRA) | 13 | 2026-07-01 | Annually | ✅ `listSnapCenters`, `getSnapCenter` |
| `5awp-wfkt` | Cash Assistance, Medicaid, and SNAP - Borough/Community District Report | HRA | 1,947 | 2026-12-08 | Quarterly | ✅ `listSnapCaseloads` |
| `8vwk-6iz2` | NYC Farmers Markets | Department of Health and Mental Hygiene (DOHMH) | 2,218 | 2026-12-10 | Annually | ✅ `listFarmersMarkets` |
| `gqk4-hny9` | SNAP Center Wait Time | HRA | 1,573 | 2026-12-17 | Monthly | — |
| `4c8i-cnte` | SNAP Program Access Index (PAI) | HRA | 20 | 2026-07-29 | Annually | — |
| `if26-z6xq` | Food Scrap Drop-Off Locations in NYC | Department of Sanitation | 591 | 2026-12-29 | As needed | — |
| `cgn7-aehz` | FRESH Food Stores Zoning Boundaries | Department of City Planning (DCP) | 3 | 2025-06-03 | As needed | — |
| `2rd2-9uwy` | Local Law 50 New York State Food Purchasing FY15 | Mayor's Office of Contract Services (MOCS) | 83 | 2015-12-17 | Annually | — (frozen; GFP superseded it) |
| `biv6-d9zt` | 2019 School Food Report LL215 | Department of Education (DOE) | 2,622 | 2022-03-03 | Historical | — |

Not found on Open Data: a list of CFC food pantries and soup kitchens (the live list is an ArcGIS layer and HRA's CFC_ACTIVE.pdf), Health Bucks distribution or acceptance, GrowNYC/Greenmarket data other than DOHMH's market list, Food Standards compliance, and the Local Law 52 metrics.
