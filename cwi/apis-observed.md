# APIs Observed While Crawling — NYC Commission on Women's Issues (CWI) / Commission on Gender Equity (CGE)

This file lists the backend and service APIs that CWI's and CGE's surfaces call or expose, as observed on 2026-12-30. **CWI's only API is one Open Data dataset from 2018. CGE has no data API, but its whole website is served by an undocumented JSON content API.** Machine-readable index: [fruit.json](fruit.json) `apis_observed`.

| API / endpoint | Type | Owner | Public? | Notes |
|---|---|---|---|---|
| **`data.cityofnewyork.us` (SODA): `pqg4-dm6b`** | Open Data API | CWI | **Yes, open** | NYC Women's Resource Network: 1,147 rows, updated 2018-11-07, "As needed", `Automation: No`. The only asset under the CWI label. Not linked from CGE's site. |
| **`apps.nyc.gov/content-api/v2/nav/genderequity`** | JSON | NYC.gov | **Yes, undocumented** | Page tree for CGE: 29 entries with `id`, `parentId`, `url`, `name`, `position`, `lastmod` (epoch ms). No auth. |
| **`apps.nyc.gov/content-api/v1/content/genderequity/{page}`** | JSON | NYC.gov | **Yes, undocumented** | One object per page: `{id, name, type, description, url, siteId, relatedContent, media}`. `description` is the page HTML. 31 pages read, all 200; `relatedContent` and `media` were empty arrays on the home page. |
| `apps.nyc.gov/nyc-mailform/validation` | Form POST | NYC.gov | Form | CGE Contact Form with reCAPTCHA. Not submitted. |
| `forms.office.com/…` | Microsoft Forms | CGE (tenant unverified) | Form | Workshop request. JS-rendered; not read or submitted. |
| `a002-irm.nyc.gov/EventRegistration/RegForm.aspx` | ASP.NET WebForms | NYC.gov | Form | Newsletter sign-up. Not submitted. |
| `www.nyc.gov/assets/genderequity/downloads/pdf/*` | Static PDF | CGE | Yes | 202 distinct PDFs, all 200. |
| `women.nyc` | Website | City | Challenge | Radware bot manager; not assessed. |
| `data.cityofnewyork.us/resource/423i-ukqr.json` | Open Data API | **OTI** | Yes | Local Law 18 Pay and Demographics, Agency Report Table (96,168 rows, data 2018-2022, updated 2026-01-06). |
| `data.cityofnewyork.us/resource/ci93-uc8s.json` | Open Data API | **SBS** | Yes | Certified Business List (11,703; 6,433 WBE; updated 2026-12-22). |
| `data.cityofnewyork.us/resource/27x4-cbi6.json` | Open Data API | **DOHMH** | Yes | Pregnancy-Associated Mortality (328 rows, 2016-2023, updated 2026-12-21). |
| `data.cityofnewyork.us/resource/dbpt-pbmd.json` | Open Data API | **DCAS** | Yes | EEO-4 Reports (1,505 rows, updated 2024-05-22). Related; not bound. |
| `legistar.council.nyc.gov` | Web (Legistar) | City Council | Yes | 31 links from CGE pages to local laws. |

## Takeaways

- **CGE already has a public JSON API. It just carries no data.** The nav and page endpoints are stable and unauthenticated, and they give every page an id and a `lastmod`. Adding typed fields to the page objects (report kind, year, PDF URL, law number and year, task force role) would turn the existing API into the `/reports`, `/laws` and `/task-forces` routes this assessment proposes. No new platform is needed.
- **The only women-specific dataset is orphaned.** `pqg4-dm6b` should move to a CGE label, get a stable ID and be refreshed or retired openly. Today it is the top hit for "women" on NYC Open Data and comes from a commission that ended in 2015.
- **Gender pay, women-owned business and maternal-health data exist, but under other owners.** The proposed API binds them with attribution. It does not claim them for CGE.
- **Nothing in CGE's write path is an API.** There is a mail form, a Microsoft Form and an ASP.NET sign-up. The Local Law 173 pay data mandate has no intake that we could find, which makes it the place to start API-first.
