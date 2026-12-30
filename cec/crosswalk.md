# Crosswalk — Website Fruit ↔ APIs ↔ NYC Open Data (CEC)

This crosswalk maps the low-hanging fruit on **nyc.gov/site/civicengagement**, **participate.nyc.gov** and the tools they link to two things: (a) the **existing APIs**, meaning Socrata SODA, Decidim's GraphQL and the voting-site JSON, and (b) the **2 CEC datasets** on NYC Open Data, plus the civic datasets owned by CFB, BOE and the City Council. Built 2026-12-29 from [fruit.json](fruit.json) × [opendata-cec.json](opendata-cec.json).

## The reframe: counted, not tabulated

- **HPD:** a private, owned REST API behind an Angular app → *expose.*
- **MOFP:** both datasets current, each missing what the office holds → *complete.*
- **CECM:** approved events published daily, nothing before approval → *convene.*
- **MOECM:** every placement on Open Data except the compliance field → *flag.*
- **CEC:** ballots, interpreter tallies, trainings and ideas all counted, but kept as prose, images and vendor pages, and the language data frozen at 2015-2019 → **tabulate.**

Coverage: ✅ strong open twin · 🟡 stale/partial (disconnect) · ❌ gap (no API, no data).

## Entity crosswalk

| Entity | Website | API today | Open Data | Cov. |
|---|---|---|---|---|
| `LepCommunityDistrict` | — (not linked) | SODA | `9ji4-nien` (CEC, 59 rows, 2022-04-25) | 🟡 stale (ACS 2015-2019) |
| `LepLanguageEstimate` | — (not linked) | SODA | `ajin-gkbp` (CEC, 8,024 rows, 2022-04-25) | 🟡 stale (ACS 2015-2019) |
| `VlaLanguageAllotment` | methodology PDF, Annual Report Appendix E | — | — | ❌ gap (13 rows, 2019-2023 ACS) |
| `PollSiteLanguageService` | Annual Report Appendix C/D (images) | — | — | ❌ **disconnect**: tallies kept, published as pictures |
| `PollSite` | link to BOE's poll site finder | SODA | `mifw-tguq` (BOE, 1,231, 2018-10-29) | 🟡 stale, no languages |
| `VoterTurnout` | — | SODA | `rixx-fc37` (CFB, 107,447, 2026-12-17) | ✅ not CEC's |
| **`LanguageAssistanceRequest`** | Get Involved in VLA; email; contact form | — | — | ❌ **net-new** |
| `PbProcess` | People's Money pages | **Decidim GraphQL** | — | ❌ **disconnect**: live API, no dataset |
| `PbIdea` | participate.nyc.gov proposals | **Decidim GraphQL** (15,106 incl. projects) | — | ❌ **disconnect** |
| **`PbIdeaSubmission`** | paper worksheets; Decidim login | Decidim (login) | — | ❌ **net-new** |
| `PbBallotResult` | winning-ideas pages; Blueberry Pop | — (vendor pages serve zeros) | — | ❌ gap |
| `PbProject` | "All Projects"; Annual Report | **Decidim GraphQL** | — | ❌ disconnect |
| `PbVotingSite` | voting-locations map | **JSON** (Azure → Airtable, 292) | — | ❌ disconnect |
| `CouncilPbBallotItem` | — | SODA | `wwhr-5ven` (Council, 1,491, 2017-05-12) | 🟡 frozen, not CEC's |
| `CommissionMeeting` | 50 meeting pages + documents | — | — | ❌ gap |
| `CommunityBoardTraining` | Community Boards page; Appendix F | — | — | ❌ gap |
| `TrieNeighborhood` | TRIE PDFs | — | — | ❌ gap (small) |

## Fruit → API → dataset

| Fruit | API today | Dataset | Operation | Status |
|---|---|---|---|---|
| LEP by community district | SODA | `9ji4-nien` | `listLepCommunityDistricts`, `getLepCommunityDistrict` | bound |
| LEP by language | SODA | `ajin-gkbp` | `listLepLanguageEstimates` | bound |
| Historical voter turnout | SODA | `rixx-fc37` (CFB) | `listVoterTurnout` | bound |
| BOE poll sites | SODA | `mifw-tguq` (BOE) | `listPollSites`, `getPollSite` | partial |
| VLA poll site lists | images | — | `listPollSiteLanguageServices` | no-source |
| VLA methodology table | PDF | — | `listVlaLanguageAllotments` | no-source |
| People's Money cycles | Decidim GraphQL | — | `listPbProcesses` | no-source |
| Submitted ideas | Decidim GraphQL | — | `listPbIdeas`, `getPbIdea` | no-source |
| Winners and vote breakdown | HTML; vendor pages | — | `listPbBallotResults` | no-source |
| Implemented projects | Decidim GraphQL | — | `listPbProjects` | no-source |
| Voting locations | Azure/Airtable JSON | — | `listPbVotingSites` | no-source |
| Council PBNYC ballots | SODA | `wwhr-5ven` (Council) | `listCouncilPbBallotItems` | bound |
| Public meetings | — | — | `listCommissionMeetings` | no-source |
| Community board trainings | — | — | `listCommunityBoardTrainings` | no-source |
| TRIE neighborhoods | — | — | `listTrieNeighborhoods` | no-source |
| Idea worksheets | — | — | `submitPbIdea` | write |
| Language requests | — | — | `submitLanguageAssistanceRequest` | write |

`no-source` means no Open Data source; several of these have a live API (Decidim, the Airtable proxy) that a dataset could be generated from.

## Join keys

- **Community district.** CEC's LEP sets key on `borough_cd_code` (101-503, 59 values). CFB's turnout names districts by 2020 CDTA (`BK01 Williamsburg-Greenpoint (CD 1 Equivalent)`); the binding derives `borocd` from the prefix. Only 12 of the 59 CDTAs are "Equivalent"; 47 are "Approximation". BOE's `community_board` is borough-local (`16`) and becomes `borocd` with the borough digit.
- **Language.** ACS labels (`Haitian`, `Chinese (incl. Mandarin, Cantonese)`) map to the 13 VLA languages; the methodology spells Bengali "Bangla". Spanish, the largest LEP language (856,530), is served by BOE, not CEC.
- **Poll site.** BOE's `site_number` is the natural key (unique in 1,231 rows); CEC's interpreter tables carry only site name, address and ZIP.
- **PB idea.** Decidim id and reference (`nyc-PROP-2026-10-24410`); borough and topic are taxonomies. Ballot results and projects carry the idea's title, not its id.
- **Council vs. CEC PB.** `wwhr-5ven` is the Council's district PB (2012-2017); CEC's People's Money (2022-) has no Open Data at all.

## What "tabulate" means here

1. Refresh `ajin-gkbp`/`9ji4-nien` with the 2019-2023 ACS figures the methodology already uses, normalize the percentage units, and link them from the VLA pages.
2. Publish **VLA service by poll site** (election, period, language, BOE site number, voters served) as a dataset after each election, instead of images.
3. Document the **Decidim GraphQL** endpoint, and publish ideas, ballots and projects per cycle as datasets generated from it.
4. Publish **per-item vote counts** for each borough ballot (and fix or retire the zero-showing results pages).
5. Replace the Airtable proxy with a curated **voting-sites** feed; list meetings and trainings as data.
6. Replace worksheet re-keying and email with the **net-new writes**.
