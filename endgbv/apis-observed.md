# APIs Observed While Crawling — ENDGBV

Backend/service APIs ENDGBV's surfaces call or expose, surfaced during the crawl (2026-12-18). Unlike most Livesite agencies, ENDGBV already sits on **two callable JSON surfaces** — a shared content API and an ArcGIS FeatureServer — but neither is documented as an agency API, and neither is joined to the 29 Open Data assets. Machine-readable index: [fruit.json](fruit.json) `apis_observed`.

| API / endpoint | Type | Owner | Public? | Notes |
|---|---|---|---|---|
| **`apps.nyc.gov/content-api/v2/nav/endgbv`** | Content API (JSON) | NYC shared content platform | **Yes** | 69-node nav tree `{id, siteId, parentId, url, name, position, lastmod, children}`. Same API serves `nychope` (8 nodes). |
| **`apps.nyc.gov/content-api/v1/content/endgbv/{slug}`** | Content API (JSON) | NYC shared content platform | **Yes** | `{id, name, type, description (HTML), url, siteId, relatedContent, media}` — verified for home, family-justice-centers, hotlines, nyc-hope, statistics, training, home+, hope-rides, etc. Undocumented. |
| **ArcGIS FeatureServer** `…/NYC_HOPE_Services_Finder/FeatureServer/0` | ArcGIS REST (Query) | ENDGBV on ArcGIS Online | **Yes** | Live HOPE directory: 159 point features (99 `address_display='Yes'`), 142 fields, `capabilities: Query`, maxRecordCount 1000, data last edited 2026-12-18. Schema includes staff-contact/editor fields — only metadata and counts were read. |
| `finder.nyc.gov/hopeservices/config/runtime-config.json` | App config | ENDGBV / Esri PS | Yes | Maps filters to fields; lists DEV/demo layers; points the app at its ArcGIS layers. |
| `api.nyc.gov/arcgis/rest/services/NYC_OTI_Locator/GeocodeServer` | Geocoder | NYC OTI | key-gated | Used by the Finder for address search. Not called in this crawl. |
| **`data.cityofnewyork.us` (SODA)** | Open Data API | NYC (Socrata / Tyler) | **Yes** | **29** ENDGBV assets — see [opendata-endgbv.md](opendata-endgbv.md). |
| `survey123.arcgis.com/share/e3cc33a8…` | Form | ENDGBV on ArcGIS | Form only | Provider add/update listing intake. No API. |
| `a002-irm.nyc.gov/EventRegistration` | Form (ASP.NET) | NYC shared | Form only | Training / event registration. |

## Takeaways

- **There is API surface — it just isn't an ENDGBV API.** A content-transport API and a GIS layer are callable today; neither is a documented, versioned, resource-oriented contract.
- **The directory exists twice.** Live on ArcGIS (159), frozen on Open Data (306 rows, 2019). Consumers can't tell which is authoritative.
- **Safety is not machine-readable.** Crisis contacts live in page HTML and a config file (with a mismatched number); an agent has no contract that guarantees it will lead with them.
- **No agent-native surface.** The [OpenAPI](openapi/endgbv.yaml) + [MCP artifact](mcp/endgbv-mcp.json) propose one survivor-safe contract and add the net-new `submitProviderListing` write.
