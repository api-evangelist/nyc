# Low-Hanging Fruit Index — NYC Civic Engagement Commission (CEC)

**Agency:** NYC Civic Engagement Commission (CEC): created by the November 2018 ballot (City Charter Chapter 76) to run a citywide participatory budgeting program (The People's Money), provide interpreters at poll sites (the Voter Language Assistance, or VLA, program) with a Language Assistance Advisory Committee, support community boards with training, and partner with community organizations (including the TRIE Neighborhood Initiative)
**Assessed:** 2026-12-29
**Method:** Outside-in crawl (browser UA, paced ~1 request/second). I walked `nyc.gov/site/civicengagement/` breadth-first from the home page: 172 pages requested, 170 returned 200 and 2 returned 404 (`voting/how-to-vote.page`, `about/artist-in-residence.page`, both linked). The pages link 181 PDFs, 73 DOC/DOCX/RTF/TXT/PPTX files and 58 newsletter issues. I downloaded and parsed the 2025 and 2026 Annual Reports (88 and 87 pages, Canva), the VLA methodology (2020 original and the 2025 and 2026 amendments), the PB rules, the 2024 Language Access Implementation Plan, the TRIE PDFs and three sets of 2026 minutes. I fingerprinted participate.nyc.gov (Decidim) and read its processes and all 15,106 proposals in 9 components through its public GraphQL API (titles, states, taxonomies and dates; no author fields). I fingerprinted the vote and results vendors (Decision21, Blueberry Pop) and the voting-site map (Azure Static Web App over Airtable; one GET of its data endpoint). I verified the Open Data label `Civic Engagement Commission (CEC)` via the Socrata Discovery API (2 assets) and searched the catalog for related feeds. Nothing was submitted, no vote was cast, no login was attempted and no account was created.

Companion artifacts: [tech-stack.md](tech-stack.md), [apis-observed.md](apis-observed.md), [crosswalk.md](crosswalk.md), [opendata-cec.md](opendata-cec.md).

## Headline findings

1. **CEC's Open Data is stale and nobody is pointed to it.** The Discovery API returns exactly **2** CEC assets, `ajin-gkbp` Population and Languages of LEP Speakers by Community District (**8,024** rows) and `9ji4-nien` Population of LEP Speakers by Community District (**59** rows). Both hold only ACS **2015-2019**, were last updated **2022-04-25** (1,709 days ago) though they promise "Annually", and say `Automation: No`. No CEC page links either one. Since 2026-04-30 CEC's own methodology uses 2019-2023 data and promises to refresh it every three years.
2. **The poll sites that get interpreters are published as pictures.** The 2026 Annual Report's Appendix C (November 2025 General) and D (June 2026 Primary) list each language, site name, address, ZIP and voters served, as **images** (six pages; text extraction returns nothing). From the report text: November 2025, **88** Election Day sites with 90 language services and **42** early-voting sites with 63, serving **1,559** voters; June 2026, 100 and 50 sites, 365 voters. The program page says next-election sites "will be posted on this page when available"; on 2026-12-29 none were. BOE's `mifw-tguq` poll-site list was last updated 2018-10-29.
3. **The People's Money already has an API.** participate.nyc.gov is **Decidim** behind an AWS load balancer named `lb-cec-participate-prd`, and `/api` answers public GraphQL read queries (introspection off): 5 processes, and **15,106** ideas and projects (cycle 5 so far 2,789; cycle 4 2,162; cycle 3 3,886; cycle 2 1,962; cycle 1 4,221). Every `voteCount` is 0; voting runs elsewhere. Cycles 1-3 were bulk-loaded (each component's ideas share one 2025 publish date).
4. **Per-item vote counts are not published as data.** The winning-ideas pages link "a detailed breakdown of the voting results" at `cec.blueberrypop.com/2026/results` and `cec2025.blueberrypop.com/results`, script-rendered Next.js pages whose served HTML holds only a placeholder template (zeros) until Firebase client code runs; whether the rendered page shows full per-item counts was not verified. CEC's announced figures (2026: **134,418** ballots, 122,380 paper and 12,038 online; Bronx 35,067, Brooklyn 31,952, Manhattan 18,626, Queens 35,585, Staten Island 13,188) are page and report text.
5. **The write path is paper, email and third-party forms.** Idea Generation workshops (460 or 473, the report gives both) collect paper Idea Worksheets that partners re-key into participate.nyc.gov (370 cycle-5 ideas are `official`, posted by the organization). Requests to add interpreter languages or poll sites arrive by email; interpreter applicants email resumes to the vendor; organizations ask for a CEC workshop through an Airtable form; volunteers use Microsoft Forms.

