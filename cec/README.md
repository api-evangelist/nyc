# cec — Low-Hanging Fruit Assessment

Domain in the [NYC Exploration](../README.md) project. An outside-in [low-hanging-fruit assessment](https://apievangelist.com/2016/04/13/formalizing-my-approach-to-identifying-the-low-hanging-api-fruit/) of the **NYC Civic Engagement Commission (CEC)**, the Charter-mandated commission (Chapter 76, created by the 2018 ballot) that runs **The People's Money** (citywide participatory budgeting), the **Voter Language Assistance** program (interpreters at poll sites), training and support for the 59 **community boards**, and the TRIE Neighborhood Initiative. It is taken through the full design-first method: assessment → tech/vendor inventory → APIs-observed → Open Data crosswalk → JSON Schemas → OpenAPI → MCP artifact → bindings.

## Files

- [low-hanging-fruit.md](low-hanging-fruit.md) / [fruit.json](fruit.json): the fruit index. CEC's two Open Data datasets, the VLA program pages, methodology and image-only poll-site tables, The People's Money on participate.nyc.gov (Decidim) with its ideas, winners, vendor results pages and voting-site map, the Council's PBNYC history, meetings, trainings, TRIE, the forms, and the two net-new writes.
- [tech-stack.md](tech-stack.md): technology & vendor inventory. NYC.gov **Livesite** behind Akamai/Dynatrace/AWS ALB; **Decidim** (Rails) on AWS for participate.nyc.gov; vote and results vendors **Decision21** (Firebase) and **Blueberry Pop** (Next.js on Google Cloud); an **Azure Static Web App** map over **Airtable**; Microsoft Forms, Google Forms, Mailchimp, Zoom, WebEx; **Canva** annual reports.
- [apis-observed.md](apis-observed.md): **Socrata SODA** with two stale datasets, Decidim's undocumented public **GraphQL** API (15,106 ideas and projects), and an undocumented **JSON** proxy to Airtable (292 voting sites).
- [crosswalk.md](crosswalk.md): fruit ↔ APIs ↔ Open Data (2 CEC datasets, plus CFB's turnout, BOE's poll sites and the Council's PBNYC ballots).
- [opendata-cec.md](opendata-cec.md) / [opendata-cec.json](opendata-cec.json): both CEC Open Data assets with row counts, freshness and column schemas, and the civic datasets other owners publish.
- [schemas/](schemas/): individual JSON Schema per object: `lep-community-district` · `lep-language-estimate` · `voter-turnout` · `poll-site` · `poll-site-language-service` · `vla-language-allotment` · `pb-process` · `pb-idea` · `pb-ballot-result` · `pb-project` · `pb-voting-site` · `council-pb-ballot-item` · `commission-meeting` · `community-board-training` · `trie-neighborhood` · `pb-idea-submission` · `language-assistance-request` (+ shared `_common`, which `$ref`s nyc-commons for Borough, Coordinates, Address, BBL, BIN and CouncilDistrict).
- [openapi/cec.yaml](openapi/cec.yaml): OpenAPI 3.1 contract `$ref`ing each object (19 paths / 20 operations).
- [mcp/cec-mcp.json](mcp/cec-mcp.json): design-first MCP server definition (20 agent tools; artifact, not a deployment).
- [bindings.json](bindings.json): each read operation bound to its Open Data source (5 bound, 2 partial, 11 no-source, 2 write).

## What was found

CEC **counts** constantly. It almost never **tabulates** what it counts:

1. **The Open Data is stale and orphaned.** There are **2** CEC assets, `ajin-gkbp` (8,024 rows: 59 community districts x 136 languages) and `9ji4-nien` (59 rows). Both are ACS **2015-2019**, last updated **2022-04-25** (1,709 days) against an "Annually" promise, and neither is linked from any of CEC's 172 pages. The VLA methodology moved to 2019-2023 data on 2026-04-30.
2. **The interpreter sites are a picture.** Which poll sites got which languages, and how many voters each served, appears only as **image tables** in the 2026 Annual Report: November 2025, 88 Election Day sites (90 services) and 42 early-voting sites (63 services), **1,559** voters assisted; June 2026, 100 and 50 sites, 365 voters. There is no BOE site number in them, and BOE's own poll-site dataset was last updated in 2018.
3. **The People's Money has an API nobody documents.** participate.nyc.gov is **Decidim**, and its GraphQL endpoint answers public read queries: 5 cycles and **15,106** ideas and projects. Every `voteCount` is 0, because voting happens on vendor sites.
4. **Per-item vote counts are not published as data.** The "detailed breakdown of the voting results" CEC links to (Blueberry Pop, 2025 and 2026) is a script-rendered page: its served HTML is a template with placeholder zeros, and any counts arrive only when a browser runs its Firebase client code, so nothing machine-readable is served. The totals (**134,418** ballots in 2026: 122,380 paper, 12,038 online) and the 20 winners are page text and Annual Report text.
5. **Writes run on paper and email.** Workshop ideas are written on worksheets and re-keyed by partners; requests for more interpreter languages or poll sites arrive by email; interpreter applicants email resumes to a vendor.

**The gap here is tabulation, not activity.** An agent asked "will there be a Russian interpreter at my poll site?" or "how many votes did the Bronx Mobile Health Clinic get?" finds the first answer in a picture and the second nowhere. "Which community districts have the most limited English proficient voters?" is answerable from Open Data, with 2015-2019 numbers.

**Reframe (vs. the earlier domains):**

| | HPD | MOFP | CECM | MOECM | **CEC** |
|---|---|---|---|---|---|
| Platform | Angular SPA over a private owned REST API | Livesite; Power BI, Tableau, ArcGIS; Excel reporting | Livesite + in-house CEMS (ASP.NET) | Livesite + a CSV-fed directory | **Livesite; Decidim (with GraphQL) for PB; vendor vote/results sites; Azure + Airtable map; Canva PDFs** |
| Core problem | owned API, not published | Open Data current but missing spend | approved events only; nothing before approval | placements on Open Data, the compliance flag only in PDFs | **counts kept as images, page text and vendor pages; Open Data frozen at 2015-2019** |
| Modernization verb | **expose** | **complete** | **convene** | **flag** | **tabulate** |

## Reverse-engineered entities

`LepCommunityDistrict` · `LepLanguageEstimate` · `VoterTurnout` (CFB) · `PollSite` (BOE) · `PollSiteLanguageService` · `VlaLanguageAllotment` · `PbProcess` · `PbIdea` · `PbBallotResult` · `PbProject` · `PbVotingSite` · `CouncilPbBallotItem` (City Council) · `CommissionMeeting` · `CommunityBoardTraining` · `TrieNeighborhood` · `PbIdeaSubmission` (net-new write) · `LanguageAssistanceRequest` (net-new write). CEC's own data joins on community district (`borocd`) and language; CFB's turnout joins through its CDTA codes (`BK01` → 301); poll sites would join on BOE site number, which CEC's tables lack.

Adjacent domains: poll sites, ballots and BOE's own interpreters are the Board of Elections' ([../vote.nyc/](../vote.nyc/)); turnout and NYC Votes are the CFB's ([../cfb/](../cfb/)); PBNYC is the City Council's ([../council.nyc.gov/](../council.nyc.gov/)); community board appointments and parliamentary training are the Borough Presidents' ([../communityboards/](../communityboards/), [../manhattanbp/](../manhattanbp/) and siblings); language access policy is shared with MOIA ([../moia/](../moia/)); TRIE neighborhoods come from the Taskforce report (Mayor's Office of Equity).

## Bindings and how they were checked

`bindings.json` binds 7 read operations to Open Data. Every column named in `id`, `fields` and `filters` was checked against `https://data.cityofnewyork.us/api/views/<id>.json`. Then **every row** of each source (8,024 + 59 + 107,447 + 1,231 + 1,491) was loaded into DuckDB, projected through the binding with the query Lambda's own `Source.value()` (handler imported with bytecode writing off; no shared files written), null-pruned as the engine does, and validated against the object schema with `jsonschema` (nyc-commons `$ref`s resolved locally): **0 invalid rows of 119,542**. Addresses are objects built with `$expr`; boroughs, election levels and VLA languages map to enums with `$column`/`$map`/`$default: null` (BOE's `STATEN IS`, Council's numeric borough code, ACS `Haitian` → `Haitian Creole`); counts, percentages and dates are cast (CFB's `NA` → null; CEC's CVALEP fraction → percent). The two item routes key on `borough_cd_code` (59 distinct of 59) and BOE `site_number` (1,231 distinct of 1,231). No item route is offered for the language, turnout or PBNYC sets, which have no single-column key.

## Method & caveats

This was an outside-in crawl (browser UA, about 1 request/second): 172 CEC pages (170 returned 200, 2 returned 404), about 20 document downloads, read-only GraphQL queries to participate.nyc.gov (no author fields kept), the HTML and bundles of the two vote/results vendors, one GET of the voting-site map's data endpoint, and about 40 Socrata API calls. **No form was submitted, no vote was cast, no login was attempted, no account was created.**

Not verified:
- **Whether the Blueberry Pop results pages fill in real counts in a browser.** The served HTML is a placeholder template; the page bundles Firebase client code, and a headless browser run did not complete. Per-item vote counts were not found anywhere else.
- **Which vendor hosts the 2025-2026 online ballot.** Results are "powered by Blueberry Pop"; the ballot itself was not opened. Decision21 links appear only for the 2023 and 2024 cycles.
- **Who operates participate.nyc.gov.** The load balancer is named for CEC and the CSP names `participate-prd.nyc.gov`; a monitoring host (`argus.osp.cat`) suggests a Decidim service vendor, not confirmed. The Decidim version is hidden (`version: null`).
- **The poll-site image tables were read, not transcribed.** Counts of sites and voters come from the report's text; the per-site rows were not keyed in.
- **Why Decidim (2,162 ideas, 366 advanced to assemblies) and the Annual Report (2,213 and 413) differ** for cycle 4; withdrawn or hidden ideas may explain part (28 are withdrawn).
- **The Airtable views, Microsoft Forms and Google Forms** were not opened beyond their embed URLs.
- Older annual reports, most transcripts and the PPTX decks were not parsed.

The Open Data label was verified via the Socrata Discovery API (`attribution` and `Dataset-Information_Agency` = "Civic Engagement Commission (CEC)" → 2 assets). Row counts and distributions come from full SODA pulls and columns from `/api/views/<id>.json`. PB idea counts come from GraphQL pagination; report figures from `pdftotext`.
