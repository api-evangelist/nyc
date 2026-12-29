# APIs Observed While Crawling — NYC Service

This file lists the backend and service APIs that NYC Service's surfaces call or expose, as surfaced during the crawl on 2026-12-29. **There is a working JSON API behind the volunteer listings, but the vendor owns it.** HandsOn Connect's search endpoints return structured occurrence data keyed on Salesforce IDs, and they are undocumented, unversioned and served as `text/html`. The city's own API (Socrata SODA) carries only stale exports. Machine-readable index: [fruit.json](fruit.json) `apis_observed`.

| API / endpoint | Type | Owner | Public? | Notes |
|---|---|---|---|---|
| **`POST www.nycservice.org/search/RetrieveFirstLoadForListingInSearch`** | Vendor-internal search | HandsOn Connect | Undocumented, unauthenticated | Body `blockId=<search block>`. Returns `{code, message, totalOccurrences, occurrencesMore, facets, listingOpportunities}` with `Content-Type: text/html`. Block 89499 (`/search`) returned **204** occurrences, a first page of 50, and facets for 84 organizations, 29 issue areas, 13 populations, 10 activity types, 4 age groups and 2 schedule types. Each listing has 40 fields (`SID`, `Title`, `OrganizationName`, `OrganizationUrl`, `LatitudeLongitude`, `ScheduleType`, `SpotsAvailable`, `VolunteersStillNeeded`, `StartDateTimeValue`, `Type`, …). Block 92590 (`/events`) returned 6; block 92617 (`/youth-action-month`) returned 1. |
| `www.nycservice.org/search/*` (others) | Vendor-internal AJAX | HandsOn Connect | Undocumented | Named in the JS bundle, **not called**: `GetOpportunitiesSearchResultBlockListing` (paging), `getOpportunitiesCalendar`, `BrowseOrganizationByParameter`, `GetDropdownValuesSearchResult`, `SaveSearch`, `getShareSearchLink`. |
| `www.nycservice.org/Registration`, `/organization-registration`, `/auth/login` | Form posts into Salesforce | HandsOn Connect → Salesforce | Public forms; sign-up needs an account | Hidden inputs declare the target object and field: 43 `Contact` fields (volunteer) and 39 `Account` fields (organization). No API. |
| `df2000001ms2meag.my.salesforce.com/sfc/p/…` | Salesforce Content Distribution | NYC Service's Salesforce org | Public links | 24 distinct report links. They return a Salesforce viewer page (`noindex`), not a direct file URL. |
| **`data.cityofnewyork.us` (SODA)** | Open Data API | NYC (Socrata / Tyler) | **Yes, open** | 6 NYC Service datasets with `/resource/<id>.json`. This is the only city-run API, and every asset is historical or stale (newest: 2024 survey, `irna-apch`, data updated 2025-11-24). |
| `www.nyc.gov/nycservice` | Redirect stub | NYC.gov | Public (HTML) | `meta refresh` to `www.nycservice.org`; `/site/nycservice/` is 404. |
| SendGrid forms | Newsletter signup | SendGrid (Twilio) | Vendor | `cdn.forms-content-1.sg-form.com`. |
| Google (GA, reCAPTCHA, Translate), ShareThis | Vendor scripts | Google / ShareThis | Vendor | Analytics beacons, bot scoring, translation, share buttons. |

## Takeaways

- **An API exists, but it is the vendor's.** The listing data a consumer wants is one POST away. Because it is a private HandsOn Connect controller, nobody should build on it, and the city cannot promise it will stay.
- **No API for the core transaction.** Signing up for an opportunity, the everyday resident interaction, requires a HandsOn Connect account and form flow. Organization onboarding works the same way.
- **The open API carries yesterday's data.** SODA is the only owned, documented surface, and it serves 2018/2019 snapshots that share no key with the live system.
- **No agent-native surface.** The [OpenAPI](openapi/nycservice.yaml) and [MCP artifact](mcp/nycservice-mcp.json) here propose one owned contract that publishes the live matching data and adds the net-new `sign_up_to_volunteer` write.
