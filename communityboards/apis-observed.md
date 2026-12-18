# APIs Observed While Crawling — NYC Community Boards

The backend and service APIs that board surfaces call or expose, found during the crawl on 2026-12-18. The finding: **no board-owned API exists by design.** Every dataset about boards belongs to another office. The only live board-level JSON comes **by accident**, from WordPress REST on the boards that run WordPress. Machine-readable index: [fruit.json](fruit.json) `apis_observed`.

| API / endpoint | Type | Owner | Public? | Notes |
|---|---|---|---|---|
| **`data.cityofnewyork.us` (SODA)** | Open Data API | Socrata; datasets owned by CAU / OMB / DCP / BPs / Council | Yes | 19 related assets ([opendata-communityboards.md](opendata-communityboards.md)). Strongest: OMB `vn4m-mk4t` (95,389 budget requests) and CAU `ruf7-3wgc` (59-board directory). |
| **`cb<borough>.cityofnewyork.us/cbN/wp-json/`** | WordPress REST (incidental) | Boards on the shared multisite (WP Engine) | Yes, undocumented | Advertised through a `Link: rel="https://api.w.org/"` header on MN2, BX6 and BK10. |
| **`…/cb10/wp-json/tribe/events/v1/events`** | The Events Calendar REST | Brooklyn CB10 | Yes | Returned `total: 7`, with Monthly Board Meetings on 2026-12-21, 2027-01-19 and 2027-02-16. **The only machine-readable board meeting feed found.** |
| `…/cb10/wp-json/wp/v2/posts` | WordPress REST | Brooklyn CB10 | Yes | Returns 2019 template placeholders ("News Title 3", "Resource Title 2"). The site was launched from a template and those posts were never removed. |
| `cbsix.org/wp-json/`, `cb9m.org`, `brooklyncb8.org` | WordPress REST (incidental) | Individual boards | Yes | Each board uses a different plugin set (for example contact-form-7, mc4wp and pods on MN6). |
| `planninglabs.carto.com/api/v2/sql` | CARTO SQL | DCP | Referenced by the Profiles bundle | Not called directly in this crawl. |
| `geosearch.planninglabs.nyc/v2/autocomplete` | Geocoder | DCP | Referenced | Usable for address → district lookup. Not called. |
| `edm-publishing.nyc3.digitaloceanspaces.com/db-community-profiles/latest/output/cd_administrative.csv` | Static CSV | DCP | **403** | The backing data for the Profiles app was not publicly readable on 2026-12-18. |
| `api.github.com/repos/NYCPlanning/labs-cd-needs-statements` | GitHub API | DCP | Yes | Holds 103 FY folders of needs-statement PDFs (FY2008–FY2027). |
| `form.jotform.com/bkbpjotforms/2027-brooklyn-cb-application` | Third-party form | Brooklyn BP | Form only | Membership intake. No API and no status lookup. |
| `www.nyc.gov/site/<boro>cbN` | Livesite HTML | NYC.gov | HTML | 33 boards. No content API. |

**Not verified:** whether DCP's Zoning Application Portal (ZAP) records community board ULURP recommendations, and the Manhattan, Bronx and Staten Island BP application intakes.