> **Reframe:** HPD = *expose* a private owned API; MOFP = *complete* what it publishes; CECM = *convene* the steps before approval; MOECM = *flag* the one missing field. **CEC = tabulate what it already counts.** The ballots are counted, the interpreters' tallies are kept, the trainings' attendance is logged, and the ideas sit in a database with a working API. What is missing is the table: a dataset, a CSV, a documented endpoint.

## The fruit

| # | Name | Entity | Where the data lives | Open Data twin |
|---|---|---|---|---|
| 1 | Population and Languages of LEP Speakers by CD | `LepLanguageEstimate` | SODA | ✅ `ajin-gkbp` (2015-2019, stale) |
| 2 | Population of LEP Speakers by CD | `LepCommunityDistrict` | SODA | ✅ `9ji4-nien` (2015-2019, stale) |
| 3 | Voter Language Assistance page | — | HTML | — |
| 4 | VLA poll site lists with utilization | `PollSiteLanguageService` | **images** in Annual Report PDF | ❌ gap |
| 5 | VLA methodology + CVALEP allotment table | `VlaLanguageAllotment` | PDF / DOCX | ❌ gap |
| 6 | Voting/Poll Sites (BOE) | `PollSite` | SODA | 🟡 `mifw-tguq` (2018; no languages) |
| 7 | Historical Voter Turnout (CFB) | `VoterTurnout` | SODA | ✅ `rixx-fc37` (CFB) |
| 8 | Interpreter conduct and training rule | — | DOCX | — |
| 9 | Get Involved in VLA (LAAC, volunteers, interpreters) | `LanguageAssistanceRequest` | HTML + Microsoft Forms + email | ❌ **net-new write** |
| 10 | The People's Money processes | `PbProcess` | Decidim GraphQL | ❌ gap |
| 11 | Submitted ideas | `PbIdea` | Decidim GraphQL (15,106 records) | ❌ gap |
| 12 | Winning ideas pages | `PbBallotResult` | HTML | ❌ gap |
| 13 | Detailed voting results | `PbBallotResult` | Blueberry Pop (serves zeros) | ❌ gap |
| 14 | Online ballot, earlier cycles | `PbBallotResult` | Decision21 (Firebase) | — |
| 15 | Community voting events and locations | `PbVotingSite` | Azure Static Web App → Airtable (292) | ❌ gap |
| 16 | Implemented projects | `PbProject` | Decidim + Annual Report | ❌ gap |
| 17 | PB rules and resolutions | — | PDF / DOCX | — |
| 18 | Council PBNYC ballot items (2012-2017) | `CouncilPbBallotItem` | SODA | ✅ `wwhr-5ven` (Council, frozen) |
| 19 | TRIE neighborhoods, ZIPs, partners | `TrieNeighborhood` | Google Docs PDFs | ❌ gap |
| 20 | Public meetings (50) and hearings (3) | `CommissionMeeting` | HTML + PDF/DOCX/RTF/TXT/PPTX | ❌ gap |
| 21 | Resolutions | — | HTML + PDF/DOCX | — |
| 22 | Community board trainings | `CommunityBoardTraining` | HTML (Zoom) + Annual Report appendix | ❌ gap |
| 23 | Annual Reports 2021-2026 | — | Canva PDF | — |
| 24 | Newsletter archive + sign-up | — | HTML + Mailchimp | — |
| 25 | Contact form | — | nyc-mailform | — (correctly private) |
| 26 | Identifying Information complaint form | — | nyc-mailform | — (correctly private) |
| 27 | Request for Engagement | — | Airtable form | — |
| 28 | **Submit a People's Money idea** | `PbIdeaSubmission` | paper worksheet / Decidim login | ❌ **net-new** |
| 29 | **Request an interpreter language or poll site** | `LanguageAssistanceRequest` | email / mail form | ❌ **net-new** |

