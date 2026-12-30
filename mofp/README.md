# mofp — Low-Hanging Fruit Assessment

Domain in the [NYC Exploration](../README.md) project. An outside-in [low-hanging-fruit assessment](https://apievangelist.com/2016/04/13/formalizing-my-approach-to-identifying-the-low-hanging-api-fruit/) of the **Mayor's Office of Food Policy (MOFP)**, the office that coordinates food policy across City agencies: the Good Food Purchasing initiative, the NYC Food Standards (with DOHMH), the Emergency Food Supply Gap analysis (with NYC Opportunity), Food Forward NYC, the annual Local Law 52 food metrics, CHEFS and the Plant-Powered Carbon Challenge. It is taken through the full design-first method: assessment → tech/vendor inventory → APIs-observed → Open Data crosswalk → JSON Schemas → OpenAPI → MCP artifact → bindings.

## Files

- [low-hanging-fruit.md](low-hanging-fruit.md) / [fruit.json](fruit.json): the fruit index. MOFP's two Open Data datasets, the GFP dashboard workbook and vendor templates, the Supply Gap map and FAQ, Food Help NYC and HRA's CFC list, the Food Standards Compliance and Food by the Numbers PDFs, four BI dashboards, and the two net-new writes.
- [tech-stack.md](tech-stack.md): technology & vendor inventory. NYC.gov **Livesite** behind Akamai/Dynatrace/Webtrends; **Power BI Government**, **Power BI**, **Tableau Public** and **ArcGIS Experience** dashboards; **Food Help NYC** as a React + ArcGIS JS app on Azure reading an ArcGIS Online layer; **Excel** templates, **Airtable** and a **MaetaData** portal for reporting; Canva/InDesign PDFs.
- [apis-observed.md](apis-observed.md): **Socrata SODA** with two current datasets, a public **XLSX** with more fields than Open Data, and an undocumented **ArcGIS FeatureServer** (531 food-help sites).
- [crosswalk.md](crosswalk.md): fruit ↔ APIs ↔ Open Data (2 MOFP datasets, plus DSS's CFC counts, HRA's SNAP centers and caseloads, and DOHMH's farmers markets).
- [opendata-mofp.md](opendata-mofp.md) / [opendata-mofp.json](opendata-mofp.json): both MOFP Open Data assets with row counts, freshness and column schemas, and the food datasets other agencies own.
- [schemas/](schemas/): individual JSON Schema per object: `supply-gap-neighborhood` · `food-purchase` · `vendor-spend` · `food-help-site` · `emergency-food-service-count` · `snap-center` · `snap-caseload` · `farmers-market` · `food-standards-compliance` · `food-metric` · `plant-powered-signatory` · `gfp-purchase-report` · `food-standards-compliance-report` (+ shared `_common`, which `$ref`s nyc-commons for Borough, Coordinates, Address, BBL and BIN).
- [openapi/mofp.yaml](openapi/mofp.yaml): OpenAPI 3.1 contract `$ref`ing each object (15 paths / 15 operations).
- [mcp/mofp-mcp.json](mcp/mofp-mcp.json): design-first MCP server definition (15 agent tools; artifact, not a deployment).
- [bindings.json](bindings.json): each read operation bound to its Open Data source (6 bound, 1 partial, 6 no-source, 2 write).

## What was found

MOFP **publishes** on time. What it publishes is **incomplete**:

1. **Both datasets are current.** There are **2** MOFP assets. `usrf-za7k` (City Agency Food Procurement: 54,340 item lines, 9 agency programs, 1,497 vendors, FY2019-FY2025) was updated **2026-10-29**. `4kc9-zrs2` (Emergency Food Supply Gap: 786 neighborhood-years, 2022-2025) was updated **2026-01-02**. Both are linked from MOFP's pages. That is rare among the mayoral offices in this project.
2. **Open Data drops the dollars MOFP already publishes elsewhere.** `usrf-za7k` has the same 54,340 rows as the GFP dashboard workbook, but not its `Origin Detail` or its **Spend Reported by Vendor** sheet (2,967 agency x vendor totals: **$341,584,222** in FY25, $200,344,491 in FY19). The data dictionary lists a `Total Cost` field that no item sheet contains. Item lines carry pounds and units only.
3. **The supply gap changes NTA vintage between 2022 and 2023.** 2022 rows use 2010 codes (`MN36`); 2023-2025 use 2020 codes (`MN1201`). 392 distinct codes, 7 null scores in 2022. In 2025, **142 of 197** NTAs have a positive gap totaling **78,783,748 lbs**. The FAQ says the gap informs Community Food Connection funding; the map is on an individual's Tableau Public profile.
4. **The food-help list is an ArcGIS layer and a PDF.** Food Help NYC (linked from MOFP's home page) reads a public, query-only ArcGIS layer with **531** open pantries and soup kitchens (edited 2026-12-24). HRA's `CFC_ACTIVE.pdf` lists **580** program rows. Neither is on Open Data. The app's public config also exposes an api.nyc.gov key and the Esri-hosted dev/test environments.
5. **Compliance and metrics are PDFs; reporting is spreadsheets.** The 2025 Food Standards Compliance Report (57 pages, Canva) covers **13** agency programs: 220,587,668 meals and snacks, 95% weighted compliance (self-reported). *Food by the Numbers* 2025 (16 pages, Canva) and 14 earlier Food Metrics Reports are PDFs. Vendors report GFP data on a quarterly Excel template; agencies send DOHMH spreadsheets each July.

**The gap here is completeness, not freshness.** An agent asked "how much did the City spend on food from New York State vendors?" or "which agency programs missed the Food Standards?" finds the first question half-answerable from Open Data (pounds, not dollars) and the second only in a PDF. "Where is a food pantry open on Saturday near me?" has a working, undocumented ArcGIS answer that no dataset mirrors.

**Reframe (vs. the earlier domains):**

| | HPD | NYC Service | OSE | MOIA | **MOFP** |
|---|---|---|---|---|---|
| Platform | Angular SPA over a private owned REST API | HandsOn Connect over Salesforce | Livesite + Salesforce portal | Livesite with CSV-fed JS widgets | **Livesite; Power BI ×2, Tableau Public, ArcGIS dashboards; ArcGIS food-help app; Excel reporting** |
| Core problem | owned API, not published | whole domain rented, copy frozen | registry open, verification partner-only | current data kept as files, Open Data frozen | **Open Data current but missing spend/origin; compliance and metrics in PDFs; food-help layer unpublished** |
| Modernization verb | **expose** | **reclaim** | **expose** | **publish** | **complete** |

## Reverse-engineered entities

`SupplyGapNeighborhood` · `FoodPurchase` · `VendorSpend` · `FoodHelpSite` · `EmergencyFoodServiceCount` (DSS) · `SnapCenter` (HRA) · `SnapCaseload` (HRA) · `FarmersMarket` (DOHMH) · `FoodStandardsAgencyCompliance` · `FoodMetric` · `PlantPoweredSignatory` · `GoodFoodPurchasingReport` (net-new write) · `FoodStandardsComplianceReport` (net-new write). MOFP's own data has no addresses, BBL or BIN; agencies join by acronym (added in the bindings), neighborhoods by 2020 NTA (2023+ supply gap ↔ HRA SNAP centers).

Adjacent domains: CFC, SNAP and ACCESS HRA are DSS/HRA's ([../hra/](../hra/), [../dhs/](../dhs/)); farmers markets and Health Bucks are DOHMH's; school food is NYCPS's ([../schools.nyc.gov/](../schools.nyc.gov/)); home-delivered meals are DFTA's ([../dfta/](../dfta/)); the Supply Gap analysis is run with NYC Opportunity ([../nycopportunity/](../nycopportunity/)); contracts run through MOCS ([../mocs/](../mocs/)).

## Bindings and how they were checked

`bindings.json` binds 7 read operations to Open Data. Every column named in `id`, `fields` and `filters` was checked against `https://data.cityofnewyork.us/api/views/<id>.json`. Then **every row** of each source (54,340 + 786 + 2,218 + 1,947 + 120 + 13) was loaded into DuckDB, projected through the binding with the query Lambda's own `Source.value()` (no shared files written), and validated against the object schema with `jsonschema` (nyc-commons `$ref`s resolved locally): 0 invalid rows. Addresses are objects built with `$expr`; raw codes map to enums with `$column`/`$map`/`$default: null` (agency → acronym, WRI food-type variants, CFC measure labels, `Staten_Island`); counts and flags are cast to numbers and booleans; the one item route (`getSnapCenter`) keys on `facility_name`, unique in 13 of 13 rows. Neither MOFP dataset has a unique row key, so no MOFP item route is offered.

## Method & caveats

This was an outside-in crawl (browser UA, about 1 request/second): 66 MOFP URLs, about 15 file downloads, the Food Help NYC page, bundle and config, 8 read-only ArcGIS metadata/count queries, and about 60 Socrata API calls. **No form was submitted, no login was attempted, no account was created.**

Not verified:
- **The Airtable views** (procurement calendar, NY Food Product Database), the **MaetaData** portal, **NYC FoodNav** and the **School Kitchens Dashboard** were not opened; their contents and owners are not characterized.
- **Who owns the two Power BI tenants and the SafeLinks mail tenant.** The tenant IDs differ; which organization each belongs to was not checked.
- **Who maintains the Food Help layer.** The app's config names Esri-hosted environments; the layer's `Editor` field was not queried. CFC is DSS/HRA's program.
- **The CFC sub-type codes** (FPH, FPHA, FPK, FPM, FPV, SKK, SKM) are not defined on any page fetched.
- **Why the layer (531) and the PDF (580) differ.** Sites with both pantry and kitchen programs may be one point on the layer (42 are `FP,SK`); not reconciled.
- `nycdashboard.xlsx`, the GFP Self-Performing template, the menu and nutrition templates, the 2023/2024 compliance reports and the pre-2023 Food Metrics Reports were not opened.
- The Supply Gap **methodology weights** (how unemployment, vulnerable populations and TRIE designation combine into the score) are not published in the FAQ.
- Both write schemas are designs: `gfp-purchase-report` follows the vendor template's 19 columns; `food-standards-compliance-report` follows the compliance report's appendix, not the agencies' actual submission form, which is not public.

The Open Data label was verified via the Socrata Discovery API (`attribution` and `Dataset-Information_Agency` = "Mayor's Office of Food Policy (MOFP)" → 2 assets). Row counts and distributions come from SoQL queries and full SODA pulls, and columns from `/api/views/<id>.json`. Workbook and PDF counts come from parsing the files.
