# Technology & Vendor Inventory — NYC Commission on Women's Issues (CWI) / Commission on Gender Equity (CGE)

This file lists what CWI's and CGE's public surfaces run on and which third parties they depend on. I fingerprinted them from response headers, DNS, page markup, linked scripts and PDF metadata on 2026-12-30. **CWI has no live surface.** Its nyc.gov site returns 404, and all that remains is one Open Data dataset. **CGE runs one site** on nyc.gov's newer content-API pattern, plus a handful of forms.

## Front doors

| Surface | URL | What it does |
|---|---|---|
| CWI site (former) | `www.nyc.gov/site/cwi/index.page` | **404** on 2026-12-30 |
| CGE legacy URL | `www.nyc.gov/site/genderequity/index.page` | Livesite page whose head injects `<meta http-equiv="refresh" content="0; url=https://nyc.gov/content/genderequity/pages/">` |
| CGE site | `www.nyc.gov/content/genderequity/pages/` | Shell page: About, Focus Areas, Publications, Press, Get Involved (29 nav entries) plus 30 commissioner bios |
| Content API | `apps.nyc.gov/content-api/v2/nav/genderequity`, `/v1/content/genderequity/{page}` | JSON behind every CGE page |
| Downloads | `www.nyc.gov/assets/genderequity/downloads/pdf/` | 202 distinct PDFs linked |
| Contact | `…/pages/contact-cge` | nyc-mailform POST with reCAPTCHA |
| Workshop request | `forms.office.com/Pages/ResponsePage.aspx?id=…` | Microsoft Forms |
| Sign up for updates | `a002-irm.nyc.gov/EventRegistration/RegForm.aspx?eventGuid=…` | ASP.NET WebForms registration |
| Women.NYC | `women.nyc` | Separate City site (launch announced 2018 in a Mayor's Office release CGE links); challenge page to automated clients |

## CGE site on nyc.gov

| Layer | Technology / Vendor | Evidence |
|---|---|---|
| CDN | Akamai | `server-timing: ak_p`, `x-akamai-transformed`, mPulse boomerang snippet |
| Origin | nginx | `server: nginx` on `/content/genderequity/pages/` |
| Rendering | Client-side: jQuery 3.3.1, Bootstrap 4.3.1, Popper, colorbox, jQuery UI | `/assets/home/js/content-api/content-loader.js` fetches nav, then content, and writes `results.description` into `#main` |
| Site config | `/assets/genderequity/js/content-api/content-config.js` | `contentName = "genderequity"`, `sitePath = "/content/genderequity/pages/"` |
| Internal mirror | `apps-csg.csc.nycnet` | Hard-coded in content-loader.js for `-csg` hostnames (internal network; not contacted) |
| RUM / analytics | Dynatrace (ruxitagent), Webtrends v10 | script tags |
| Translation | Google Translate element | `translate.google.com/translate_a/element.js` |
| Fonts | Google Fonts | `fonts.googleapis.com` |

The legacy Livesite page (`/site/genderequity/index.page`) still loads Dynatrace and the same Akamai stack, but serves only the redirect.

## Content API (apps.nyc.gov)

| Aspect | Observation |
|---|---|
| Hosting | `apps.nyc.gov` → Akamai edge (`edgekey.net`) |
| Auth | None for GET |
| Nav | `v2/nav/genderequity` → `{"results": [...]}`: tree of `{id, siteId, parentId, url, name, position, lastmod, children}` |
| Page | `v1/content/genderequity/{url}` → `{id, name, type, description, url, siteId, relatedContent, media}`; `description` is HTML |
| Freshness signal | `lastmod` ranges from 2023-06-06 (Contact CGE, 2022 recaps) to 2026-12-23 (Reports) |
| Other siteIds | `cwi`, `women`, `womensissues`, `commissiononwomensissues` each return a 14-byte body (no site) |

## Documents

| Kind | Tooling | Evidence |
|---|---|---|
| Annual and survey reports | Adobe InDesign (Windows) → Adobe PDF Library | 2025 Annual Report (InDesign 20.5, created 2026-03-25, 44 pp); 2024 Street Harassment Survey (InDesign 20.0, 69 pp); 2020 Pay Equity Report (InDesign 15.1, 43 pp) |
| Advisory board reports | Acrobat PDFMaker for Word | 2025 SHPAB Annual Report (5 pp) |

## Forms and intake

| Form | Platform | Notes |
|---|---|---|
| CGE Contact Form | `apps.nyc.gov/nyc-mailform/validation` | Fields Name*, Organization, Phone, Email*, Message*; reCAPTCHA; `contact-cge.js` |
| Request a Workshop | Microsoft Forms | JS-rendered; not read |
| Sign Up for Updates | `a002-irm.nyc.gov` (IIS 10, ASP.NET 4.0.30319, WebForms `__VIEWSTATE`) | Same app other agencies use for event registration |
| Bystander trainings | Right To Be (`righttobe.org`) | Partner registration |

## Social

Twitter/X `@GenderEquityNYC`, Facebook `GenderEquityNYC`, Instagram `NYCgenderequity`, LinkedIn `nycgenderequity`.

## Women.NYC

`women.nyc` resolves to CloudFront (`13.33.67.x`). It answered curl with a 302 to a Radware bot-manager challenge (`server: rdwr`, `__uzm*` cookies), and `www.women.nyc` returned 403. Its content, platform and data were not assessed.

## Data

| Store | Owner | Notes |
|---|---|---|
| NYC Open Data (Socrata) | CWI label | 1 dataset (`pqg4-dm6b`), 2018 |
| NYC Open Data | OTI, SBS, DOHMH | Related pay, WBE and maternal-health tables |
| Legistar | City Council | 31 links from CGE's pages to local laws |
