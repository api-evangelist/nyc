# Technology & Vendor Inventory — MOCEJ

What the Mayor's Office of Climate and Environmental Justice's public surfaces run on, fingerprinted from headers and markup on 2026-12-18.

## Front doors

| Surface | URL | What it does |
|---|---|---|
| Informational site | `www.nyc.gov/content/climate/pages/` (via `climate.cityofnewyork.us` redirect) | Climate threats, Our Work (energy, buildings, transportation, EJ), resources library. **`www.nyc.gov/site/climate/` returns 404.** |
| Content API | `apps.nyc.gov/content-api/v2/nav/climate/`, `/v1/content/climate/<page>`, `/v1/content-references/climate`, `/v1/contents/climate/Public/tags` | The JSON the site renders from — undocumented |
| LL97 reporting (DOB) | `nyc.beam-portal.org` | "BEAM Platform" — where LL97 reports, CBL disputes (Ticket #1) and extensions are filed. **DOB's, not MOCEJ's.** |
| NYC Accelerator | `accelerator.nyc/building-laws/ll97` | Technical assistance for building owners (linked from MOCEJ's Buildings page) |
| EJ engagement | `docs.google.com/forms/...` | Hearing registration / sign-up for EJNYC All In |

## Informational site

| Layer | Technology / Vendor | Evidence |
|---|---|---|
| CDN / edge | **Akamai** | `server-timing: ak_p`, `x-akamai-transformed`, `alt-svc: h3` |
| Web server | **nginx** | `server: nginx` |
| Platform | **NYC.gov "Livesite"** | `livesite-version: 22` |
| Load balancing | **AWS ALB** | `AWSALB` / `AWSALBCORS` cookies (on the 404'd `/site/climate/` paths) |
| Front-end | **jQuery 3.3.1 + Bootstrap 4.3.1 + Popper + Slick** | script tags (`code.jquery.com`, `stackpath.bootstrapcdn.com`, `cdnjs`) |
| Rendering | client-side **content-loader.js** fetching JSON from `apps.nyc.gov/content-api` | `/assets/home/js/content-api/content-loader.js`, `content-config.js` (`contentName = "climate"`) |
| Resources search | **Web Worker** (`worker-mocej.js`) calling the tag endpoint | `/assets/climate/js/worker-mocej.js` |
| Analytics | **Webtrends** | `webtrends_v10.js`, `agency-wt.js` |
| Translation | **Google Translate** element | `translate.google.com/translate_a/element.js` |
| Security headers | CSP `frame-ancestors 'self' https://*.nyc.gov https://*.csc.nycnet`, `nosniff` | response headers |

## Content API (`apps.nyc.gov/content-api`)

| Layer | Evidence |
|---|---|
| JSON over HTTPS, `application/json;charset=UTF-8` | response header |
| Akamai edge + **Dynatrace** RUM | `server-timing: ak_p`, `dtRpid/dtSInfo` |
| CORS-aware | `vary: Access-Control-Request-Method/Headers` |
| Internal twin | `apps-csg.csc.nycnet` referenced in JS (not reachable externally; not fetched) |

## BEAM (LL97/LL84 reporting — DOB)

| Layer | Evidence |
|---|---|
| Django-style app | `csrftoken` cookie, `csrfmiddlewaretoken` in markup |
| Bootstrap + jQuery UI | stylesheet links |
| ArcGIS Online | CSP `connect-src https://services.arcgis.com/` |
| HSTS | `max-age=31536000; includeSubDomains` |

Vendor/operator of BEAM not identified from public markup — **unverified**.

## Modernization implications

1. **Document the API that already exists.** The content API is the cheapest win in the domain: give it an OpenAPI and the 125 reports/initiatives become agent-readable.
2. **Curate the catalog.** 41 of 46 Open Data assets are over a year stale; publish refresh-or-retire status per asset.
3. **Hand off cleanly to DOB.** LL84/LL97 data and filing live with DOB ([../dob/](../dob/README.md)); MOCEJ's contract should link, not duplicate.
