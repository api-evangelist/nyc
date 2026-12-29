# Technology & Vendor Inventory — Mayor's Office of Immigrant Affairs (MOIA)

This file lists what MOIA's public surfaces are built on and which third parties they depend on. It was fingerprinted from response headers, page markup and linked scripts during the crawl on 2026-12-29. MOIA has **one main site on the standard nyc.gov platform**. Its programs and intake are spread across a WordPress site, an ASP.NET registration app, nyc.gov's mail-form service, Microsoft Forms, a partner's Airtable form and a phone hotline. The interesting part is not a vendor. Two of MOIA's searches are **CSV files parsed in the visitor's browser**.

## Front doors

| Surface | URL | What it does |
|---|---|---|
| MOIA site | `www.nyc.gov/site/immigrants/` | 89 pages crawled: legal resources (17 topic pages), city services, language access (hub, LL30 compliance, coordinators), about/reports, contact, 32 press releases. Links **747 PDFs** and 1 PPTX. |
| Organization directory | `…/contact/directory-of-organizations.page` | Client-side search over `assets/immigrants/data/immigrant-serving-organizations.csv` |
| Coordinator search | `…/language-needs/agency-language-access-plans-and-contacts.page` | Client-side search over `assets/immigrants/data/language-access-coordinators.csv` |
| Legal help | 800-354-0365 / 311 "Immigration Legal" | Hotline, Mon–Fri 9–8, Sat–Sun 9–5; "does not schedule callers for appointments" |
| Legacy ActionNYC | `www.nyc.gov/site/actionnyc/index.page` | 6.5 KB meta-refresh to `www1.nyc.gov/site/immigrants/help/legal-services/actionnyc.page` (an old path) |
| We Speak NYC | `wespeaknyc.cityofnewyork.us` | English-learning videos/courses and an in-person class finder |
| Asylum seeker site | `www.nyc.gov/site/asylumseekers/index.page` | **404** on 2026-12-29 (linked from the Asylum Seeker Resources page for the Wolof guide) |

## MOIA site on nyc.gov

| Layer | Technology / Vendor | Evidence |
|---|---|---|
| CMS | **NYC.gov "Livesite"** (OpenText TeamSite) | `livesite-version: 22`; `/iwov-resources/fixed-layout/` stylesheet; `ls:begin[...]` injection comments |
| CDN / edge | **Akamai** | `x-akamai-transformed`, `server-timing: cdn-cache; desc=REVALIDATE`, `ak_p` |
| RUM / APM | **Dynatrace** + **Akamai mPulse** | `x-oneagent-js-injection: true`, `dtCookie`, `/ruxitagentjs_…js`; `s.go-mpulse.net/boomerang/` |
| Analytics | **Webtrends** | `/assets/home/js/webtrends/webtrends_v10.js`, `/assets/immigrants/js/agencies/agency-wt.js` |
| Load balancer | **AWS ALB** | `AWSALB` / `AWSALBCORS` cookies |
| App server | Java servlet container (inferred) | `JSESSIONID`, `server: nginx` |
| Client-side data | **PapaParse** + jQuery 1.9.1 | `/assets/home/js/libs/papaparse.min.js`; `immigrant-serving-organizations-directory.js` (10.3 KB) and `language-access-coordinators.js` (8.2 KB) call `Papa.parse(file, {download: true})` |
| Data files | Static CSV on `/assets/immigrants/data/` | `content-type: text/csv`; CORS `access-control-allow-headers` present; Last-Modified 2026-12-11 and 2026-01-26 |
| Maps | Google Maps JS API loaded on every page | `maps.googleapis.com/maps/api/js?v=3.exp&sensor=false` in the template. No MOIA map was found; the directory CSV only stores a Google Maps search URL per row. |
| Translation | Google Translate widget | `translate.google.com/translate_a/element.js` |
| Forms | **nyc-mailform** | Volunteer, Media Inquiries, Disability Services Facilitator, Email the Commissioner → `apps.nyc.gov/nyc-mailform/validation` |
| Documents | PDF on `/assets/immigrants/downloads/pdf/` | Legal Support Centers flyer: **Canva** (2 pages, 2026-01-26). FY26 LL30 report: Adobe Acrobat (145 pages, 2026-12-15). |