## APIs & vendors observed (see [apis-observed.md](apis-observed.md), [tech-stack.md](tech-stack.md))

- **Socrata SODA**: 2 stale CEC datasets, plus CFB's turnout, BOE's poll sites (2018) and the Council's PBNYC ballots (2017).
- **Decidim GraphQL** at participate.nyc.gov/api: public, read-only, undocumented, introspection disabled.
- An undocumented **JSON** endpoint (`/api/GetAirtableData`) on an Azure Static Web App, proxying raw **Airtable** records for the voting-site map.
- Vote and results vendors: **Decision21** (React + Firebase, for the 2023 and 2024 cycles) and **Blueberry Pop** (Next.js on Google Cloud, 2025 and 2026 results).
- **Airtable** (workshop views, engagement form), **Microsoft Forms** (volunteers), **Google Forms**, **Mailchimp**, **Zoom** and **WebEx** (meetings and trainings), **YouTube**, **Canva** (reports), **Google Docs** (TRIE PDFs).
- nyc.gov **Livesite** behind **Akamai**, with **Dynatrace**, **AWS ALB**, **nyc-mailform** and reCAPTCHA. Some published links are still wrapped in **Outlook SafeLinks**.

## Reverse-engineered entities

`LepCommunityDistrict` · `LepLanguageEstimate` · `VoterTurnout` (CFB's) · `PollSite` (BOE's) · `PollSiteLanguageService` · `VlaLanguageAllotment` · `PbProcess` · `PbIdea` · `PbBallotResult` · `PbProject` · `PbVotingSite` · `CouncilPbBallotItem` (Council's) · `CommissionMeeting` · `CommunityBoardTraining` · `TrieNeighborhood` · `PbIdeaSubmission` (net-new write) · `LanguageAssistanceRequest` (net-new write). Community districts join by `borocd` (CEC's LEP data ↔ CFB turnout ↔ BOE poll sites); languages by name (ACS labels mapped to the 13 VLA languages); PB ideas by Decidim id.

## Next

1. **JSON Schema** per entity, reconciling the two LEP datasets, the methodology tables, the Annual Report appendices, Decidim's proposal model, the voting-site records and the related feeds ([schemas/](schemas/)). Done.
2. **OpenAPI** with LEP districts and languages, VLA languages, interpreter services and poll sites, turnout, PB cycles, ideas, results, projects, voting sites, Council PBNYC ballots, meetings, trainings and TRIE neighborhoods as resources, plus the net-new `POST /pb/ideas` and `POST /language-assistance-requests` ([openapi/cec.yaml](openapi/cec.yaml)). Done.
3. **MCP** artifact: `find_lep_community_districts`, `get_lep_community_district`, `find_lep_languages`, `find_poll_site_interpreters`, `request_language_assistance`, `list_vla_languages`, `find_poll_sites`, `get_poll_site`, `get_voter_turnout`, `list_peoples_money_cycles`, `find_pb_ideas`, `get_pb_idea`, `submit_pb_idea`, `get_pb_results`, `find_pb_projects`, `find_pb_voting_sites`, `find_council_pb_ballot_items`, `list_commission_meetings`, `find_community_board_trainings`, `list_trie_neighborhoods` ([mcp/cec-mcp.json](mcp/cec-mcp.json)). Done.
4. **Bindings** to Open Data: 5 bound, 2 partial, 11 no-source, 2 write ([bindings.json](bindings.json)). Every row of every bound/partial source was mapped through its binding and validated against the schema. Done.
