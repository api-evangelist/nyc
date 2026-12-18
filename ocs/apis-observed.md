# APIs Observed While Crawling — OCS

Backend/service APIs the OCS surfaces call or expose (2026-12-18). There is **no OCS-owned API** and **no OCS-labelled data**. Machine-readable index: [fruit.json](fruit.json) `apis_observed`.

| API / endpoint | Type | Owner | Public? | Notes |
|---|---|---|---|---|
| **`data.cityofnewyork.us` (SODA)** | Open Data API | NYC (Socrata/Tyler) | Yes | **0** assets for `Mayor's Office of Community Safety (OCS)` / `Office of Community Safety (OCS)`. **29** under ENDGBV. Keyword searches for B-HEARD, Crisis Management System, gun violence, mental health crisis, encampment, Prevention of Hate Crimes, violence interrupter returned nothing OCS-family. |
| `neighborhoodsafety.cityofnewyork.us/wp-json/` | WordPress REST | ONS | Yes (incidental) | 414 routes; namespaces include `wp/v2`, `mcp`, `elementor-mcp-composer/v1.0.22`, `elementor-ai/v1`, `wordfence/v1`, `ai1wm/v1`. Page content, not program data. The `mcp` namespace was **not** called. |
| `mentalhealth.cityofnewyork.us/wp-json/` | WordPress REST | OCMH | Yes (incidental) | 363 routes; `wp/v2`, `wpforms/v1`, `cptui/v1`, `track-the-click`. Hosts the B-HEARD page. |
| `www.nyc.gov/communitysafety/contact-ocs` | Form | OCS (AEM) | Public, reCAPTCHA | Message types: Media Inquiry, Partnership inquiry, General Question. No help-request path. |
| `portal.311.nyc.gov` | Service requests | OTI / 311 | Yes | Linked from every OCS page. `Encampment` SRs: NYPD + DHS through Sept 2026, **DHS only** from Oct 2026. |
| `www.nyc.gov/site/stophate`, `www.nyc.gov/content/endgbv` | Informational sites | OPHC, ENDGBV | HTML | No content or data API observed. |

## Takeaways

- **No OCS API and no OCS data.** The umbrella publishes nothing machine-readable.
- **The APIs that do exist are accidents.** Two WordPress REST indexes expose hundreds of authoring/plugin routes (including an Elementor `mcp` namespace) while the program data stays offline.
- **The data that matters belongs to others.** ENDGBV's label, NYPD's shootings and hate crimes, OTI's 311.
- The [OpenAPI](openapi/ocs.yaml) + [MCP](mcp/ocs-mcp.json) here propose one owned contract plus the net-new `requestSupport`.
