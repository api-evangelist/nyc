# Technology & Vendor Inventory — Mayor's Office of Ethnic and Community Media (MOECM)

This file lists what MOECM's public surfaces are built on and which third parties they depend on. It was fingerprinted from response headers, page markup, linked scripts and file metadata during the crawl on 2026-12-29. MOECM has **one small site on the standard nyc.gov platform** (12 pages). Its directory search is a client-side filter over a static CSV, its directory application ran on the City's **IRM event-registration** system, and everything it reports is a PDF.

## Front doors

| Surface | URL | What it does |
|---|---|---|
| MOECM site | `www.nyc.gov/site/ethnicmedia/` | 12 pages returned 200: home, about, staff, careers, LL83, EO47, directory guidelines, directory search, annual reports, dashboards, waived agencies, contact. Links **17 PDFs** under `/assets/ethnicmedia/downloads/pdf/`. |
| Directory search | `…/directory/citywide-marketing-directory.page` | Filter by type of media, community, geographic focus, language and name; 20 results a page |
| Directory guidelines / application | `…/directory/citywide-marketing-directory-guidelines.page` | Today: "under review and will re-open in the 2027 Spring". On 2025-03-11 (Wayback): guidelines, per-medium document lists and an "Apply Here" link to IRM EventRegistration |
| Directory application | `a002-irm.nyc.gov/EventRegistration/RegForm.aspx?eventGuid=…` | Redirects to `RegClosed.aspx?eventId=5343`: "CITYWIDE MARKETING DIRECTORY APPLICATION is now closed." |
| Reports / dashboards / waivers | `…/reports/agency-ad-spend.page`, `…/agency-ad-spend-dashboard.page`, `…/waived-agencies.page` | Accordion lists of PDFs; waivers as HTML tables (names, plus acronyms for FY2022-FY2024) |
| Contact | `…/contact/contact.page` | nyc-mailform (Name, Email, Organization, Reason, Message) + reCAPTCHA |
| Careers | `…/about/careers.page` | One link to a SmartRecruiters posting ("Citywide Marketing Manager") |

## MOECM site on nyc.gov

| Layer | Technology / Vendor | Evidence |
|---|---|---|
| CMS | **NYC.gov "Livesite"** (OpenText TeamSite) | `<!--ls:begin[component-…]-->` markers, `iw_component` divs |
| CDN / edge | **Akamai** | `x-akamai-transformed`, `server-timing: cdn-cache; desc=REVALIDATE`, `ak_p` |
| RUM / APM | **Dynatrace** | `x-oneagent-js-injection: true`, `dtCookie`, `/ruxitagentjs_ICA7NVfqrux_…js` |
| Analytics | **Webtrends** | `/assets/home/js/webtrends/webtrends_v10.js`, `/assets/ethnicmedia/js/agencies/agency-wt.js` |
| Load balancer | **AWS ALB** | `AWSALB` / `AWSALBCORS` cookies |
| App server | Java servlet container (inferred) | `JSESSIONID`, `server: nginx` |
| Front-end | jQuery 1.9.1, jQuery UI 1.10.1, Modernizr 2.6.2, **PapaParse** | `/assets/home/js/libs/…` |
| Directory search | `citywide-marketing-directory-filter.js` (10,332 bytes) | `var file = "/assets/ethnicmedia/data/Citywide-Marketing-Directory.csv"; Papa.parse(file, …)`; fixed column indexes (name 0, type 1, website 2, email 3, phone 4, community 5, focus 6, languages 7) |
| Directory data file | static CSV | `text/csv`, 28,317 bytes, `last-modified: Mon, 06 Oct 2025`, `access-control-allow-headers` present; 293 rows, 8 columns |
| Maps / translation | Google Maps JS API (template-wide), Google Translate widget | `maps.googleapis.com/maps/api/js?v=3.exp&sensor=false`; `translate.google.com/translate_a/element.js` |
| Forms | **nyc-mailform** + Google reCAPTCHA | `action="https://apps.nyc.gov/nyc-mailform/validation"`, form "Contact Ethnic Media" |
| Error leak | Livesite component failure | Home page: hidden `<xmp id='exceptionStackTrace'>There was an error - check the logs for details</xmp>` (no stack contents) |

## Directory application (IRM EventRegistration)

| Layer | Technology | Evidence |
|---|---|---|
| Host | `a002-irm.nyc.gov` (City IRM application host) | URL |
| Server | **Microsoft IIS 10.0**, **ASP.NET** 4.0.30319 | `Server: Microsoft-IIS/10.0`, `X-Powered-By: ASP.NET`, `X-AspNet-Version: 4.0.30319` |
| App | "EventRegistration" (`RegForm.aspx`, `RegClosed.aspx`) | An event sign-up system used as the directory application; event 5343 |
| Upload model | all documents at submission, no save | Checklist PDF: "YOU WILL NOT BE ABLE TO SAVE THE APPLICATION ONCE STARTED" |
| Paper step | physical copies by mail | "Current Physical copies of your publication … Please send to: … 253 Broadway 9th Floor" |

## Documents

| Document set | Producer | Evidence |
|---|---|---|
| Annual reports FY2022-FY2025 | **Adobe InDesign** 18.1 (Windows) → 21.0 (Macintosh) | `pdfinfo` Creator |
| FY2021 EO47 compliance report | Adobe InDesign 16.1 | `pdfinfo` |
| FY2020 EO47 compliance report | Microsoft Word for Microsoft 365 | `pdfinfo` |
| FY2024 / FY2025 per-agency dashboards | spreadsheet → **"Microsoft: Print To PDF"** | `pdfinfo` Producer; text layer intact |
| FY2023 dashboards, FY2022 waivers | PScript5 → Acrobat Distiller 23.0 | `pdfinfo` |
| Directory checklist | Acrobat PDFMaker 24 for Word | `pdfinfo` |

The 10 PDFs whose headers were recorded all share `last-modified: Wed, 24 Dec 2025 16:19:2x GMT`, which suggests a bulk re-upload rather than original publication dates; the dashboards carry their own "Published:" lines (FY2023: November 2023; FY2024: March 2025; FY2024 Q1: December 2023).

## Data

| Platform | Use |
|---|---|
| **NYC Open Data (Socrata)** | `n56u-3hzv`, `gc4z-q69i`, `9tn4-3mgm`; all "Automation: No" |
| Legistar | LL83 text (Int 2313-A), linked from four pages |
| MOME's site | EO47 PDF (`/assets/mome/pdf/mayor-executive-order-47.pdf`), linked from two pages |

## Third parties and ownership

- Everything MOECM publishes (pages, CSV, PDFs) is on `www.nyc.gov`, and the application form is on a City host.
- Third parties in the page path: Akamai, Dynatrace, Webtrends, AWS, Google (Maps, Translate, reCAPTCHA) and SmartRecruiters (careers link).
- No secrets, API keys or tokens were found in the pages, the filter script or the form page.
