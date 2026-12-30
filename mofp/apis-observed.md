# APIs Observed While Crawling — Mayor's Office of Food Policy (MOFP)

This file lists the backend and service APIs that MOFP's surfaces call or expose, as surfaced during the crawl on 2026-12-29. **MOFP has no API of its own, but its two Open Data datasets are current**, which makes Socrata a real (if incomplete) API for the office. Around it sit a public dashboard workbook with more fields than Open Data, an undocumented ArcGIS feature layer behind Food Help NYC, and BI embeds that expose nothing machine-readable. Machine-readable index: [fruit.json](fruit.json) `apis_observed`.

| API / endpoint | Type | Owner | Public? | Notes |
|---|---|---|---|---|
| **`data.cityofnewyork.us` (SODA): `usrf-za7k`, `4kc9-zrs2`** | Open Data API | MOFP | **Yes, open** | The only documented MOFP APIs. Updated 2026-10-29 and 2026-01-02; `Automation: No`. |
| **`www.nyc.gov/assets/foodpolicy/downloads/excel/Public-Dashboard-Data-for-Download-FY19-25.xlsx`** | Static XLSX | MOFP | **Yes, undocumented** | The data behind the GFP dashboard. Sheets: `Citywide (FY19-23)` 37,197 rows (15 columns incl. **Origin Detail**), `Citywide (FY24-25)` 17,143 rows, **`Spend Reported by Vendor`** 2,967 rows (Agency, Year, Vendor, Total Spend Reported ($)), two agency-filter sheets, two working sheets and a 20-field Data Dictionary. |
| `app.powerbigov.us/view?r=…` | Power BI Government embed | MOFP (tenant unverified) | View only | GFP dashboard iframe. Tenant ID in the embed token differs from FoodNav's. |
| `app.powerbi.com/view?r=…` | Power BI embed | MOFP / CUNY Urban Food Policy Institute (unverified) | View only | NYC FoodNav. Not opened. |
| `public.tableau.com/app/profile/…/viz/SupplyGap2025/Dashboard1` | Tableau Public | an individual's profile | View only | Supply Gap Map. The underlying data is `4kc9-zrs2`. |
| `experience.arcgis.com/experience/2c9dcc1de1e04155a14657db25ee10c9` | ArcGIS Experience | NYCPS (unverified) | View | School Kitchens Dashboard. Not opened. |
| **`services6.arcgis.com/yG5s3afENB5iO9fj/arcgis/rest/services/Food_Help_Programs_PROD_view/FeatureServer/0`** | ArcGIS REST FeatureServer | NYC ArcGIS Online org `nyc1`; data is DSS/HRA's CFC program | **Yes, undocumented** (`capabilities: Query`, maxRecordCount 2000) | Backs Food Help NYC. **531** features, all `status = Open`; `program_type` FP 459 / SK 30 / FP,SK 42; `distboro` BK 190, QN 126, BX 107, NY 85, SI 23. Up to three open/close windows per weekday per service (`fp_mon_open1` … `sk_sun_close3`) plus the original text (`fp_days_orig`, `fp_hours_orig`). `dataLastEditDate` 2026-12-24. I ran only metadata and count/group-by queries. |
| `finder.nyc.gov/foodhelp/config/runtime-config.json` | Static JSON | Food Help NYC app | Yes | Lists 7 environments (dev/test/demo on `*.nyc.aws.esri-ps.com`, dev/stg/prod on `*.nyc.gov`, localhost) and their layers.|
| `api.nyc.gov/arcgis/rest/services/NYC_OTI_Locator/GeocodeServer` | Geocoder behind API gateway | OTI | Subscription key | Address search for Food Help NYC. Not called. |
| `apps.nyc.gov/nyc-mailform/validation` | Form POST | NYC.gov | Form | MOFP contact form. Not submitted. |
| `airtable.com/appuf1NBuDVuR5fXE/…`, `airtable.com/appNXQOhJImA3BVPc/…` | Airtable shared views | unverified | View | NYC Food Procurement Calendar; NY Food Product Database. Not read (JS-rendered). |
| `reporting.sustainableinsights.net` | Vendor portal (login) | Sustainable Insights ("MaetaData") | No | "MaetaData Dashboard for City Agencies". Not opened. |
| `passport.cityofnewyork.us` | Procurement portal | MOCS | Login for submissions | PantryLink Challenge (DSS + MOFP). |
| `data.cityofnewyork.us/resource/mpqk-skis.json` | Open Data API | **DSS** | Yes | Community Food Connection quarterly counts (120 rows, 2011-10 → 2026-09). |
| `data.cityofnewyork.us/resource/tc6u-8rnp.json` | Open Data API | **HRA** | Yes | Directory of SNAP Centers (13). |
| `data.cityofnewyork.us/resource/5awp-wfkt.json` | Open Data API | **HRA** | Yes | SNAP / Cash Assistance / Medicaid by community district and month (1,947 rows). |
| `data.cityofnewyork.us/resource/8vwk-6iz2.json` | Open Data API | **DOHMH** | Yes | NYC Farmers Markets (2,218 rows, 2009-2026). |

## Takeaways

- **The API exists and is fresh, but it is a subset.** `usrf-za7k` is the same 54,340 lines as the dashboard workbook, minus supplier origin and minus every dollar. The spend totals already exist in a sheet MOFP publishes as XLSX. Adding one sheet (or a column) to Open Data would close the gap.
- **The food-help list has a working API that nobody documents.** The ArcGIS layer behind Food Help NYC answers public queries today. It is DSS/HRA's program data, published by neither agency on Open Data; HRA's own printable list is a 20-page Excel-exported PDF with a program ID the layer does not expose.
- **The dashboards are dead ends for machines.** Power BI (two tenants), Tableau Public and ArcGIS Experience render charts. Only the Supply Gap and GFP item data have a dataset underneath.
- **Reporting into MOFP has no API at all.** Vendors send spreadsheets; agencies send spreadsheets to DOHMH. Both are the net-new writes in [openapi/mofp.yaml](openapi/mofp.yaml).
