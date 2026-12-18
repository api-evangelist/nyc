# Technology & Vendor Inventory — OMB

What the NYC Mayor's Office of Management and Budget's public surfaces are built on, fingerprinted from response headers and markup during the crawl (2026-12-18). OMB runs **no application of its own** in public: its site is the citywide NYC.gov Content API SPA, its budget ships as static files, and its data sits on Socrata.

## Front doors

| Surface | URL | What it does |
|---|---|---|
| Legacy entry | `www.nyc.gov/site/omb/index.page` | Livesite stub (`livesite-version: 22`, Dynatrace `ruxitagentjs`) whose only job is `<meta http-equiv="refresh" content="0;URL=https://www.nyc.gov/content/omb/pages/">` |
| Informational site | `www.nyc.gov/content/omb/pages/` | Client-side SPA: About OMB, Publications (FY 2015–2027 + archives), NYC Budget Basics (cycle, history, FAQ, glossary), Press, Careers, Contact |
| Content API | `apps.nyc.gov/content-api/v1/content/omb/<slug>`, `/content-api/v2/nav/omb` | JSON behind every page (see [apis-observed.md](apis-observed.md)) |
| Static downloads | `www.nyc.gov/assets/omb/downloads/{pdf,xlsx,csv}/…` | The budget itself — PDF volumes, XLSX data files, employment CSVs |
| Open Data | `data.cityofnewyork.us` | 79 OMB datasets |

## Informational site (nyc.gov/content/omb)

| Layer | Technology / Vendor | Evidence |
|---|---|---|
| CDN / edge | **Akamai** (+ mPulse RUM) | `server-timing: ak_p`, `x-akamai-transformed`, `s.go-mpulse.net/boomerang` |
| Web server | **nginx** | `server: nginx` |
| Platform | **NYC.gov Content API** SPA (OTI) | `/assets/home/js/content-api/content-loader.js`, `main.js`; OMB `content-config.js` sets `contentName = "omb"`, `sitePath = "/content/omb/pages/"` |
| Front-end libs | **jQuery 3.3.1**, **Bootstrap 4.3.1**, Popper 1.14.7, jQuery UI 1.10.1, Colorbox, Font Awesome, van11y carousel | script/link tags |
| Fonts | **Google Fonts** (PT Serif, Roboto Serif, Roboto Slab) | `fonts.googleapis.com` |
| Analytics | **Webtrends** (`webtrends_v10.js`, `/assets/omb/js/agencies/agency-wt.js`) | markup |
| RUM / APM | **Dynatrace** on the Livesite stub and on the Content API host | `ruxitagentjs_…`, `x-oneagent-js-injection: true` |
| Translation | **Google Translate** widget | `translate.google.com/translate_a/element.js` |
| Form protection | **Google reCAPTCHA** on "Email the Budget Director" | send-message page body |
| Security headers | CSP `frame-ancestors 'self' https://*.nyc.gov https://*.csc.nycnet` (Livesite); `x-frame-options: DENY`, `nosniff` (Content API) | headers |

This is the **same Content API chassis** fingerprinted on [IBO](../ibo/tech-stack.md). Direct non-browser requests to nyc.gov return 403; fingerprinted with a browser UA.

## Linked third-party / sister systems (not OMB-owned)

| System | URL | Owner |
|---|---|---|
| Government Publications Portal (historical reports) | `a860-gpp.nyc.gov` | DORIS |
| OMB Investor Relations (GO/TFA/NYW bonds) | `www.nyc.gov/site/investorrelations` | OMB Financing Policy Unit (separate Livesite site) |
| PASSPort / Payee Information Portal (vendors) | `passport.cityofnewyork.us`, `a127-pip.nyc.gov` | MOCS / DOF |
| Checkbook NYC (spending actuals) | — | Comptroller ([../comptroller.nyc.gov/](../comptroller.nyc.gov/)) |

## Not observed

No OpenAPI, no developer portal, no JSON feed of publications, no RSS, no OMB-run transactional application. OMB's internal budget systems are not publicly visible and were not assessed.
