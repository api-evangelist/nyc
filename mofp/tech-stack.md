# Technology & Vendor Inventory — Mayor's Office of Food Policy (MOFP)

This file lists what MOFP's public surfaces are built on and which third parties they depend on. It was fingerprinted from response headers, page markup, linked scripts and file metadata during the crawl on 2026-12-29. MOFP has **one site on the standard nyc.gov platform**. Its data views are spread across **four BI platforms**, and the food-help finder its home page links to is a separate ArcGIS app built for the City. Vendor and agency reporting runs on Excel templates.

## Front doors

| Surface | URL | What it does |
|---|---|---|
| MOFP site | `www.nyc.gov/site/foodpolicy/` | 64 pages returned 200: about/team/careers/news, Access Food (SNAP, CFC, farmers markets, grocery, meals for seniors, school food), Good Food Purchasing, CHEFS, Food Standards, environment (food waste, Plant-Powered Carbon Challenge, global commitments), reports and data. Links **259 PDFs** (82 under `/assets/foodpolicy/`) and 7 XLSX files. |
| Broken nav link | `…/programs/buying-selling.page` | **404** on 2026-12-29, linked from the home page. A second link, `…/reports-and-data/Food Education Roadmap.page`, contains literal spaces. |
| Good Food Purchasing dashboard | `…/good-food-purchasing/citywidedata.page` | Embedded **Power BI Government** report (`app.powerbigov.us`); "Data last updated August 27, 2026" |
| NYC FoodNav | `…/reports-and-data/foodnav.page` | Link to a **Power BI** (commercial, `app.powerbi.com`) report built with the CUNY Urban Food Policy Institute |
| Supply Gap Map | `…/reports-and-data/supply-gap.page` (and a duplicate under `/programs/`) | **Tableau Public** viz on an individual's profile |
| School Kitchens Dashboard | `…/programs/school-food.page` | **ArcGIS Experience** app (NYCPS) |
| Food Help NYC | `finder.nyc.gov/foodhelp/` | Find a food pantry or soup kitchen (linked from MOFP's home, Access Food and CFC pages) |
| Contact | `…/about/contact.page` | nyc-mailform (5 fields + reCAPTCHA) |

## MOFP site on nyc.gov

| Layer | Technology / Vendor | Evidence |
|---|---|---|
| CMS | **NYC.gov "Livesite"** (OpenText TeamSite) | `livesite-version: 22` |
| CDN / edge | **Akamai** | `x-akamai-transformed`, `server-timing: cdn-cache; desc=REVALIDATE`, `ak_p` |
| RUM / APM | **Dynatrace** | `x-oneagent-js-injection: true`, `dtCookie`, `/ruxitagentjs_ICA7NVfqrux_…js` |
| Analytics | **Webtrends** | `/assets/home/js/webtrends/webtrends_v10.js`, `/assets/foodpolicy/js/agencies/agency-wt.js` |
| Load balancer | **AWS ALB** | `AWSALB` / `AWSALBCORS` cookies |
| App server | Java servlet container (inferred) | `JSESSIONID`, `server: nginx` |
| Front-end | jQuery 1.9.1, jQuery UI 1.10.1, Handlebars, Mustache, RoyalSlider | `/assets/home/js/libs/…` |
| Maps / translation | Google Maps JS API (template-wide), Google Translate widget | `maps.googleapis.com/maps/api/js?v=3.exp&sensor=false`; `translate.google.com/translate_a/element.js` |
| Forms | **nyc-mailform** + Google reCAPTCHA | `action="https://apps.nyc.gov/nyc-mailform/validation"`, form "Director of Food Policy Contact Form"; `/assets/foodpolicy/js/contact-form.js` |
| Video | YouTube embeds (13 iframes across the crawl); press video on **Dropbox** shared links | `youtube.com/embed/…`; `dropbox.com/s/…mp4` on in-the-news.page |
| Link hygiene | **Microsoft Outlook SafeLinks** wrappers left in published links | 46 `gcc02.safelinks.protection.outlook.com` links on 9 pages, each embedding a staff mailbox address and a mail-tenant ID; one link points to `cityshare.nycnet` (the City intranet, unreachable from outside) |

## Documents and data files

| File | Tool that made it | Evidence |
|---|---|---|
| Food by the Numbers 2025 | **Canva** | 16 pages, created 2025-12-29 |
| Food Standards Compliance Report 2025 | **Canva** | 57 pages, created 2025-12-08 |
| Food Forward NYC 2-Year Progress Report FY2024-25 | **Adobe InDesign 20.5** | 24 pages, created 2025-08-21 |
| Supply Gap FAQ | Word (Acrobat PDFMaker 25) | 2 pages, "Updated: March 27, 2025" |
| CFC_ACTIVE.pdf (HRA) | **Excel for Microsoft 365** export | 20 pages, created 2026-12-04, Last-Modified 2026-12-29 |
| Public-Dashboard-Data-for-Download-FY19-25.xlsx | Excel (with slicers and pivot-style working sheets "Sheet1"/"Sheet2") | 9.9 MB, Last-Modified 2026-06-09 |
| nycdashboard.xlsx (older dashboard data) | Excel, stored under `/downloads/pdf/` | 6.3 MB, Last-Modified 2024-02-15 |
| GFP Data Template (Standard / Self-Performing Vendors) | Excel | Last-Modified 2026-06-11 (standard) |

Several MOFP PDFs share `Last-Modified: Mon, 21 Dec 2026 17:06:3x GMT` regardless of their creation date, which looks like a bulk re-upload rather than new editions.

## Food Help NYC (finder.nyc.gov/foodhelp)

| Layer | Technology / Vendor | Evidence |
|---|---|---|
| Hosting | **Azure Blob Storage** behind **Azure Front Door** | `x-ms-blob-type: BlockBlob`, `x-ms-version`, `x-azure-ref`, `x-cache: CONFIG_NOCACHE` |
| App | React single-page app + **ArcGIS Maps SDK for JavaScript** + Calcite 3.3.3 | `static/js/main.8d1b970e.js` (6.3 MB); `js.arcgis.com/calcite-components/3.3.3/` |
| Builder | **Esri Professional Services** (inferred) | runtime config lists `finder-dev/test/demo.nyc.aws.esri-ps.com` alongside `finder-dev/stg.nyc.gov` and `finder.nyc.gov` |
| Data | **ArcGIS Online** feature layer, org `nyc1` | `services6.arcgis.com/yG5s3afENB5iO9fj/…/Food_Help_Programs_PROD_view/FeatureServer/0`: `capabilities: Query`, 531 features, `dataLastEditDate` 2026-12-24, schema last edited 2023-04-10 |
| Geocoding | OTI's `NYC_OTI_Locator` via **api.nyc.gov** | address search for Food Help NYC |
| Translation | Google Translate | `initGoogleTranslate.js` |

The config also names a second production layer (`EFAP_PFRED_Programs_PROD_view`, ArcGIS org `nyc2`) and a TEST layer. Which agency maintains the edits is not stated (the layer's `Editor` field exists but was not queried).

## Reporting and partner platforms

| Capability | Platform | Evidence / status |
|---|---|---|
| Vendor GFP sourcing data | **Excel templates** | Two templates (standard, self-performing); the contract attachment requires quarterly machine-readable files and refuses PDFs and scans |
| Agency GFP view | **MaetaData** (Sustainable Insights) | "MaetaData Dashboard for City Agencies" → `reporting.sustainableinsights.net/sign-in`. Not opened. |
| Procurement calendar; NY food product list | **Airtable** shared views | `airtable.com/appuf1NBuDVuR5fXE/…` (calendar), `airtable.com/appNXQOhJImA3BVPc/…` (product database). Owners unverified. |
| Food Standards compliance | spreadsheet templates → DOHMH | Menu template; nutrition analysis templates 2025 and 2026 |
| Client satisfaction example | **SurveyMonkey** | one example survey linked from the CHEFS page (via SafeLinks) |
| PantryLink Challenge | **PASSport** (MOCS) | DSS + MOFP call for a voucher/credit-based food assistance pilot |
| Internships | `a002-oom03.nyc.gov` | Mayor's Office internship app (careers page) |

## The pattern: current data, scattered views

MOFP publishes on time. Both datasets are current, and the dashboard, workbook and dataset are all linked from its own pages. The fragmentation is in the **views**: one office's numbers sit in a Power BI Government report, a commercial Power BI report, an individual's Tableau Public profile, an ArcGIS Experience app, two Airtable bases, a vendor portal and a stack of Canva PDFs. The tables behind them differ too. The dashboard workbook has spend; Open Data does not.
