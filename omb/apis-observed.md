# APIs Observed While Crawling — OMB

Backend/service APIs the OMB surfaces call or expose (crawl 2026-12-18). The finding: **OMB already moves its content through an API and its numbers through Socrata — but neither is a budget contract.** The Content API serves pages, not publications; SODA serves release-stamped snapshots, not a current budget. Machine-readable index: [fruit.json](fruit.json) `apis_observed`.

| API / endpoint | Type | Owner | Public? | Notes |
|---|---|---|---|---|
| **`data.cityofnewyork.us` (SODA)** | Open Data API | NYC (Socrata / Tyler) | **Yes** | **79** OMB datasets, each with `/resource/<id>.json`. 0 automated; release snapshots. |
| **`apps.nyc.gov/content-api/v1/content/omb/{slug}`** | Content CMS API | NYC (OTI) | Public JSON, **undocumented** | Returns `{id, name, type, description, url, siteId, relatedContent, media}`; `description` is the whole page as HTML. Verified for 10 slugs. |
| **`apps.nyc.gov/content-api/v2/nav/omb`** | Content nav API | NYC (OTI) | Public JSON, undocumented | 6 sections / 34 child pages (About, Publications FY 2015–2027 + archives + descriptions, Budget Basics, Press, Careers/Contact) with `lastmod` epochs. |
| `apps.nyc.gov/content-api/v2/custom-contents/omb` | — | — | **404** | IBO exposes structured publications here; OMB does not. |
| **`www.nyc.gov/assets/omb/downloads/…`** | Static files | OMB | Yes | PDF/XLSX/CSV. `pdf/fps/fy27/fps-sep-2026.pdf` → 200, `application/pdf`, 1.7 MB. |
| `a860-gpp.nyc.gov` | Document archive | DORIS | Yes | Historical OMB annual reports. |
| `www.nyc.gov/content/omb/pages/send-message` | Web form | NYC.gov | Form, no API | "Email the Budget Director": Message Type, Topic (Budget / Mayor's Message / Other), optional anonymity; reCAPTCHA. |

## Takeaways

- **Snapshots, not state.** Every figure needs fiscal year + budget condition + publication date to mean anything; the datasets leave that resolution to the consumer.
- **Documents are the index.** The only list of "which files make up the November Plan" is an HTML blob inside a Content API response.
- **No write, no agent surface.** The [OpenAPI](openapi/omb.yaml) + [MCP](mcp/omb-mcp.json) propose one owned contract plus `submitCommunityBoardBudgetRequest`.
