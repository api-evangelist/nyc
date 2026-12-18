# APIs Observed While Crawling — DOP

Backend/service APIs the DOP surfaces call or expose, from the crawl of 2026-12-18. DOP's only machine-readable surface is **Socrata SODA** over its 18 datasets. There is **no DOP-owned API**. Machine-readable index: [fruit.json](fruit.json) `apis_observed`.

| API / endpoint | Type | Owner | Public? | Notes |
|---|---|---|---|---|
| **`data.cityofnewyork.us` (SODA)** | Open Data API | NYC (Socrata / Tyler) | **Yes** | 18 DOP datasets; 14 refreshed 2026-09-18 / 2026-10-30. `/resource/<id>.json` verified on `c87b-2j3i` (127 rows), `y3gq-zv28` (802), `u6p4-fsey` (580), `xsj8-452q` (205). Field `borough` behind display "Region". |
| `www.nyc.gov/site/probation` | Informational site | NYC.gov shared platform (Livesite) | HTML | Content only. Data page links MMR/PMMR (`dop-pmmr-2026.pdf`, 200) and Local Law 90 recidivism report (`local-law-90-cy24.pdf`, 200). |
| `www.nyc.gov/site/neon` | Informational site | DOP / Livesite | HTML | NeON programs; Nutrition Kitchen hours as prose + `kitchen-all-times-2026.pdf`. |
| `apps.nyc.gov/nyc-mailform/validation` | Form relay | NYC.gov shared | Form POST + reCAPTCHA | Backs the Identifying Information Complaint Form (First/Last Name, Email, Phone, Date, Message). Email relay, not an API. |
| `a860-openrecords.nyc.gov` | Records portal | Citywide (not DOP) | **403 to our crawler** | DOP's FOIL page routes all FOIL here. Existence taken from DOP's link; not fetched successfully. |
| DOP Program Locator | Search UI | DOP / Livesite | HTML | Zip/borough search box; Google Maps JS loaded; **backing data source not identified (unverified)**. |

## Takeaways

- **Socrata is the API.** The monthly data is good, but fragmented across 16 look-alike tables with display/field name drift and empty rows.
- **The place layer has no API and stale data.** The most-viewed DOP dataset is a 2017 office directory.
- **No write surface.** Contact is an email relay; Volunteer/Donate has nothing.
- **No agent-native surface.** The [OpenAPI](openapi/dop.yaml) + [MCP artifact](mcp/dop-mcp.json) propose one.