## We Speak NYC (wespeaknyc.cityofnewyork.us)

| Layer | Technology / Vendor | Evidence |
|---|---|---|
| CMS | **WordPress** | `Link: <…/wp-json/>; rel="https://api.w.org/"`, `wp-content`, `admin-ajax` |
| LMS | **LearnDash** | `/wp-json/wp/v2/types` lists `sfwd-courses`, `sfwd-lessons`, `sfwd-topic`, `sfwd-quiz`, `sfwd-certificates`, `groups` |
| Hosting | **WP Engine** | `x-powered-by: WP Engine`, `x-cache-group` |
| CDN | **Cloudflare** | `server: cloudflare`, `cf-ray`, `__cf_bm` |
| SEO | Yoast | robots.txt "YOAST BLOCK", `Crawl-delay: 10` |
| Class finder | Inline JSON + Google Maps | `var data = [...]` (75 records with `lat`/`lng`/`place_id`, ACF-style field names), `var markers = [` |

## Intake and partner platforms

| Capability | Platform | Evidence / status |
|---|---|---|
| Volunteer to teach English / host a class | **a002-irm.nyc.gov** EventRegistration (ASP.NET WebForms) | `Server: Microsoft-IIS/10.0`, `X-AspNet-Version: 4.0.30319`, `__VIEWSTATE`, `__AntiXsrfToken`. Opened, not submitted. |
| Request a MOIA representative | **Microsoft Forms** | `forms.office.com/pages/responsepage.aspx?id=FijINVZs…` |
| Detention support (KYR and RRLC pages) | **Microsoft Forms** | `forms.office.com/pages/responsepage.aspx?id=88wm8u-E…`, a different tenant prefix from the one above. **Unverified** which organization owns it. |
| RRLC intake | **Airtable** | `airtable.com/appE1N3KTjEHOwcJb/shrjW9kZFQIjdEJtI`. Probably partner-run (the page says "fill out their intake form"); **unverified**. |
| Legal screening / appointment | none online | Phone hotline only; the 33 sites are reached by calling them. **Who staffs the hotline is not stated on the site (unverified).** |
| Interpretation at events | unnamed vendor | `mcti-yg8i` description: "MOIA contracts with a vendor to provide in-person interpreters". Vendor not named. |
| Funding opportunities | **PASSPort** (MOCS) | Links to `passport.cityofnewyork.us` and `a127-pip.nyc.gov` (Payee Information Portal). |
| Staffing | cityjobs.nyc.gov | 8 job postings linked from the careers page (incl. Director of Language Services). |

## The pattern: maintained data, kept as files

MOIA does keep current, structured data. The directory CSV was modified 18 days before this assessment, and the Legal Support Centers page says "Last updated November 24, 2026". The LL30 report applies one table template to 45 agencies. But each dataset is kept in a format that only one consumer reads. One CSV feeds one jQuery widget, one Canva flyer feeds a printer, and one PDF goes to the Council. Open Data holds two exports that stopped before the 2020–2021 refresh cycle and never resumed.

## Modernization implications

1. **Publish the two CSVs to Open Data** and point the widgets at SODA. It is the same file, now with an API, a data dictionary, an ID column and a cleaned `City/Borough`.
2. **Make the Legal Support Center list a dataset** (33 rows: site, address, phone, borough, languages, services). Generate the 55 flyers from it, not the reverse.
3. **Publish the LL30 per-agency table** (45 rows a year) as a dataset next to the report.
4. **Give legal screening a contract.** Today the only door is a phone line that cannot book. The net-new `POST /legal-screening-requests` ([OpenAPI](openapi/moia.yaml)) routes a structured request to a provider and returns a status, with privacy rules written into the contract. An agent-native layer on top ([MCP artifact](mcp/moia-mcp.json)) is the low-hanging fruit.
