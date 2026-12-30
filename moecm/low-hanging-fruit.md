# Low-Hanging Fruit Index — Mayor's Office of Ethnic and Community Media (MOECM)

**Agency:** Mayor's Office of Ethnic and Community Media (MOECM; the FY2025 report calls it the "Mayor's Office of Ethnic and Community Media and Citywide Marketing"). Created by Local Law 83 of 2021 (NYC Charter §§ 3301-3303), operating since January 1, 2022. It oversees the goal that each mayoral agency seek to direct at least 50% of its advertising to ethnic and community media (ECM), maintains the Citywide Marketing Directory, grants waivers, runs agency training and publishes the annual advertising spend report. Its predecessor rule was Executive Order 47 of 2019 (print and digital only, from FY2020).
**Assessed:** 2026-12-29
**Method:** Outside-in crawl (browser UA, paced ~1 request/second). I walked `nyc.gov/site/ethnicmedia/` breadth-first from the home page: 12 URLs attempted, all 12 returned 200. The pages link 17 PDFs under `/assets/ethnicmedia/downloads/pdf/`; I downloaded 12 (6 annual reports, 5 dashboards, 1 waiver table) and parsed them with `pdftotext`. I read the directory page's filter script and the CSV it loads, one Wayback snapshot (2025-03-11) of the directory guidelines page, the application link (GET only) and the document checklist PDF. I verified the Open Data label `Mayor's Office of Ethnic and Community Media (MOECM)` via the Socrata Discovery API (3 assets) and searched the catalog for related feeds. Nothing was submitted, no login was attempted and no account was created.

Companion artifacts: [tech-stack.md](tech-stack.md), [apis-observed.md](apis-observed.md), [crosswalk.md](crosswalk.md), [opendata-moecm.md](opendata-moecm.md).

## Headline findings

1. **The spend is on Open Data and reconciles with MOECM's own tables.** The Discovery API returns exactly **3** MOECM assets. `n56u-3hzv` Local Law 83 City Agency Advertising Spend has **23,680** placements (FY2023 10,793; FY2024 7,293; FY2025 5,594), updated **2025-12-31**. `gc4z-q69i` Citywide Marketing Directory has **293** outlets, updated **2025-09-30**. `9tn4-3mgm` holds FY2020-2022 per-agency totals (142 rows, 2023-02-17). `n56u-3hzv` sums to $70,398,276 / $28,809,453 / $31,700,064 for FY2023/24/25; the dashboards say $70,398,086 / $28,810,280 / $31,700,859.
2. **It leaves out the one field the law is about.** No column says whether a placement went to an ECM outlet. A name join from `media_outlet_name_standardized_` to today's directory covers **31.4%** of FY2025 in-scope spend (FY2024 23.4%, FY2023 14.0%), against MOECM's published 57% / 51% / 40%. So the split is not recoverable, and per-agency compliance exists only in PDFs.
3. **What the published figures say.** Citywide ECM share of in-scope spend: **40% → 51% → 57%** (FY2023 → FY2025). Agencies at or above 50% of in-scope spend: **21 of 38** (FY2023, recomputed), **13 of 32** (FY2024), **19 of 29** (FY2025). In FY2025 the ten below 50% were DOC (22%), ACS (24%), DEP (28%), MOME (29%), NYPD (36%), DVS (38%), DPR (38% by its figures, printed 43%), HPD (42%), Law (45%) and H+H (0% of $7,700). These are self-reported, waived spend is excluded, and in FY2025 waived spend was $416,302 of $32,117,161.
4. **The FY2023 dashboard misprints 23 agencies.** Its compliance column reads **62%** from Democracy NYC down to ENDGBV. The same rows' ECM ÷ in-scope give 59% (Democracy NYC) down to 0% (DEP, MOCS). DOI and ENDGBV have no in-scope spend and still show 62%. The FY2023 report's "56% of City agencies met" does not match either the printed column (all 38 at 62% or above) or the recomputed 21 of 38.
5. **The gate is closed and the waivers are unexplained.** The directory application "will re-open in the 2027 Spring". It last ran on an IRM EventRegistration form (`a002-irm.nyc.gov`, now "Registration Closed") that required every document up front with no save, plus mailed print copies. Waivers for FY2023-FY2025 are posted as name lists, although LL83 § 3303 says a granted waiver "shall be posted ... together with the explanation".

> **Reframe:** HPD = *expose* a private owned API; OSE = *expose* the verification; MOIA = *publish* what it keeps as files; MOFP = *complete* what it publishes. **MOECM = flag what it publishes.** The placements are already public, line by line. Adding one ECM column (outlet-in-directory at time of placement) would turn the PDF dashboards, the citywide percentage and every agency's compliance into a query, and would have caught the FY2023 misprint.

## The fruit

| # | Name | Entity | Where the data lives | Open Data twin |
|---|---|---|---|---|
| 1 | LL83 City Agency Advertising Spend | `AdPlacement` | SODA | ✅ `n56u-3hzv` (no ECM flag) |
| 2 | Citywide Marketing Directory | `DirectoryOutlet` | SODA | ✅ `gc4z-q69i` |
| 3 | LL83 FY2020-2022 Historical ECM Agency Ad Spend | `AgencyEcmCompliance` | SODA | 🟡 `9tn4-3mgm` (no FY2022 share) |
| 4 | Directory search page | `DirectoryOutlet` | static CSV + PapaParse | ✅ `gc4z-q69i` (3 names differ) |
| 5 | Directory application | `DirectoryApplication` | IRM EventRegistration (closed) | ❌ **net-new write** |
| 6 | Directory document checklist | `DirectoryApplication` | PDF (3 pages) | — |
| 7 | FY2025 Annual Advertising Spend Report | `AgencyAdSpendSummary` | PDF (25 pages) | 🟡 spend only |
| 8 | FY2024 Annual Advertising Spend Report | `AgencyAdSpendSummary` | PDF (20 pages) | 🟡 spend only |
| 9 | FY2023 Annual Advertising Spend Report | `AgencyAdSpendSummary` | PDF (18 pages) | 🟡 spend only |
| 10 | FY2022 Annual Report | `AgencyEcmCompliance` | PDF (17 pages) | 🟡 `9tn4-3mgm` |
| 11 | FY2020 / FY2021 EO47 Compliance Reports | `AgencyEcmCompliance` | PDF (6 + 17 pages) | 🟡 `9tn4-3mgm` |
| 12 | FY2025 per-agency dashboard | `AgencyAdSpendSummary` | PDF table | ❌ gap (ECM split) |
| 13 | FY2024 per-agency dashboard | `AgencyAdSpendSummary` | PDF table | ❌ gap |
| 14 | FY2023 per-agency annual dashboard | `AgencyAdSpendSummary` | PDF table (misprinted) | ❌ gap |
| 15 | Quarterly preliminary dashboards (6) | `AgencyAdSpendSummary` | PDF tables | ❌ gap (1 opened) |
| 16 | FY2022 annual dashboard | `AgencyEcmCompliance` | PDF table | 🟡 combined totals only |
| 17 | Waived City Agencies | `AdSpendWaiver` | HTML lists | ❌ gap |
| 18 | FY2022 Waived Agencies table | `AdSpendWaiver` | PDF | ❌ gap |
| 19 | Quarterly agency/vendor reporting | `AdPlacementReport` | not public | ❌ **net-new write** |
| 20 | Contact form | — | nyc-mailform | — |
| 21 | Latin Media Organizations (LMEC) | `LatinMediaOrganization` | SODA | ✅ `9z9b-6hvk` (frozen 2017) |
| 22 | LL83 / EO47 pages | — | HTML → Legistar, MOME PDF | — |
| 23 | Submit a directory application | `DirectoryApplication` | — | **net-new** |
| 24 | Submit a quarterly ad placement report | `AdPlacementReport` | — | **net-new** |

## Notes on the fruit

- **`n56u-3hzv` is good data with three seams.** (a) Agencies appear under 50 spellings, several of them the same agency across years (`NYC Public Schools`/`NYCPS`, `DFTA`/`NYC Aging`, `OEM`/`NYCEM`, `LD`/`NYC LAW`, `NYCS`/`NYC Service`). (b) The media-type vocabulary changes in FY2025: FY2023-24 use `Digital` and `Other`; FY2025 splits them into `Digital Publications`, `Search`, `Social Media`, `Programmatic`, `Out of Home`, `Digital Out of Home`, `Job Posting`, `Sports` and `Promotional`. FY2023 `Print+Digital+Radio+TV` equals the dashboard's in-scope total ($42,802,766 vs $42,802,512) and FY2025 `Print+Digital Publications+Radio+TV` does too ($13,654,436 vs $13,654,356). FY2024 `Digital` mixes in- and out-of-scope (data $16,343,111 vs dashboard $14,200,060). (c) Dates are M/D/YYYY text; 2,223 start dates are blank and some cells list several dates.
- **Campaign purpose** has 138 distinct values: ten standard categories plus free text and misspellings ("Recruitmant" 163, "Awarness" 68).
- **Placement vendors.** 118 distinct vendor names across three years, 44 in FY2025. The FY2025 report says the Citywide Ad Placement Master Agreements run with "a rotating roster of six contracted media placement vendors" (with DCAS, OMB and MOCS) but does not name them.
- **The directory** lists 293 outlets: by media type 79 digital, 70 print, 61 TV, 30 radio and 53 multi-media; 42 languages (English on 208, Spanish on 57, Traditional Bengali on 16); general communities led by Hyper Local (73), Latino (50) and South Asian (41). The site page says it is updated "once a year"; the FY2025 report says "on a quarterly basis"; the dataset rows are dated 2025-04-01 (289), 2025-07-01 (1) and 2025-10-01 (3).
- **The historical dataset changes meaning in FY2022.** For FY2020-21, `ecm_spend` (share) equals `ecm_spend_1 / total_ad_spend` exactly, so `total_ad_spend` behaves as in-scope spend despite its description. For FY2022 the share is null on all 46 rows, and `total_ad_spend` is all spend (sum $260,952,727, the FY2022 report's total). The FY2022 PDF dashboard splits EO47 (Q1-Q2) and LL83 (Q3-Q4) in-scope spend; Open Data keeps neither.
- **Waivers.** FY2025: 32 Full Agency waivers (including MOFP, MOIA, DSNY, DYCD, NYCHA, OTI) and 6 Legal Mandate waivers (DCP, DDC, DOF, DFTA, OMB, Mayor's Office). The page says full waivers go to agencies spending "$5,000 or less"; the FY2025 report says "less than $5,000". DCP and OMB appear both as Legal Mandate waivers and on the FY2025 dashboard at 100% (asterisked: "remaining spend after legal mandate waivers").
- **Site hygiene.** The home page carries a hidden `<xmp id='exceptionStackTrace'>There was an error - check the logs for details</xmp>` from a broken Livesite component. The FY2024 Q1 preliminary dashboard is served as `MOECM_FY23_Q1_PreliminarySpendbyCityAgencyDashboard.pdf`. The directory CSV has three names with encoding damage or a differing suffix. The staff page names a different executive director from the one who signed the FY2025 report (December 2025).
- **LMEC's Latin Media Organizations** (`9z9b-6hvk`, 91 rows) is the only other City list of ethnic media businesses. It is geocoded but frozen since 2017-09-16, filed under "Recreation", and mixes advertising agencies, production companies and publishers. It also carries contact-person names and phone numbers, which the binding does not expose.

## Net-new writes (only where a real manual process was observed)

| Write | Replaces | Evidence |
|---|---|---|
| `submitDirectoryApplication` → `DirectoryApplication` | IRM EventRegistration form + uploads per the 3-page checklist + physical copies mailed to 253 Broadway; status by email | Archived guidelines (2025-03-11), checklist PDF, live "Registration Closed" page, live "re-open in the 2027 Spring" notice |
| `submitAdPlacementReport` → `AdPlacementReport` | Quarterly self-reporting by agencies and placement vendors, including legal-mandate waiver requests | Reports: "self-reported by contracted media placement vendors and city agencies"; waiver page: "during the quarterly data collection process" |

No write is proposed for waivers as a separate resource (requests travel with the quarterly report), or for the contact form.
