# Technology & Vendor Inventory — Office of Citywide Event Coordination and Management (CECM)

This file lists what CECM's public surfaces are built on and which third parties they depend on. It was fingerprinted from response headers, page markup, linked scripts and file metadata during the crawl on 2026-12-29. CECM runs **two systems**:

- a brochure site on the standard nyc.gov platform (47 pages fetched, all 200);
- the **Citywide Event Management System (CEMS)**, which CECM's Database Division "built from scratch". CEMS is an intranet hub, E-Apply portals for several agencies, a public Find Events search, and the feed behind both Open Data datasets.

Fees go through **CityPay**. Everything CECM publishes that is not an event row is HTML or PDF.

## Front doors

| Surface | URL | What it does |
|---|---|---|
| CECM site | `www.nyc.gov/site/cecm/` (`nyc.gov/cecm` redirects) | About, SAPO, Database, Enforcement, office history, 14 permit-type pages, fees, deadlines, process, rules, plazas, community notices, FAQ, contact |
| E-Apply (SAPO) | `nyceventpermits.nyc.gov/cems/Login` | Account login or creation, then an event-type questionnaire, uploads and a $25 fee. The login page also links Parks and NYPD parade applications |
| Find Events | `nyceventpermits.nyc.gov/cems/findevents` | Public search by date range, borough, agency (Film, NYPD, Parks, Street Activity) and 31 event types. Results load from a JSON endpoint |
| Fee payment | `a836-citypay.nyc.gov/citypay/NYCSAPO` | CityPay for SAPO invoices (credit card or check) |
| Community notices | `…/cultural-events/community-notices.page` | Times Square New Year's Eve 2026 and Dyker Heights Lights 2026, with 4 PDFs |
| Contact | `…/about/contact-cecm.page` | nyc-mailform: message type, topic, borough, message, file upload, name, email, phone, plus reCAPTCHA |
| Rules | `…/permitting/rules.page` | Links `newyorkcity-sapo-rules-2026.pdf` and `rules.cityofnewyork.us/codified-rules?agency=CAU` |

## CECM site on nyc.gov

| Layer | Technology / Vendor | Evidence |
|---|---|---|
| CMS | **NYC.gov "Livesite"** (OpenText TeamSite) | `<!--ls:begin[...]-->` markers, `/iwov-resources/fixed-layout/3-Row Simple.css` |
| CDN / edge | **Akamai** | `x-akamai-transformed`, `server-timing: cdn-cache; desc=HIT`, `ak_p` |
| RUM / APM | **Dynatrace** | `x-oneagent-js-injection: true`, `/ruxitagentjs_ICA7NVfqrux_10351261123132658` |
| Analytics | **Webtrends** | `webtrends_v10.js`, `/assets/cecm/js/agencies/agency-wt.js` |
| Server | nginx front | `server: nginx` |
| Front-end | jQuery, **PapaParse** | `/assets/cecm/js/plaza-table.js` reads `/assets/cecm/data/plazas.csv` with `Papa.parse` |
| Plaza data file | static CSV | `text/csv`, 16,896 bytes, `last-modified: Wed, 02 Dec 2026`, `access-control-allow-origin: *`, 90 rows × 13 columns (plaza, URL, availability, area, borough, level, community board, ZIP, streets, partner, map PDF) |
| Maps / translation | Google Maps JS (template), Google Translate | `maps.googleapis.com/maps/api/js?v=3.exp&sensor=false` (no key in the URL); `translate_a/element.js` |
| Forms | **nyc-mailform** + reCAPTCHA | `<form id="cecmcontactform" action="https://apps.nyc.gov/nyc-mailform/validation" enctype="multipart/form-data">` |
| Error leak | broken Livesite component | home page: hidden `<xmp id='exceptionStackTrace'>There was an error - check the logs for details</xmp>`, with no stack contents |
| Stale render | cached home page | on 2026-12-29 the server-rendered home page read "TODAY NOV 28", with `cdn-cache; desc=HIT` |

## CEMS / E-Apply (nyceventpermits.nyc.gov)

