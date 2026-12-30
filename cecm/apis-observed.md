# APIs Observed While Crawling — Office of Citywide Event Coordination and Management (CECM)

This file lists the backend and service APIs that CECM's surfaces call or expose, as seen during the crawl on 2026-12-29. **CECM has a real system behind it.** CEMS publishes its approved events to Open Data automatically, and the public Find Events page reads them from an undocumented JSON endpoint. Around CEMS sit a static plaza CSV, a login-only application portal, CityPay, a mail form and PDFs. Machine-readable index: [fruit.json](fruit.json) `apis_observed`.

| API / endpoint | Type | Owner | Public? | Notes |
|---|---|---|---|---|
| **`data.cityofnewyork.us` (SODA): `tvpp-9vvx`, `bkfu-528j`** | Open Data API | CECM | **Yes, open** | CECM's only documented APIs. `tvpp-9vvx` updates daily (2026-12-29); `bkfu-528j` was last updated 2026-07-28 despite "Automation: Yes". |
| **`nyceventpermits.nyc.gov/cems/api/web/FindEvents`** | JSON over form-encoded POST (ASP.NET MVC) | CECM (CEMS) | **Yes, undocumented** | Called by the Find Events page on load. For 2026-12-29 it returned 55 events (Parks 35, Street Activity 18, NYPD 3) with `EventId` matching Open Data `event_id`. It adds `EventDescription` and `SponsorWebsite` (both empty in that response) and returns `Location` as HTML. It does not return sports permits. |
| `nyceventpermits.nyc.gov/cems/GetEventById?eventId=` | HTML fragment (POST) | CECM (CEMS) | Yes, undocumented | Event detail popup, referenced in the `findevents` bundle. Not called. |
| `nyceventpermits.nyc.gov/cems/Login` (E-Apply) | ASP.NET MVC web app | CECM (CEMS) | Login required | SAPO applications, status and permit download. Shared accounts with DCAS, NYPD, Parks and MOME E-Apply. Not logged in. |
| **`www.nyc.gov/assets/cecm/data/plazas.csv`** | Static CSV | CECM | **Yes, undocumented** | Read by `plaza-table.js` with PapaParse for the borough plaza pages. 90 plazas with **level A-D**, availability, area, community board, ZIP, streets, partner and map PDF. CORS `*`; Last-Modified 2026-12-02. The level does not exist on Open Data. |
| `a836-citypay.nyc.gov/citypay/NYCSAPO` | Payment web app (nginx/1.19.5, Play) | NYC (CityPay) | Form | SAPO invoice payment. Not used. |
| `apps.nyc.gov/nyc-mailform/validation` | Form POST (multipart) | NYC.gov | Form | Contact CECM (complaint, question, comment; topic "Enforcement/Violation"; photo upload; reCAPTCHA). Not submitted. |
| `www.nyc.gov/assets/cecm/downloads/pdf/*` | Static PDF | CECM | Yes | Permitting guide (214 pages), SAPO rules, Open Culture report, holiday embargo memo, New Year's Eve and Dyker Heights notices; 19 newsletter PDFs under `/downloads/Newsletter/`. |
| `data.cityofnewyork.us/resource/c5vm-g2dk.json` | Open Data API | **Parks** | Yes | CEMS permit areas (3,370), keyed by `cemsid`. |
| `data.cityofnewyork.us/resource/k5k6-6jex.json` | Open Data API | **DOT** | Yes | Pedestrian plazas (93), with no permit level. |
| `data.cityofnewyork.us/resource/erm2-nwe9.json` | Open Data API | **311 / OTI** | Yes | "Street Fair Vendor" complaints (2,574 since 2020), routed to DCWP. |
| `rules.cityofnewyork.us/codified-rules?agency=CAU` | Web page | Law Department / CAPA | Yes | 50 RCNY, still filed under the Community Assistance Unit. |

## What is not there

- **No pre-approval data.** Applications, community board and plaza partner recommendations, and agency sign-offs all live in CEMS behind a login. Open Data and Find Events show approved events only. A board reviews a street fair weeks before the public can see it.
- **No status API.** Applicants check status by logging in. The public page only lists reasons an application might be "pending".
- **No fee, deadline or plaza-level table** in machine-readable form, apart from the plaza CSV, which is undocumented.
- **No complaint routing.** The FAQ sends event complaints to 311 or the contact form. 311 has no CECM or SAPO agency code, and nothing links a complaint to an `event_id`.
- **No historical refresh since 2026-07-28**, so ended events from August 2026 onward have no API at all.

## Takeaways

1. The cheapest fix is a schedule, not a system: rerun the `bkfu-528j` refresh, which is already automated, and the gap since July closes.
2. Publish `FindEvents` as what it already is, a documented read API over CEMS. It shares `event_id` with Open Data and carries description and sponsor-website fields.
3. Put `plazas.csv` (or a `level` column on DOT's `k5k6-6jex`) on Open Data. It sets every Plaza event's fee and deadline.
4. The pre-approval steps (application, board recommendation, applicant response, resident concern) are where an API would replace logins, letters and a mail form. See `submitPermitApplication`, `submitCommunityBoardRecommendation`, `submitApplicantResponse` and `submitEventConcern` in [openapi/cecm.yaml](openapi/cecm.yaml).
