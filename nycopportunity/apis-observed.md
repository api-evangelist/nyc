# APIs Observed While Crawling — NYC Opportunity

Backend/service APIs NYC Opportunity's surfaces call or expose, surfaced during the crawl (2026-12-18). Unlike almost every other NYC agency assessed, NYC Opportunity **has a documented, owned REST API** — the **NYC Benefits Screening API** — but it is gated behind an account request and stateless. Machine-readable index: [fruit.json](fruit.json) `apis_observed`.

| API / endpoint | Type | Owner | Public? | Notes |
|---|---|---|---|---|
| **`screeningapi.cityofnewyork.us`** | REST API (screening) | **NYC Opportunity** (AWS via OTI) | Documented; **token-gated** | `POST /eligibilityPrograms` (household + person composition → `{type, eligiblePrograms[code,name]}`), `POST /bulkSubmission/import` (CSV), `POST /authToken`, `/forgotPassword`, `/confirmPassword`. API Gateway + CloudFront. Root → `403 MissingAuthenticationToken`; `/eligibilityPrograms` → `401` on live **and** `sandbox.` hosts. Stateless. |
| `screeningapidocs.cityofnewyork.us` | API docs (**OpenAPI 3.0**) | NYC Opportunity | Public | Spec at `CityOfNewYork/screeningapi-docs/dist/resources/benefits_screening_api.yaml` ("Benefits Screening API Documentation" 1.0.0; servers live + sandbox). Request builder, bulk form, change-password form. Loads `polyfill.io`. |
| `access.nyc.gov/wp-json` | WordPress REST API | NYC Opportunity (WP Engine) | **Public, undocumented** | `/wp/v2/programs` (X-WP-Total 77), `/wp/v2/populations-served` (9), `/wp/v2/agencies` (51), `/wp/v2/smnyc-email`, `/wp/v2/smnyc-sms`, custom `/api/v1/terms`. A CMS side effect, not a product. |
| `access.nyc.gov/wp-admin/admin-ajax.php` (`action=drools`) | Internal AJAX | NYC Opportunity | Internal | The ACCESS NYC screener posts Drools JSON here and renders `./results?…` from URL parameters. |
| **`data.cityofnewyork.us` (SODA)** | Open Data API | NYC (Socrata / Tyler) | **Yes** | **33** assets; only `kvhd-5fmu` (Weekly, automated) and `yjpx-srhp` updated within a year. `qcqw-kzj6` is an href pointing at the Screening API. |
| `povertyatlas.nyc.gov`, `equity.nyc.gov`, `workforcedata.nyc.gov` | Data-tool front-ends | NYC Opportunity | Public UI; **no documented API** | Next.js / React apps. |
| `www.nyc.gov/site/opportunity/` | Informational site | NYC.gov shared platform ("Livesite") | Public (HTML) | No content API. |

## Takeaways

- **The API exists — the door doesn't.** A published OpenAPI spec, sandbox, bulk endpoint and open-source rules; but no self-serve key, and both hosts refuse unauthenticated calls.
- **Stateless by design.** A screen can't be retrieved, audited or handed to an application — the gap the net-new `createScreeningReferral` fills.
- **Two APIs over the same program content.** SODA `kvhd-5fmu` and the incidental WordPress REST API both serve programs; neither is the product.
- **Not observed:** the Screening API's authenticated behavior (no account was requested) — taken from the published spec.
- The [OpenAPI](openapi/nycopportunity.yaml) + [MCP artifact](mcp/nycopportunity-mcp.json) here propose one owned contract that opens the screen self-serve and stateful and adds the handoff to [HRA](../hra/).