| Layer | Technology | Evidence |
|---|---|---|
| Server | **Microsoft IIS 10.0**, **ASP.NET MVC 5.2** on .NET 4.0.30319 | `Server: Microsoft-IIS/10.0`, `X-AspNetMvc-Version: 5.2`, `X-AspNet-Version: 4.0.30319`, `X-Powered-By: ASP.NET` |
| Transport | HSTS preload | `Strict-Transport-Security: max-age=31536000; includeSubDomains; preload` |
| Front-end | jQuery, jQuery UI, jQuery Validate, Inputmask and a datepicker plugin as ASP.NET bundles | `/cems/bundles/jquery`, `/jqueryval`, `/sitescripts` (99,416 bytes), `/findevents` (4,262 bytes) |
| Search API (undocumented) | `POST /cems/api/web/FindEvents` (form fields `SearchDate`, `SearchDateTo`, `BoroId`, `EventTypeId`, `Agencies`) → JSON | returns `EventId`, `EventName`, `EventDescription`, `SponsorWebsite`, `AgencyName`, `AgencyId`, `EventType`, `StartDateTime` ("06/30/2024 08:00 AM"), `EndDateTime`, `Location` (HTML), `ShareInfo`, `LocationDetails`. The page fires it on load. Agency ids: 5 Film, 6 Street Activity, 7 NYPD, 8 Parks |
| Detail | `POST /cems/GetEventById?eventId=` → HTML fragment | from `findevents` bundle (not called) |
| Date window | the search caps at `maxEtDate = new Date('4/28/2027')` | inline script |
| Analytics | **Google Analytics 4** `G-44CPJ4035Z`, Webtrends, Google Translate | page scripts |
| Template | nyc.gov 2016 header and footer ("City of New York. 2016") | footer text |
| Stale content | the login page still shows "COVID-19 Event Guidelines … As of March 19, the outdoor social gathering limit is 500 people" and a Safety Plan Affirmation | `/cems/Login` text |
| Components (from office history) | intranet database, agency E-Apply sites (SAPO 2009, Parks special events 2010/11, BBP 2011, MOME 2011, Parks athletic fields 2013, NYPD 2014, HRPT 2015, DCAS 2016), violation-notice workflow (2016), overhaul (2018/19), CityPay integration (2020/21), Open Culture workflow (2021) | `/site/cecm/about/office-history.page` |

## CityPay

| Layer | Technology | Evidence |
|---|---|---|
| Server | **nginx/1.19.5** (version disclosed) | `Server: nginx/1.19.5` |
| App framework | **Play Framework** (inferred) | `Set-Cookie: PLAY_SESSION=…` |
| Entry | `http://` link on the CECM home page redirects to `https://` | `Location: https://a836-citypay.nyc.gov/citypay/NYCSAPO` |

## Documents

| Document | Producer | Evidence |
|---|---|---|
| Comprehensive Event Permitting Guide 2026 (214 pages, 3.4 MB) | Acrobat PDFMaker 26 for Word | `pdfinfo`. Created 2026-08-06; Last-Modified 2026-08-13 |
| SAPO rules 2026 (7 pages) | **wkhtmltopdf 0.12.6** (a web-page print of 50 RCNY Chapter 1) | `pdfinfo`. Created 2026-01-02 |
| FY2026 Local Law 80 Open Culture report (2 pages) | PDFMaker 26 for Word | Created 2026-11-13 |
| Holiday embargo memo 2026/27 (2 pages) | PDFMaker 26 for Word | Created 2026-11-09 |
| Newsletter archive | 19 PDFs (Volume 1 issues 1-11, Volume 2 issues 1-8) | `/assets/cecm/downloads/Newsletter/` |
| Plaza maps | per-plaza PDFs | `Urls to Map` column of plazas.csv |

## Data

| Platform | Use |
|---|---|
| **NYC Open Data (Socrata)** | `tvpp-9vvx` (Automation: Yes, daily) and `bkfu-528j` (Automation: Yes, but rows last updated 2026-07-28), both fed from CEMS |
| rules.cityofnewyork.us | 50 RCNY, still filed under agency "CAU" (Community Assistance Unit, the pre-2008 home of SAPO) |

## Third parties and ownership

- The pages, CSV, PDFs, CEMS and CityPay are all on City hosts (`www.nyc.gov`, `nyceventpermits.nyc.gov`, `a836-citypay.nyc.gov`, `apps.nyc.gov`).
- Third parties in the page path: Akamai, Dynatrace, Webtrends, Google (Analytics 4, Maps, Translate, reCAPTCHA).
- No API keys, tokens or credentials were found in the pages, the CEMS bundles (`findevents`, `sitescripts`), `plaza-table.js` or the form. The GA4 measurement ID is public by design.
