# Crosswalk — Website Fruit ↔ APIs ↔ NYC Open Data (MOFP)

This crosswalk maps the low-hanging fruit on **nyc.gov/site/foodpolicy** and the tools it links to two things: (a) the **existing APIs**, meaning Socrata SODA, the GFP dashboard workbook and the ArcGIS layer behind Food Help NYC, and (b) the **2 MOFP datasets** on NYC Open Data, plus the food datasets owned by DSS, HRA and DOHMH. Built 2026-12-29 from [fruit.json](fruit.json) × [opendata-mofp.json](opendata-mofp.json).

## The reframe: current, but not complete

- **HPD:** a private, owned REST API behind an Angular app → *expose.*
- **NYC Service:** the whole domain rented, the Open Data copy frozen → *reclaim.*
- **OSE:** the registry open, the verification partner-only → *expose.*
- **MOIA:** current tables kept as CSV/PDF files, Open Data frozen since 2020 → *publish.*
- **MOFP:** both datasets current and linked, but each is a subset of what the office holds; the rest is PDFs and four BI tools → **complete.**

MOFP does the hard part already: it refreshes its datasets. The work left is to put the missing columns and the PDF tables next to them.

Coverage: ✅ strong open twin · 🟡 stale/partial (disconnect) · ❌ gap (no API, no data).

## Entity crosswalk

| Entity | Website | API today | Open Data | Cov. |
|---|---|---|---|---|
| `SupplyGapNeighborhood` | Supply Gap page + Tableau Public map + FAQ | SODA | `4kc9-zrs2` (MOFP, 786 rows, 2026-01-02) | ✅ (NTA vintage changes 2022→2023) |
| `FoodPurchase` | GFP dashboard (Power BI Gov) | SODA + XLSX | `usrf-za7k` (MOFP, 54,340 rows, 2026-10-29) | 🟡 **disconnect**: no spend, no origin |
| `VendorSpend` | dashboard only | **XLSX sheet** (2,967 rows) | — | ❌ **disconnect**: public file, no dataset |
| **`GoodFoodPurchasingReport`** | Excel templates + contract attachment | **spreadsheet exchange** | — (aggregates feed `usrf-za7k`) | ❌ **net-new** |
| `FoodHelpSite` | Food Help NYC finder; HRA PDF | **ArcGIS FeatureServer** (531) | — (DSS publishes totals only) | ❌ **disconnect**: live layer, no dataset |
| `EmergencyFoodServiceCount` | — | SODA | `mpqk-skis` (DSS, 120 rows, 2026-11-18) | ✅ not MOFP's |
| `SnapCenter` | Access Food → HRA locations | SODA | `tc6u-8rnp` (HRA, 13) | ✅ not MOFP's |
| `SnapCaseload` | Food by the Numbers (citywide figure) | SODA | `5awp-wfkt` (HRA, 1,947) | ✅ not MOFP's |
| `FarmersMarket` | Farmers Markets page + DOHMH PDF map | SODA | `8vwk-6iz2` (DOHMH, 2,218) | 🟡 no Health Bucks field |
| `FoodStandardsAgencyCompliance` | Compliance Report PDF (57 pp) | — | — | ❌ gap |
| **`FoodStandardsComplianceReport`** | spreadsheets to DOHMH each July | **spreadsheet exchange** | — | ❌ **net-new** |
| `FoodMetric` | Food by the Numbers + 14 Food Metrics Reports | — | — | ❌ gap |
| `PlantPoweredSignatory` | logo page (20) | — | — | ❌ gap (small) |

## Fruit → API → dataset

| Fruit | API today | Dataset | Operation | Status |
|---|---|---|---|---|
| Emergency Food Supply Gap | SODA | `4kc9-zrs2` | `listSupplyGapNeighborhoods` | bound |
| City Agency Food Procurement | SODA | `usrf-za7k` | `listFoodPurchases` | partial |
| Spend Reported by Vendor (XLSX) | static file | — | `listVendorSpend` | no-source |
| Food Help NYC / CFC_ACTIVE.pdf | ArcGIS REST; PDF | — | `listFoodHelpSites`, `getFoodHelpSite` | no-source |
| CFC quarterly counts | SODA | `mpqk-skis` (DSS) | `listEmergencyFoodServiceCounts` | bound |
| SNAP Centers | SODA | `tc6u-8rnp` (HRA) | `listSnapCenters`, `getSnapCenter` | bound |
| SNAP caseloads | SODA | `5awp-wfkt` (HRA) | `listSnapCaseloads` | bound |
| Farmers markets | SODA | `8vwk-6iz2` (DOHMH) | `listFarmersMarkets` | bound |
| Food Standards Compliance Report | — | — | `listFoodStandardsCompliance` | no-source |
| Food by the Numbers / Food Metrics | — | — | `listFoodMetrics` | no-source |
| Plant-Powered Carbon Challenge | — | — | `listPlantPoweredSignatories` | no-source |
| GFP vendor templates | — | — | `submitGoodFoodPurchasingReport` | write |
| Food Standards templates | — | — | `submitFoodStandardsComplianceReport` | write |

## Join keys

- **Agency.** `usrf-za7k` names 9 agency *programs* ("Department for the Aging - Home Delivered Meals"); the Compliance Report names 13, spelled differently ("Aging - Home-Delivered Meals"). Bindings add an `agencyAcronym` (`$column`/`$map`) as the cross-domain key.
- **Neighborhood.** The supply gap keys on NTA, but 2022 is 2010 NTAs and 2023-2025 are 2020 NTAs. HRA's SNAP centers carry a 2020 NTA (`BX0602`), so 2023+ supply gap rows join to them; 2022 rows do not.
- **Place.** Only the other agencies' site lists carry addresses, BBL/BIN and coordinates (SNAP centers) or coordinates (farmers markets, Food Help layer). MOFP's own data has none.
- **Program/site ID.** CFC sites have a 5-digit program ID in HRA's PDF and only an ArcGIS object ID on the layer; no dataset carries either.

## What "complete" means here

1. Add **spend** (the existing vendor sheet, or a `total_spend` column) and **origin_detail** to `usrf-za7k`, and a **line ID**.
2. Restate the 2022 supply gap on **2020 NTAs**, or add an `nta_vintage` column.
3. Publish the **Food Standards compliance table** (13 programs a year) and the **LL52 metrics** as datasets alongside the PDFs.
4. Ask DSS/HRA to publish the **Food Help layer** (it already answers public queries) as an Open Data dataset with the PDF's program ID.
5. Replace the two spreadsheet exchanges with the **net-new writes**, so the published tables are generated from structured submissions.
