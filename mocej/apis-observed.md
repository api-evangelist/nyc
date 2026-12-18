# APIs Observed While Crawling — MOCEJ

Crawl date 2026-12-18. Machine-readable index: [fruit.json](fruit.json) `apis_observed`.

| API / endpoint | Type | Owner | Public? | Notes |
|---|---|---|---|---|
| **`data.cityofnewyork.us` (SODA)** | Open Data API | NYC (Socrata/Tyler) | Yes | **46** MOCEJ-labeled assets (28 datasets, 13 maps, 5 files). **41** with data last updated > 1 year ago. Only 5 flagged automated. |
| **`apps.nyc.gov/content-api`** (`v2/nav/climate/`, `v1/content/climate/{page}`, `v1/content-references/climate`, `v1/contents/climate/Public/tags`) | Content JSON API | NYC.gov shared platform | Public, **undocumented** | Every page of the MOCEJ site is a JSON document (`id, name, type, description(HTML), url, siteId, relatedContent, media`). 125 content references (42 reports & publications, 16 initiatives). Verified 200 JSON. |
| `nyc.beam-portal.org` | Reporting portal | **DOB** | Login | LL97 reports, CBL disputes, extension requests. No public API observed. |
| `data.cityofnewyork.us` — LL84 2023+ (`5zyy-y8am`), LL84 monthly (`fvp3-gcb2`), LL84 2011–2021 editions | Open Data API | **DOB** | Yes | The live benchmarking feed (updated 2026-12-15) is DOB's; MOCEJ holds only the 2022 edition (`7x5e-2fxh`). |
| `accelerator.nyc` | Program site | NYC Accelerator | HTML | nginx + Varnish. No API. |
| Google Forms | Form | Google | Public | EJNYC All In hearing registration / sign-up. |

## Takeaways

- **There is a MOCEJ API — it just isn't called one.** The content API serves structured JSON; documenting it is near-zero cost.
- **No climate-data API beyond Socrata**, and most of the Socrata surface is frozen.
- **The transactional climate laws (LL84/LL97) are DOB's.** MOCEJ sets policy; DOB runs the filing.
- **The honest MOCEJ write is civic**: commenting on the Environmental Justice plan — today a Google Form and in-person hearings.
