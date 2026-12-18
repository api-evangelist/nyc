# Technology & Vendor Inventory — ENDGBV

What the NYC Mayor's Office to End Domestic and Gender-Based Violence's public surfaces are built on and which third parties they depend on — fingerprinted from response headers, page markup, scripts and a public app config during the crawl (2026-12-18). ENDGBV runs **three front doors**: a site rendered from a shared JSON content API, the NYC HOPE microsite on the same chassis, and the **NYC HOPE Services Finder**, an Esri-built map app over ArcGIS Online.

## Front doors

| Surface | URL | What it does |
|---|---|---|
| Legacy entry | `www.nyc.gov/site/ocdv/index.page` | Livesite stub (6 KB) — `<meta http-equiv="refresh" content="0; url=/content/endgbv/pages/">` |
| Agency site | `www.nyc.gov/content/endgbv/pages/` | About, Programs, Research, Outreach Materials, Press — every page loaded from the content API |
| NYC HOPE microsite | `www.nyc.gov/content/nychope/pages/` | Resources, Recognize Signs, Support Others (content API, site id `nychope`) |
| **HOPE Services Finder** | `finder.nyc.gov/hopeservices/` (also `nyc.gov/hopeservices` → 301) | Map-based, filterable directory of self-reported survivor-service providers |

## Agency site (nyc.gov/content/endgbv)

| Layer | Technology / Vendor | Evidence |
|---|---|---|
| CDN / edge | **Akamai** | `server-timing: ak_p…`, `x-akamai-transformed` |
| Web server | **nginx** | `server: nginx` |
| Platform | **NYC.gov "Livesite"** stub + **content-API shell** | `livesite-version: 22`; `/assets/home/js/content-api/content-loader.js` |
| Content source | **apps.nyc.gov/content-api** (shared City service) | `navEndpoint="https://apps.nyc.gov/content-api/v2/nav/"`, `contentEndpoint=".../v1/content/"` in content-loader.js |
| Front-end | jQuery 3.3.1, Bootstrap 4.3.1, Popper, Slick, Colorbox, Font Awesome | script/link tags |
| App tier | **AWS ALB** | `AWSALB`/`AWSALBCORS` cookies |
| Monitoring | **Dynatrace** RUM, **Akamai mPulse** (Boomerang) | `x-oneagent-js-injection`, `ruxitagentjs`; `s.go-mpulse.net/boomerang` |
| Analytics | **Webtrends** | `webtrends_v10.js`, `agency-wt.js` |
| Translation | **Google Translate** widget | `translate.google.com/translate_a/element.js` |
| Forms | NYC shared forms (contact), newsletter sign-up with **Google reCAPTCHA** | `forms-bootstrap-v3.js`, `newsletter-sign-up-csv.js` |

A safety-aware detail: `content-config.js` shows a **Computer Safety Notice** popup on first visit ("Abusive partners and others may track your visits to this web page…"), stored in a `ocdv_popup` cookie.

## NYC HOPE Services Finder (finder.nyc.gov/hopeservices)

| Layer | Technology / Vendor | Evidence |
|---|---|---|
| Hosting | **Microsoft Azure** (Blob Storage behind Azure Front Door) | `x-azure-ref`, `x-ms-blob-type: BlockBlob`, `x-ms-version` |
| App | **React** SPA (CRA build) | `/hopeservices/static/js/main.8d1b970e.js` (~6.3 MB) |
| Mapping | **Esri ArcGIS Maps SDK for JavaScript** + Calcite 3.3.3 | `js.arcgis.com/calcite-components/3.3.3`, basemap/geocode URLs in bundle |
| Data | **ArcGIS Online FeatureServer** `services6.arcgis.com/yG5s3afENB5iO9fj/…/NYC_HOPE_Services_Finder/FeatureServer/0` | `runtime-config.json` → `loc_layer_url` |
| Geocoding | **NYC OTI Locator** via api.nyc.gov (Azure API Management-style subscription key) | `geoCodeURL` in config (key not reproduced) |
| Build vendor | **Esri Professional Services** | dev/test/demo hosts `finder-*.nyc.aws.esri-ps.com` in config |
| Tag manager | **Google Tag Manager** | `gtm_id` in config |
| Intake | **Esri Survey123** | add/update-your-organization form linked from NYC HOPE resources |

## Other systems

| System | URL | Notes |
|---|---|---|
| Event / training registration | `a002-irm.nyc.gov/EventRegistration/RegForm.aspx` | Shared City ASP.NET registration, linked from Training and NYC HOPE |
| Hotline operator | Safe Horizon (`safehorizon.org/safechat`) | ENDGBV oversees; Safe Horizon operates (per Hotline page) |
| HOPE Rides | Uber + Alliance for Hope International | per HOPE Rides page |
| FOIL | `nyc.gov/openrecords` | citywide |

## Contrast with earlier domains

- **OER** = data open, workflow trapped in an owned legacy portal → *expose*.
- **ENDGBV** = an API-rendered site and a live ArcGIS directory that nobody joined to the frozen Open Data copy or the aggregates → **reconcile**.

## Modernization implications

1. **Serve the directory from its live source** with a public-field allow-list (drop `contact_*`, `Creator`, `Editor`, `org_edits`), enforce `address_display`, and retire or re-automate `5ziv-wcy4`.
2. **Document the content API** or front it with typed `Program` / `FamilyJusticeCenter` resources ([OpenAPI](openapi/endgbv.yaml)).
3. **Make safety machine-readable** — a `crisisContacts` block on every response.
4. **Replace Survey123 intake** with `submitProviderListing` — organization data only ([MCP artifact](mcp/endgbv-mcp.json)).
