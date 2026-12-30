# moecm — Low-Hanging Fruit Assessment

Domain in the [NYC Exploration](../README.md) project. An outside-in [low-hanging-fruit assessment](https://apievangelist.com/2016/04/13/formalizing-my-approach-to-identifying-the-low-hanging-api-fruit/) of the **Mayor's Office of Ethnic and Community Media (MOECM)**, the office created by Local Law 83 of 2021. It oversees the goal that each mayoral agency "shall seek to direct at least fifty percent of its total spending on advertising" to ethnic and community media (ECM) outlets, keeps the Citywide Marketing Directory of qualifying outlets, grants waivers and publishes an annual advertising spend report. It is taken through the full design-first method: assessment → tech/vendor inventory → APIs-observed → Open Data crosswalk → JSON Schemas → OpenAPI → MCP artifact → bindings.

## Files

- [low-hanging-fruit.md](low-hanging-fruit.md) / [fruit.json](fruit.json): the fruit index. MOECM's three Open Data datasets, the directory search and its CSV, the closed directory application and its checklist, six annual reports, eleven per-agency dashboards, the waiver lists, LMEC's Latin Media Organizations, and the two net-new writes.
- [tech-stack.md](tech-stack.md): technology & vendor inventory. NYC.gov **Livesite** behind Akamai/Dynatrace/AWS ALB/Webtrends; a **jQuery + PapaParse** directory filter over a static CSV; the directory application on the City's **IRM EventRegistration** system (ASP.NET, IIS 10); **nyc-mailform** with reCAPTCHA; InDesign reports and "Microsoft: Print To PDF" dashboards.
- [apis-observed.md](apis-observed.md): **Socrata SODA** with three datasets, the public directory **CSV**, and two forms.
- [crosswalk.md](crosswalk.md): fruit ↔ APIs ↔ Open Data (3 MOECM datasets, plus LMEC's `9z9b-6hvk`).
- [opendata-moecm.md](opendata-moecm.md) / [opendata-moecm.json](opendata-moecm.json): the three MOECM Open Data assets with row counts, freshness and column schemas, the LL83 compliance test, and the related LMEC dataset.
- [schemas/](schemas/): individual JSON Schema per object: `ad-placement` · `agency-ecm-compliance` · `agency-ad-spend-summary` · `ad-spend-waiver` · `directory-outlet` · `latin-media-organization` · `directory-application` · `ad-placement-report` (+ shared `_common`, which `$ref`s nyc-commons for Borough, Coordinates, Address, BBL and BIN).
- [openapi/moecm.yaml](openapi/moecm.yaml): OpenAPI 3.1 contract `$ref`ing each object (9 paths / 9 operations).
- [mcp/moecm-mcp.json](mcp/moecm-mcp.json): design-first MCP server definition (9 agent tools; artifact, not a deployment).
- [bindings.json](bindings.json): each read operation bound to its Open Data source (3 bound, 2 partial, 2 no-source, 2 write).

## What was found

MOECM **publishes** the spend. What it does not publish is the **flag** that decides compliance:

1. **The spend is on Open Data, and it reconciles.** There are **3** MOECM assets. `n56u-3hzv` (Local Law 83 City Agency Advertising Spend: 23,680 placements, FY2023-FY2025) was updated **2025-12-31**. `gc4z-q69i` (Citywide Marketing Directory: 293 outlets) was updated **2025-09-30**. `9tn4-3mgm` (FY2020-2022 historical, 142 rows) was updated 2023-02-17. Per fiscal year, `n56u-3hzv` sums to within **$795** of MOECM's own dashboard totals (FY2025: $31,700,064 vs $31,700,859). For the 12 agencies checked (DOHMH, DOT, NYCPS, DSS, DOC, FDNY, NYPD, ACS, DFTA, Law, DPR, H+H), its FY2025 in-scope and total spend match the dashboard to within $20.
2. **The one field LL83 turns on is missing.** No column says whether an outlet counted as ECM. Joining the standardized outlet names to today's directory covers only **31.4%** of FY2025 in-scope spend, against MOECM's published **57%**. The ECM/general split, and so every agency's compliance figure, exists only in PDF dashboards.
3. **What the published figures say about the 50% goal.** By MOECM's own numbers, the citywide share of in-scope spend going to ECM was **40%** (FY2023), **51%** (FY2024) and **57%** (FY2025). Agencies at or above 50%: **21 of 38** (FY2023, recomputed from the dashboard's own rows), **13 of 32** (FY2024) and **19 of 29** (FY2025; the report says the same). Under EO47's print-and-digital scope, Open Data shows **34 of 40** (FY2020) and **33 of 38** (FY2021) agencies at or above 0.5; MOECM's FY2020 and FY2021 reports say 35 of 40 and 30 of 33. FY2022 cannot be tested from Open Data. All of this is self-reported, and waived spend is excluded.
4. **One published table is wrong.** The FY2023 annual dashboard prints **62%** compliance for the last **23** agencies in its list. Their own ECM and in-scope figures give 0% to 59%, and four of them (DEP and MOCS with $0 ECM, DOI and ENDGBV with no in-scope spend) cannot be 62% at all. The FY2025 dashboard prints 43% for Parks, where its figures give 37.9%.
5. **The directory is closed, and the waivers are names only.** The application "is under review and will re-open in the 2027 Spring". It last ran on an IRM EventRegistration form (now "Registration Closed") with a 3-page document checklist and physical copies mailed to 253 Broadway. LL83 says granted waivers must be posted "together with the explanation"; FY2023-FY2025 are posted as name lists, and only FY2022 has a table with amounts and justifications.

**The gap here is one column, not freshness.** An agent asked "how much did the City spend on advertising in FY2025, and with whom?" can answer from Open Data to the dollar. "Did the Department of Correction meet Local Law 83?" (FY2025: 22%, by MOECM's dashboard) has no machine-readable answer, and for FY2023 the PDF answer is wrong.

**Reframe (vs. the earlier domains):**

| | HPD | OSE | MOIA | MOFP | **MOECM** |
|---|---|---|---|---|---|
| Platform | Angular SPA over a private owned REST API | Livesite + Salesforce portal | Livesite with CSV-fed JS widgets | Livesite; four BI tools; ArcGIS food-help app | **Livesite with a CSV-fed directory filter; IRM event-registration form; PDF dashboards** |
| Core problem | owned API, not published | registry open, verification partner-only | current data kept as files, Open Data frozen | Open Data current but missing spend/origin | **spend on Open Data to the dollar, but no ECM flag; compliance only in PDFs, one misprinted** |
| Modernization verb | **expose** | **expose** | **publish** | **complete** | **flag** |

## Reverse-engineered entities

`AdPlacement` · `AgencyEcmCompliance` · `AgencyAdSpendSummary` · `AdSpendWaiver` · `DirectoryOutlet` · `LatinMediaOrganization` (LMEC) · `DirectoryApplication` (net-new write) · `AdPlacementReport` (net-new write). MOECM's own data has no addresses, BBL or BIN. Agencies join by acronym (normalized in the bindings: 50 raw spellings), outlets by name (which does not join today).

Adjacent domains: the Citywide Ad Placement Master Agreements run with DCAS, OMB and MOCS ([../dcas/](../dcas/), [../omb/](../omb/), [../mocs/](../mocs/)); EO47 is hosted on MOME's site ([../mome/](../mome/)); language access ties to MOIA ([../moia/](../moia/)); every advertising agency in the spend data has its own domain here (for example [../dohmh/](../dohmh/), [../dot/](../dot/), [../doc/](../doc/)).

## Bindings and how they were checked

`bindings.json` binds 5 read operations to Open Data. Every column named in `id`, `fields` and `filters` was checked against `https://data.cityofnewyork.us/api/views/<id>.json`, using `scripts/verify-bindings.py`'s own `cols_named()` (0 unknown columns). Then **every row** of each source (23,680 + 142 + 293 + 293 + 91) was loaded into DuckDB, projected through the binding with the query Lambda's own `Source.value()` and `clean()` (handler imported with bytecode writing off; no shared files written), and validated against the object schema with `jsonschema` (nyc-commons `$ref`s resolved locally): **0 invalid rows** and 0 nulls in any required field. Agency spellings, media types, campaign purposes, directory communities and LMEC boroughs map to enums with `$column`/`$map`/`$default: null`. Multi-valued directory fields are `$split` into arrays. Spend is cast from text with `$` and `,` stripped. Dates are parsed only when the cell is a single M/D/YYYY date. The LMEC address is an object built with `$expr`. The one item route (`getDirectoryOutlet`) keys on `outlet`, unique in 293 of 293 rows. The spend data has no row key, so it has no item route.

## Method & caveats

This was an outside-in crawl (browser UA, about 1 request/second): 12 MOECM pages (all 200), 12 of the 17 linked PDFs, the directory filter script and CSV, one Wayback snapshot of the directory guidelines, a GET of the application link, the checklist PDF, and about 25 Socrata API calls. **No form was submitted, no login was attempted, no account was created.**

Could not verify:
- **How the ECM split is computed for a given placement.** MOECM's reports say only directory outlets count. Which directory edition applies to which quarter is not published, and outlet names in `n56u-3hzv` do not join to `gc4z-q69i`.
- **How agencies and placement vendors report.** The reports say "self-reported"; the waiver page names a "quarterly data collection process". No template, portal or form is public.
- **The directory application's actual fields.** The form is closed; `directory-application` follows the archived guidelines and the checklist.
- **Why the FY2023 report says 56% of agencies met the goal**, when the FY2023 dashboard's own rows give 21 of 38 (55%) or 21 of 40 (53%) with the two no-in-scope agencies.
- **Why the FY2020/FY2021 counts differ** between the reports (35/40, 30/33) and Open Data (34/40, 33/38). Eligibility rules for those years were not reconciled.
- **The FY2022 total.** The FY2022 report says $260,952,726 (Open Data sums to $260,952,727); the FY2025 report says FY2022 spend "exceeded $270 million".
- **Whether FY2026 data is due.** `n56u-3hzv` ends at FY2025 and says "Annually"; no publication date for FY2026 was found.
- **The five quarterly preliminary dashboards** not opened (FY2023 Q1-Q3, FY2024 Q2-Q3), and the per-agency table in the FY2025 report, which is an image.
- **The overlap between LMEC's 91 businesses and the directory** was not checked.

The Open Data label was verified via the Socrata Discovery API (`attribution` and the `Dataset-Information_Agency` facet = "Mayor's Office of Ethnic and Community Media (MOECM)" → 3 assets). Row counts and distributions come from full SODA pulls, and columns from `/api/views/<id>.json`. Dashboard and report figures come from `pdftotext` of the downloaded PDFs.
