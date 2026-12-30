# Low-Hanging Fruit Index — Mayor's Office of Food Policy (MOFP)

**Agency:** Mayor's Office of Food Policy (MOFP): citywide food policy across City agencies, the Good Food Purchasing initiative (Executive Order 8 of 2022), the NYC Food Standards (with DOHMH), the Emergency Food Supply Gap analysis (with NYC Opportunity), Food Forward NYC (the 10-year food policy plan), annual Local Law 52 food metrics, CHEFS, and the Plant-Powered Carbon Challenge
**Assessed:** 2026-12-29
**Method:** Outside-in crawl (browser UA, paced ~1 request/second). I walked `nyc.gov/site/foodpolicy/` breadth-first from the home page: 66 URLs attempted, 64 returned 200, 1 returned 404 (`programs/buying-selling.page`, linked from the home page) and 1 could not be requested (a link with literal spaces, `reports-and-data/Food Education Roadmap.page`). The pages hold 670 distinct links, 259 of them to PDFs (82 under `/assets/foodpolicy/`). I downloaded and parsed the GFP dashboard workbook and vendor template, the Supply Gap FAQ, Food by the Numbers 2025, the 2025 Food Standards Compliance Report, the FY2024-25 Food Forward progress report, the GFP contract attachment and HRA's `CFC_ACTIVE.pdf`. I fetched Food Help NYC's page, bundle and runtime config and read its public ArcGIS layer's metadata and counts. I verified the Open Data label `Mayor's Office of Food Policy (MOFP)` via the Socrata Discovery API (2 assets) and searched the catalog for related feeds. Nothing was submitted, no login was attempted and no account was created.

Companion artifacts: [tech-stack.md](tech-stack.md), [apis-observed.md](apis-observed.md), [crosswalk.md](crosswalk.md), [opendata-mofp.md](opendata-mofp.md).

## Headline findings

1. **MOFP's Open Data is current.** The Discovery API returns exactly **2** MOFP assets. `usrf-za7k` City Agency Food Procurement has **54,340** rows (FY2019-FY2025) and was updated **2026-10-29** (61 days ago). `4kc9-zrs2` Emergency Food Supply Gap has **786** rows (2022-2025) and was updated **2026-01-02** (361 days ago, inside its "Annually" promise). Both are linked from MOFP's own pages. Both say `Automation: No`.
2. **The procurement dataset is a subset of MOFP's own workbook.** `usrf-za7k` matches `Public-Dashboard-Data-for-Download-FY19-25.xlsx` row for row (37,197 + 17,143). It leaves out the workbook's `Origin Detail` and its **Spend Reported by Vendor** sheet: 2,967 agency x vendor totals, **$341,584,222** in FY25 and $200,344,491 in FY19. Open Data has pounds and units, and no dollars. The dashboard says "Data last updated August 27, 2026", the workbook is Last-Modified 2026-06-09, and Open Data 2026-10-29.
3. **The supply gap changes geography mid-series.** 2022 uses 2010 NTA codes (`MN36`), 2023-2025 use 2020 codes (`MN1201`): 392 distinct codes over 786 rows. In 2025, **142 of 197** NTAs show a positive gap (78,783,748 lbs citywide), and rank 1 is Washington Heights (South). The Supply Gap Map is a Tableau Public viz on an individual's profile.
4. **"Where can I get free food?" has an API, but not an open one.** MOFP's home page links Food Help NYC, a React + ArcGIS app (built on Esri-hosted dev/test environments) whose public feature layer holds **531** open pantries and soup kitchens, edited 2026-12-24. HRA's printable list (`CFC_ACTIVE.pdf`, "as of 12/4/26") has **580** program rows (FP=503, SK=77). Neither is on Open Data; DSS publishes only quarterly totals (`mpqk-skis`).
5. **Reporting into MOFP runs on spreadsheets, and reporting out of it on PDFs.** Food vendors return a 19-column Excel template every quarter. Agencies send DOHMH a compliance report and a month of menus every July. The outputs are a 57-page Canva Food Standards Compliance Report (13 agency programs; FY25: 220,587,668 meals and snacks, 95% compliance, self-reported) and a 16-page Canva *Food by the Numbers*.

> **Reframe:** HPD = *expose* a private owned API; NYC Service = *reclaim* rented data; OSE = *expose* the verification; MOIA = *publish* what it keeps as files. **MOFP = complete what it already publishes.** The refresh habit is there. The missing columns (spend, origin, NTA vintage), the PDF tables (compliance, metrics) and the food-help layer are each one step from the datasets MOFP already maintains.

## The fruit

| # | Name | Entity | Where the data lives | Open Data twin |
|---|---|---|---|---|
| 1 | City Agency Food Procurement | `FoodPurchase` | SODA | ✅ `usrf-za7k` (no spend, no origin) |
| 2 | GFP dashboard workbook (XLSX) | `FoodPurchase` / `VendorSpend` | static XLSX | 🟡 items only |
| 3 | Older GFP workbook (`nycdashboard.xlsx`, 2024-02-15) | `FoodPurchase` | XLSX in `/pdf/` | — (not opened) |
| 4 | GFP dashboard | `FoodPurchase` | Power BI Government embed | 🟡 `usrf-za7k` |
| 5 | GFP vendor data templates | `GoodFoodPurchasingReport` | XLSX templates | ❌ **net-new write** |
| 6 | MaetaData Dashboard for City Agencies | — | vendor portal (login) | — |
| 7 | NYC Food Procurement Calendar | — | Airtable | ❌ not read |
| 8 | NY Food Product Database | — | Airtable | ❌ not read |
| 9 | Emergency Food Supply Gap | `SupplyGapNeighborhood` | SODA | ✅ `4kc9-zrs2` |
| 10 | Supply Gap Map | `SupplyGapNeighborhood` | Tableau Public (individual profile) | ✅ `4kc9-zrs2` |
| 11 | Supply Gap FAQ | `SupplyGapNeighborhood` | PDF | — |
| 12 | Food Help NYC finder | `FoodHelpSite` | ArcGIS FeatureServer (531) | ❌ gap |
| 13 | CFC Active Programs list (HRA) | `FoodHelpSite` | PDF (580 rows) | ❌ gap |
| 14 | CFC quarterly service counts | `EmergencyFoodServiceCount` | SODA | ✅ `mpqk-skis` (DSS) |
| 15 | PantryLink Challenge | — | PASSport | — |
| 16 | Access Food / SNAP pages | `SnapCenter` / `SnapCaseload` | HTML → HRA | ✅ `tc6u-8rnp`, `5awp-wfkt` (HRA) |
| 17 | Farmers Markets page | `FarmersMarket` | HTML + DOHMH PDF map | 🟡 `8vwk-6iz2` (DOHMH; no Health Bucks field) |
| 18 | Food Standards Compliance Report 2025 | `FoodStandardsAgencyCompliance` | Canva PDF | ❌ gap |
| 19 | Food Standards menu / nutrition templates | `FoodStandardsComplianceReport` | XLSX templates | ❌ **net-new write** |
| 20 | Food by the Numbers 2025 + Food Metrics Reports 2012-2022 | `FoodMetric` | PDF | ❌ gap |
| 21 | Food Forward NYC + 2-year progress reports | — | PDF | — |
| 22 | NYC FoodNav | `FoodMetric` | Power BI embed | — (not opened) |
| 23 | School Kitchens Dashboard | — | ArcGIS Experience (NYCPS) | — (not opened) |
| 24 | Plant-Powered Carbon Challenge signatories | `PlantPoweredSignatory` | HTML logos (20) | ❌ gap |
| 25 | Contact form | — | nyc-mailform | — (correctly private) |
| 26 | **Submit a Good Food Purchasing report** | `GoodFoodPurchasingReport` | Excel exchange | ❌ **net-new** |
| 27 | **Submit a Food Standards compliance report** | `FoodStandardsComplianceReport` | spreadsheets to DOHMH | ❌ **net-new** |

## APIs & vendors observed (see [apis-observed.md](apis-observed.md), [tech-stack.md](tech-stack.md))

- **Socrata SODA**: 2 current MOFP datasets, plus DSS's CFC counts, HRA's SNAP centers and caseloads, and DOHMH's farmers markets.
- A public **XLSX** behind the GFP dashboard that holds spend and origin.
- An undocumented, query-only **ArcGIS Online FeatureServer** behind Food Help NYC (React + ArcGIS JS on **Azure** storage; runtime config names Esri-hosted dev/test/demo environments).
- BI embeds: **Power BI Government** (GFP), **Power BI** (FoodNav, a different tenant), **Tableau Public** (Supply Gap Map), **ArcGIS Experience** (school kitchens).
- **Airtable** (procurement calendar, product database), **MaetaData** (vendor dashboard), **PASSport**, **SurveyMonkey**, **YouTube**, **Dropbox** (press video).
- nyc.gov **Livesite** behind **Akamai**, with **Dynatrace**, **Webtrends**, Google Translate, reCAPTCHA, **nyc-mailform** and **AWS ALB**. 46 published links are still wrapped in **Outlook SafeLinks**.

## Reverse-engineered entities

`SupplyGapNeighborhood` · `FoodPurchase` · `VendorSpend` · `FoodHelpSite` · `EmergencyFoodServiceCount` (DSS's) · `SnapCenter` (HRA's) · `SnapCaseload` (HRA's) · `FarmersMarket` (DOHMH's) · `FoodStandardsAgencyCompliance` · `FoodMetric` · `PlantPoweredSignatory` · `GoodFoodPurchasingReport` (net-new write) · `FoodStandardsComplianceReport` (net-new write). Agencies join by acronym (added via `$map`), neighborhoods by 2020 NTA (2023+ only), and places only through the other agencies' site lists.

## Next

1. **JSON Schema** per entity, reconciling the Open Data columns, the workbook, the vendor template, the compliance appendix and the ArcGIS layer ([schemas/](schemas/)). Done.
2. **OpenAPI** with supply gap, food purchases, vendor spend, food-help sites, CFC counts, SNAP centers and caseloads, farmers markets, Food Standards compliance, food metrics and signatories as resources, plus the net-new `POST /food-purchase-reports` and `POST /food-standards/compliance-reports` ([openapi/mofp.yaml](openapi/mofp.yaml)). Done.
3. **MCP** artifact: `find_supply_gap_neighborhoods`, `find_city_food_purchases`, `find_food_vendor_spend`, `submit_gfp_purchase_report`, `find_food_near_me`, `get_food_help_site`, `get_emergency_food_service_counts`, `find_snap_centers`, `get_snap_center`, `get_snap_caseloads`, `find_farmers_markets`, `get_food_standards_compliance`, `submit_food_standards_compliance_report`, `find_food_metrics`, `list_plant_powered_signatories` ([mcp/mofp-mcp.json](mcp/mofp-mcp.json)). Done.
4. **Bindings** to Open Data: 6 bound, 1 partial, 6 no-source, 2 write ([bindings.json](bindings.json)). Every row of every bound/partial source was mapped through its binding and validated against the schema. Done.
