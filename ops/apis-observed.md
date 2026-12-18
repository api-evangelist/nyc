# APIs Observed While Crawling — OPS

| API / endpoint | Type | Owner | Public? | Notes |
|---|---|---|---|---|
| **`data.cityofnewyork.us` (SODA)** | Open Data API | NYC (Socrata / Tyler) | **Yes** | 43 OPS assets. `rbed-zzin` supports SODA aggregates (`$select=count(*)` → 836,746). The only real API in the domain — and it is the platform's, not OPS's. |
| `dmmr.nyc.gov/page-data/*.json` | Static build artifacts | OPS | Public, undocumented | Gatsby page-data with Strapi content (e.g. `/page-data/agencies/page-data.json`). Fetchable, but not a contract; shape changes with every build. |
| `a002-irm.nyc.gov/EventRegistration/RegForm.aspx` | HTML form post | NYC shared app | Public form, **no API** | Survey submissions go nowhere machine-readable. |
| `app.powerbigov.us` | Embedded BI | Microsoft | Public view | Capital Projects; no API exposed to the public. |
| `www.nyc.gov/site/operations` | Informational site | NYC.gov | HTML + PDF | No content API. 403 to non-browser agents. |

**No OPS-owned API exists.** Not observed (not probed behind login): any internal MMR data-collection system agencies use to submit indicators.
