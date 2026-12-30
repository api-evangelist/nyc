# APIs Observed While Crawling — NYC Civic Engagement Commission (CEC)

This file lists the backend and service APIs that CEC's surfaces call or expose, as surfaced during the crawl on 2026-12-29. **CEC has no documented API of its own beyond two stale Open Data datasets, but it runs one real API without saying so**: the Decidim GraphQL endpoint behind participate.nyc.gov. A second undocumented endpoint serves the People's Money voting sites from Airtable. Votes and results run on vendor sites that expose nothing machine-readable. Machine-readable index: [fruit.json](fruit.json) `apis_observed`.

| API / endpoint | Type | Owner | Public? | Notes |
|---|---|---|---|---|
| **`data.cityofnewyork.us` (SODA): `ajin-gkbp`, `9ji4-nien`** | Open Data API | CEC | **Yes, open** | The only documented CEC APIs. ACS 2015-2019, updated 2022-04-25, "Annually", `Automation: No`. Not linked from CEC's site. |
| **`www.participate.nyc.gov/api`** | GraphQL (Decidim) | CEC | **Yes, undocumented** | Answers read queries without login; introspection disabled. I queried `participatoryProcesses` (5: `Citywidepb`, `Citywidepb2023`, `Citywidepb2024`, `Citywidepb2025`, `Citywidepb2026`), their `components`, and `proposals` in 9 components: **15,106** records (ideas and projects) with `reference`, `title`, `state`, `taxonomies` (borough, topic), `publishedAt`, `withdrawnAt`, `official`, `voteCount`. Page size is capped at 50. Every `voteCount` is 0. No Budgets or voting component exists. Author fields were not requested. |
| **`black-bay-0df4d080f.4.azurestaticapps.net/api/GetAirtableData`** | JSON (Azure Functions → Airtable) | CEC (builder unverified) | **Yes, undocumented** | Backs the "Community voting events and locations" map. Returns **292** raw Airtable records (155 "Voting Location", 137 "Community Voting Event"; Queens 154, Brooklyn 56, Bronx 30, Manhattan 30, Staten Island 22), with Airtable record ids and a base64 geocode cache. `/api/GeocodeAddress` was not called. |
| `cec.blueberrypop.com/2026/results/{borough}`, `cec2025.blueberrypop.com/results/{borough}` | Next.js pages (Google Cloud) | Blueberry Pop | View | The "detailed breakdown of the voting results". Script-rendered; served HTML is a placeholder template. |
| `cecpb.decision21.org/the-peoples-money-2023`, `…-2024` | React SPA (Firebase Hosting + Realtime Database) | Decision21 | Vote (phone/SMS verification) | Online ballot for the 2023 and 2024 cycles. Not used. |
| `airtable.com/embed/appV83CcCGzHCCqP2/…`, `airtable.com/appzqc9WPykyZ3tSG/…/form` | Airtable embed / form | CEC (unverified) | View / form | Cycle 5 IG workshop list; Request for Engagement. Not read (JS-rendered) or submitted. |
| `apps.nyc.gov/nyc-mailform/validation` | Form POST | NYC.gov | Form | Contact and Identifying Information complaint forms. Not submitted. |
| `forms.cloud.microsoft/…`, `docs.google.com/forms/…` | Microsoft Forms, Google Forms | CEC (unverified) | Form | Volunteer interest; one Google form. Not submitted. |
| `www.nyc.gov/assets/civicengagement/downloads/*` | Static PDF/DOCX/RTF/TXT/PPTX | CEC | Yes | Annual reports, methodology, resolutions, minutes, transcripts, Know Your Rights in 16 languages. |
| `data.cityofnewyork.us/resource/rixx-fc37.json` | Open Data API | **CFB** | Yes | Historical Voter Turnout (107,447 rows, updated 2026-12-17). |
| `data.cityofnewyork.us/resource/mifw-tguq.json` | Open Data API | **BOE** | Yes | Voting/Poll Sites (1,231, updated 2018-10-29). |
| `data.cityofnewyork.us/resource/wwhr-5ven.json` | Open Data API | **City Council** | Yes | PBNYC ballot items 2012-2017 (1,491). |

## Takeaways

- **The PB API exists; it needs documenting, not building.** Decidim's GraphQL already serves every idea, its borough, topic and state, and every implemented project. A short page that says "this is public, here are the queries" would make The People's Money the most machine-readable program CEC runs. Adding a vote component (or publishing the vendor's tallies back into Decidim) would close the loop: today `voteCount` is 0 on all 15,106 records.
- **The voting-site list is already a JSON feed.** The map's Azure function returns the full set of 292 voting locations and events as JSON, with Airtable housekeeping fields alongside. A documented feed or an Open Data dataset would make it reusable.
- **Results are the hole.** The only per-item vote counts CEC links to render as zeros in served HTML. Ballot totals and winners exist only as prose.
- **Interpreter data never reaches a machine.** The per-site tallies CEC keeps for its methodology's utilization rule (paragraph 12) are printed as images. Publishing them as a dataset keyed to BOE site numbers is the single most useful VLA change.
