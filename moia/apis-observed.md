# APIs Observed While Crawling — Mayor's Office of Immigrant Affairs (MOIA)

This file lists the backend and service APIs that MOIA's surfaces call or expose, as surfaced during the crawl on 2026-12-29. **MOIA has no API, but it has data endpoints by accident.** Two of its search pages download a CSV file and filter it in the browser, so the directory and the coordinator list are already machine-readable at stable URLs. The We Speak NYC class finder embeds its whole class list as JSON. The documented API is Socrata, with two datasets that stopped in 2020–2021. Machine-readable index: [fruit.json](fruit.json) `apis_observed`.

| API / endpoint | Type | Owner | Public? | Notes |
|---|---|---|---|---|
| **`www.nyc.gov/assets/immigrants/data/immigrant-serving-organizations.csv`** | Static CSV, parsed client-side (PapaParse) | MOIA | **Yes, undocumented** | Backs the directory search. 1,792 rows; header `Name of Organization, Programs and Services, Areas of Legal Assistance, Types of Legal Assistance, Languages Other than English Spoken at Organization, Website/Social Media Account, Street Address , City/Borough, State, Zip, URL to Google Map (do not delete), Phone, Email` plus 5 blank columns. Last-Modified 2026-12-11. CORS headers present. |
| **`www.nyc.gov/assets/immigrants/data/language-access-coordinators.csv`** | Static CSV, parsed client-side | MOIA | **Yes, undocumented** | Backs the coordinator search. 50 rows: `Agency name, Agency acronymn [sic], Language Access Coordinator name, Language Acces Coordinator title [sic], Website, LAIP, Updated date`. Last-Modified 2026-01-26. |
| `wespeaknyc.cityofnewyork.us/classes-near-you/` (`var data = [...]`) | JSON embedded in HTML | MOIA (We Speak NYC) | Yes, undocumented | 75 classes with `id`, `location` (address, `lat`, `lng`, Google `place_id`), `class_title`, `start_date`/`end_date` (MM/DD/YYYY), `class_time`, `contact`, `contact_email`. |
| `wespeaknyc.cityofnewyork.us/wp-json/` | WordPress REST API | MOIA (We Speak NYC) | Framework default | I read only `/wp/v2/types`: posts, pages, LearnDash course types. No class post type, so the class list is not reachable through the REST API. |
| `apps.nyc.gov/nyc-mailform/validation` | Form POST | NYC.gov | Form | Four MOIA contact forms. Not submitted. |
| `a002-irm.nyc.gov/EventRegistration/RegForm.aspx` | ASP.NET WebForms | NYC | Form | English-class volunteer and host sign-ups. Not submitted. |
| `forms.office.com` (2 forms) | Microsoft Forms | unverified tenants | Form | Outreach event requests; detention support. |
| `airtable.com/appE1N3KTjEHOwcJb/…` | Airtable shared form | unverified (RRLC) | Form | Rapid Response Legal Collaborative intake. |
| 800-354-0365 / 311 | Phone | MOIA | Phone | The only front door to free legal help. Not called. |
| **`data.cityofnewyork.us` (SODA): `mcti-yg8i`, `pnpe-ubtz`** | Open Data API | NYC (Socrata / Tyler) | **Yes, open** | The only documented MOIA API. Updated 2020-02-06 and 2021-01-08; `Automation: No`. |
| `data.cityofnewyork.us/resource/kvhd-5fmu.json` | Open Data API | NYC Opportunity | Yes | Benefits Platform: 2 MOIA program rows (`P119en`, `P121en`). |
| `data.cityofnewyork.us/resource/dzvt-6g3v.json` | Open Data API | OTI / NYC311 | Yes | 311 Interpreter Wait Time: 1,070,123 calls, 2023-01-01 → 2026-11-30. The one citywide language access feed that is live. |
| `data.cityofnewyork.us/resource/erm2-nwe9.json` | Open Data API (311) | NYC311 | Yes | Searched for language access complaints (`complaint_type` or `descriptor` containing "language" or "interpret"): **0** rows. The LL30 report counts 150 complaints. |

## Takeaways

- **The data is one step from an API.** Both CSVs are public, current and served with CORS headers. Moving them to Open Data, or simply documenting them, turns two widgets into two APIs. The changes needed are an ID column, a cleaned borough field and a data dictionary.
- **The legal-help path has no API at any point.** Finding a site means reading a PDF. Getting a screening means calling a hotline that does not book. Detention support and RRLC intake go to third-party forms.
- **Language access is measured but not published as data.** MOIA compiles 45 agencies' interpretation, translation and complaint counts every year into a PDF. OTI's 311 Interpreter Wait Time is the only live citywide feed.
- **No agent-native surface.** The [OpenAPI](openapi/moia.yaml) and [MCP artifact](mcp/moia-mcp.json) here propose one contract: `find_legal_help_near_me` and the directory as reads, plus the net-new `request_legal_screening` and `request_moia_event` writes.
