# APIs Observed While Crawling — Mayor's Office of Ethnic and Community Media (MOECM)

This file lists the backend and service APIs that MOECM's surfaces call or expose, as surfaced during the crawl on 2026-12-29. **MOECM has no API of its own, but its spend and directory data are on Open Data**, which makes Socrata a real API for the office. Around it sit a public CSV that drives the directory search, a closed event-registration form, a contact form, and PDFs that hold everything about compliance. Machine-readable index: [fruit.json](fruit.json) `apis_observed`.

| API / endpoint | Type | Owner | Public? | Notes |
|---|---|---|---|---|
| **`data.cityofnewyork.us` (SODA): `n56u-3hzv`, `gc4z-q69i`, `9tn4-3mgm`** | Open Data API | MOECM | **Yes, open** | The only documented MOECM APIs. Updated 2025-12-31, 2025-09-30 and 2023-02-17 (historical); all `Automation: No`. |
| **`www.nyc.gov/assets/ethnicmedia/data/Citywide-Marketing-Directory.csv`** | Static CSV | MOECM | **Yes, undocumented** | Read by the directory search page with PapaParse. 293 rows, 8 columns (name, type, website, email, phone, community, geographic focus, languages); Last-Modified 2025-10-06; CORS headers present. Same outlets as `gc4z-q69i`; 3 names differ (two show encoding damage). |
| `a002-irm.nyc.gov/EventRegistration/RegForm.aspx?eventGuid=…` | ASP.NET form (IIS 10) | NYC IRM event-registration system | Form; **closed** | The Citywide Marketing Directory application. GET redirects to `RegClosed.aspx?eventId=5343`. Not submitted. |
| `apps.nyc.gov/nyc-mailform/validation` | Form POST | NYC.gov | Form | Contact form (reCAPTCHA). Not submitted. |
| `www.nyc.gov/assets/ethnicmedia/downloads/pdf/*` | Static PDF | MOECM | Yes | 17 linked: 6 annual reports, 10 per-agency dashboards (annual and quarterly preliminary), 1 FY2022 waiver table. The dashboards have a text layer, so they parse, but they are the only source of the ECM/general split. |
| `data.cityofnewyork.us/resource/9z9b-6hvk.json` | Open Data API | **LMEC** | Yes | Latin Media Organizations: 91 geocoded businesses, frozen 2017-09-16. |
| `legistar.council.nyc.gov/LegislationDetail.aspx?ID=4950999…` | Web page | City Council | Yes | LL83 text (Int 2313-A). |

## What is not there

- **No ECM flag anywhere machine-readable.** `n56u-3hzv` has the placement; `gc4z-q69i` has today's outlet list; nothing ties a placement to the directory edition in force when it ran. MOECM computes the split, then publishes it as a PDF.
- **No per-agency compliance after FY2021** on Open Data. `9tn4-3mgm` has a share for FY2020-21 only; FY2023-FY2025 shares are in dashboards.
- **No waiver data** beyond HTML name lists (and one FY2022 PDF with amounts and justifications).
- **No reporting endpoint.** Agencies and placement vendors "self-report" quarterly; the channel is not public.

## Takeaways

1. The cheapest fix is a column, not a system: an `ecm_outlet` boolean (or the directory outlet name) on each `n56u-3hzv` row. Every published percentage, and the FY2023 misprint, would then be checkable from Open Data.
2. The second is a table: publish the per-agency dashboard rows (ECM, general, in-scope, out-of-scope, total, waiver) as a dataset each year, instead of a "Print To PDF".
3. The directory CSV and `gc4z-q69i` are the same list kept twice; serving the page from the dataset would remove the drift (3 names) and the encoding damage.
4. The two forms (directory application, quarterly reporting) are where an API would replace manual work: see `submitDirectoryApplication` and `submitAdPlacementReport` in [openapi/moecm.yaml](openapi/moecm.yaml).
