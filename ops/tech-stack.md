# Technology & Vendor Inventory — OPS

## Three front doors

| Surface | URL | What it does |
|---|---|---|
| Informational site | `www.nyc.gov/site/operations/` | Reports, MMR, Programs, Other Resources, Capital Projects Dashboard — content + 230 MMR PDFs |
| **Dynamic MMR** | `dmmr.nyc.gov` | Interactive MMR: agencies, city services, initiatives, compare-indicators, compare-map-indicators |
| **Customer Service Survey** | `a002-irm.nyc.gov/EventRegistration/RegForm.aspx?eventGuid=…` | Resident/business feedback form, 14 languages |

## Informational site (nyc.gov/site/operations)

| Layer | Technology / Vendor | Evidence |
|---|---|---|
| CDN / edge | **Akamai** | `server-timing: ak_p;…` |
| Web server | **nginx** | `server: nginx` |
| CMS platform | NYC.gov shared publishing platform | `/site/<agency>/` scheme, `/iwov-resources/` assets |
| App tier | **AWS ALB** + Java | `AWSALB`/`AWSALBCORS`, `JSESSIONID` cookies |
| RUM | **Dynatrace** | `dtCookie`, `server-timing: dtRpid/dtSInfo` |
| Analytics | **Webtrends** | referenced in page markup |

## Dynamic MMR (dmmr.nyc.gov)

| Layer | Technology / Vendor | Evidence |
|---|---|---|
| Static site generator | **Gatsby 4.25.9** | `<meta name="generator">` |
| Hosting / CDN | **Amazon S3 + CloudFront** | `server: AmazonS3`, `via: … (CloudFront)`, `x-amz-*` |
| Headless CMS | **Strapi** | page-data JSON nests `data.strapi.*`; assets on `donbuqm3ub5fw.cloudfront.net/files/…` |
| Maps | **Mapbox**, **ArcGIS** (`services5.arcgis.com`) | CSP `connect-src` |
| Analytics | **Google Tag Manager** (`GTM-NZ24Z8X4`), Google Analytics | markup + CSP |
| Sitemap | 2,559 URLs (2,421 `/city-services/`, 124 `/initiatives/`) | `/sitemap.xml/sitemap-0.xml` |

## Customer Service Survey (a002-irm.nyc.gov)

| Layer | Technology / Vendor | Evidence |
|---|---|---|
| Web server | **Microsoft IIS 10.0** | `Server` header |
| Framework | **ASP.NET 4.0** WebForms | `X-AspNet-Version: 4.0.30319`, `.aspx` |
| App | shared city **EventRegistration** app repurposed as a survey | URL path + `eventGuid` |

## Other

- **Microsoft Power BI (Government)** — `app.powerbigov.us` report linked from the Capital Projects Dashboard page.
- **Socrata (Tyler)** — 43 Open Data assets.
- Google My Maps embed linked from Reports page.

## Modernization implications

The data platform (Socrata) is already better than the delivery layer. A thin OPS API over `rbed-zzin` + resources + CORE, keyed by agency code, beats rebuilding DMMR; DMMR itself could then read the API instead of baked page-data. The survey should move off the event-registration app onto a structured feedback endpoint.
