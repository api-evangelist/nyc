# Low-Hanging Fruit Index — NYC Commission on Women's Issues (CWI) / Commission on Gender Equity (CGE)

**Agency:** NYC Commission on Women's Issues (CWI): established by Executive Order 29 of 2002, which restructured the Commission on the Status of Women (Executive Order 28 of 1975). Executive Order 10 of 2015 succeeded it with the Commission on Gender Equity (CGE). CGE was made a Charter agency by Local Law 67 of 2016 and its scope widened by Local Law 45 of 2020. It now sits in the Mayor's Office of Equity & Racial Justice. Dates are from CGE's own history page.
**Assessed:** 2026-12-30
**Method:** Outside-in crawl (browser UA, paced). `nyc.gov/site/cwi/index.page` returns **404**. `nyc.gov/site/genderequity/index.page` meta-refreshes to `nyc.gov/content/genderequity/pages/`, a shell page that fills itself from `apps.nyc.gov/content-api`. I read the nav JSON (29 entries) and the content JSON of 31 pages (all 200). From them I extracted 452 distinct links, including **202** distinct PDF links (all 200 on HEAD) and 30 commissioner bio pages (2 fetched). I downloaded and parsed the 2025 Annual Report, the 2024 Street Harassment Survey Report, the 2025 SHPAB Annual Report and the 2020 Pay Equity Report. `women.nyc` returned a Radware bot-manager challenge, so its content was not assessed. I checked the Open Data labels through the Socrata Discovery API agency facet and searched the catalog for related feeds. I pulled metadata and counts for every bound dataset and all 1,147 rows of `pqg4-dm6b`. Nothing was submitted.

Companion artifacts: [tech-stack.md](tech-stack.md), [apis-observed.md](apis-observed.md), [crosswalk.md](crosswalk.md), [opendata-cwi.md](opendata-cwi.md).

## Headline findings

1. **An orphaned dataset under a defunct label.** The agency facet lists "Commission on Women's Issues (CWI)" with **1** asset. That asset is `pqg4-dm6b`, NYC Women's Resource Network Database: 1,147 organizations, made public 2011-07-27, last updated **2018-11-07** (2,975 days), "As needed", `Automation: No`, with 10,598 views and 49,524 downloads. There is no "Commission on Gender Equity" label. CGE's site does not link the dataset, and CWI's site is gone.
2. **The directory has quality problems.** It has no ID column (1,138 distinct `organizationname` values in 1,147 rows). `borough` is blank on 376 rows and padded on the rest (`QUEENS   `, `STATEN IS`). 771 rows are geocoded and 875 have a URL. The `women_s_groups` flag is empty in all 1,147 rows. A random sample of 39 URLs returned 28 × 200, 6 × 403, 1 × 404 and 4 × no response.
3. **CGE's site is an undocumented JSON API.** `apps.nyc.gov/content-api/v2/nav/genderequity` returns the page tree (ids, names, URLs, `lastmod` in epoch milliseconds). `…/v1/content/genderequity/<page>` returns `{id, name, type, description, url, siteId, relatedContent, media}`, where `description` is the page HTML. It needs no authentication. The content is not data: the 34 laws on the focus pages, for example, are HTML bullets.
4. **202 PDFs, no tables.** The site links annual reports (2015-2017, then 2018-2025), the Marshall Plan for Moms and 2026 Sexual Health Education task force reports, the 2020 Pay Equity Report, 12 newsletters for 2026, one-pagers and the street harassment guide in 11 languages besides English, and the 2024 street harassment survey: **3,736** responses, with 71.5% (2,672) reporting lifetime harassment, all as a PDF.
5. **The gender data is held by OTI, SBS and DOHMH.** OTI's Local Law 18 pay table `423i-ukqr` has 96,168 rows covering data years 2018-2022, updated 2026-01-06; 74,749 rows are `<5`. SBS's `ci93-uc8s` holds **6,433** WBE-certified firms out of 11,703. DOHMH's `27x4-cbi6` has 328 rows of pregnancy-associated mortality (2016-2023). CGE co-chairs the Pay Equity Cabinet and links none of these tables.
6. **The write paths are a mail form and a Microsoft Form.** Contact goes through `nyc-mailform` with reCAPTCHA. Workshop requests go through Microsoft Forms. The newsletter uses the `a002-irm` ASP.NET registration app. Local Law 173 of 2025 (private-employer pay data, per CGE's 2025 Annual Report) has no intake that I could find.

> **Reframe:** HPD = *expose*; MOFP = *complete*; CEC = *tabulate*; MOIA = *publish*. **CWI = revive.** The commission was renamed, and its data stayed behind under the old name and stopped updating. The successor runs a JSON API for its web pages but publishes no datasets. Reviving means re-homing and refreshing the directory under CGE and turning the content CGE already serves as JSON into records.

## The fruit

| # | Name | Entity | Where the data lives | Open Data twin |
|---|---|---|---|---|
| 1 | NYC Women's Resource Network | `ResourceOrganization` | SODA | ✅ `pqg4-dm6b` (2018, orphaned) |
| 2 | CGE site content | — | content API (JSON wrapping HTML) | — |
| 3 | Annual reports 2015-2025 | `CgeReport` | PDF | — |
| 4 | Task force reports | `CgeReport` | PDF | — |
| 5 | Street Harassment Survey 2024 | `StreetHarassmentFinding` | PDF | — |
| 6 | 2020 Pay Equity Report | `WorkforcePayBand` | PDF | 🟡 `423i-ukqr` (OTI) |
| 7 | Local Law 18 pay table | `WorkforcePayBand` | SODA | ✅ `423i-ukqr` (OTI, 2018-2022 data) |
| 8 | Women-owned businesses | `WomenOwnedBusiness` | SODA | ✅ `ci93-uc8s` (SBS, WBE filter) |
| 9 | Pregnancy-associated mortality | `PregnancyMortalityStat` | SODA | ✅ `27x4-cbi6` (DOHMH) |
| 10 | Focus-area legislation | `GenderEquityLaw` | HTML | — |
| 11 | Task forces and boards | `TaskForce` | HTML | — |
| 12 | Events and trainings | `CgeEvent` | HTML | — |
| 13 | Monthly newsletter | `CgeReport` | PDF | — |
| 14 | One-pagers and guides (12 versions each) | `CgeReport` | PDF | — |
| 15 | Contact CGE form | — | nyc-mailform | — |
| 16 | Request a Workshop | **`WorkshopRequest`** | Microsoft Forms | ❌ write |
| 17 | Private-employer pay data (LL 173/2025) | **`PayDataReport`** | — | ❌ net-new |
| 18 | Women.NYC | — | website (not assessed) | — |

## Prioritized fruit

1. **Re-home and refresh `pqg4-dm6b`** under a CGE label, add a stable ID, fix the borough and drop the empty column. It is the only women's-services directory on Open Data, and it is still downloaded.
2. **Document the content API** CGE already runs, and add structured fields (law number and year, task force role, report type) to the page objects.
3. **Publish the street harassment survey** as a table of findings (and, if privacy allows, a de-identified response file).
4. **Link and cite `423i-ukqr`** from CGE's economic justice pages, and push OTI past data year 2022.
5. **Stand up the Local Law 173 pay data intake** with the same shape as the City's Local Law 18 table, so public and private pay data can be compared.
