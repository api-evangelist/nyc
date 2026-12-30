# hro — Low-Hanging Fruit Assessment

Domain in the [NYC Exploration](../README.md) project. An outside-in [low-hanging-fruit assessment](https://apievangelist.com/2016/04/13/formalizing-my-approach-to-identifying-the-low-hanging-api-fruit/) of the **NYC Mayor's Office of Housing Recovery Operations (HRO)** and the City's **CDBG-DR** disaster recovery grant reporting, which OMB runs at nyc.gov/site/cdbgdr. HRO was created by Executive Order 175 of 2012 (amended by Executive Order 459 of 2013) after Hurricane Sandy, ran Rapid Repairs and then Build It Back, and under Executive Order 87 of 2021 now coordinates housing recovery after any major disaster. It has not been merged into another agency: it runs the Back Home Unit and the Report Damage Portal today. The assessment runs the full design-first method: assessment → tech/vendor inventory → APIs-observed → Open Data crosswalk → JSON Schemas → OpenAPI → MCP artifact → bindings.

## Files

- [low-hanging-fruit.md](low-hanging-fruit.md) / [fruit.json](fruit.json): the fruit index. HRO's frozen Build It Back milestones, OMB's Sandy CDBG-DR tables, the CDBG-DR document array, Ida's PDFs, HRO's reports, the two Dynamics portals and the comment path.
- [tech-stack.md](tech-stack.md): technology & vendor inventory. **nyc.gov Livesite** (Akamai, nginx, Dynatrace, Webtrends, jQuery 1.9.1, Google Translate); **Microsoft Dynamics 365 / Power Pages** for Back Home and Report Damage; **HUD DRGR** (JasperReports) QPR exports; Word PDFs.
- [apis-observed.md](apis-observed.md): **Socrata SODA** (1 HRO dataset, 3 OMB, 1 SBS) and the undocumented **documents.js** array behind the Sandy document pages.
- [crosswalk.md](crosswalk.md): fruit ↔ APIs ↔ Open Data.
- [opendata-hro.md](opendata-hro.md) / [opendata-hro.json](opendata-hro.json): the HRO asset with row counts, freshness and columns, and the related datasets OMB, SBS, MOCEJ and NYCEM publish.
- [schemas/](schemas/): one JSON Schema per object: `build-it-back-milestone` · `cdbg-dr-program-allocation` · `cdbg-dr-reimbursement` · `sandy-agency-cost` · `sandy-inundation-area` · `cdbg-dr-document` · `ida-program-budget` · `hro-report` · `damage-report` · `back-home-intake` · `action-plan-comment` (+ shared `_common`, which `$ref`s nyc-commons for Borough and CouncilDistrict).
- [openapi/hro.yaml](openapi/hro.yaml): OpenAPI 3.1 contract `$ref`ing each object (11 paths / 11 operations).
- [mcp/hro-mcp.json](mcp/hro-mcp.json): design-first MCP server definition (11 agent tools; an artifact, not a deployment).
- [bindings.json](bindings.json): each read operation bound to its Open Data source (5 bound, 3 no-source, 3 write).

## What was found

1. **The program is finished; the grant is not.** HRO's 2026 10-Year Report says every Build It Back single-family homeowner has their keys: **8,319** served, 838 homes elevated, 492 rebuilt, 3,914 repaired, 247 acquired, **$135,177,755** reimbursed to 6,138 homeowners. The Sandy CDBG-DR grant (HUD B-13-MS-36-0001, **$4,213,876,000**) is still Active in the Q3 2026 QPR, with a contract end date of 09/29/2029. `nyc.gov/site/builditback` returns 404.
2. **HRO's one dataset froze in 2022.** The Discovery API lists **1** asset under HRO's label: `ru7m-mpyz`, Sandy Funding Tracker - Program Milestones, **408** rows by borough, neighborhood, ZIP and district, last updated **2022-10-14** (1,538 days before 2026-12-30). It is marked "Historical data", but its description still says "Monthly update of key program milestones". Its borough rows match the 10-Year Report to the dollar.
3. **OMB reports the money, and keeps it current.** `js7p-g9f6` (program categories, 210 rows) and `38pn-tyf4` (reimbursements, 274 rows) were updated 2026-10-13. As of the 2026-10-01 publication: **$4,161,506,235** spent and **$4,048,774,040.71** reimbursed. The two tables agree to the cent for that date but differ by $279,944 for 2026-04-01. Reimbursement figures pulled before September 2025 came from a different source, and the dataset itself warns they may be "substantially incorrect".
4. **The document registry is JavaScript.** The Sandy Action Plan amendment and QPR pages render from `documents.js`, an array of **87** records (56 QPR entries, 31 amendments) and 203 distinct file links. All 30 links in a random sample returned 200. QPRs are HUD DRGR exports.
5. **Ida has no dataset.** The City's **$310,817,000** Ida grant has 12 QPR PDFs and an Action Plan (Substantial Amendment 6 was open for comment until 2026-10-16). Neither OMB table covers it.

**The gap here is closeout.** The housing program ended and its table stopped, which is fine, but the table still calls itself monthly. The grant behind it runs to 2029, and a second grant (Ida) is being spent with no data at all. An agent asked "how much Sandy money has the City drawn down?" can answer from OMB. An agent asked the same about Ida, or for the list of Action Plan amendments, has to read PDFs or a JavaScript file.

**Reframe (vs. the earlier domains):** HPD = *expose*; MOFP = *complete*; CEC = *tabulate*; MOIA = *publish*; CWI = *revive*. **HRO = closeout**: mark Build It Back's data final and say so, keep the grant reporting going to 2029, and give Ida the same tables Sandy has.

## What the API adds

- **Bound reads (5):** Build It Back milestones by geography (`ru7m-mpyz`), Sandy CDBG-DR program allocations (`js7p-g9f6`) and quarterly reimbursements (`38pn-tyf4`), Sandy costs by agency (`h5f7-3btz`), and the Sandy inundation zone (`5xsi-dfpx`, SBS).
- **Modelled, no source (3):** CDBG-DR documents (Action Plan amendments and QPRs), Ida program budgets, HRO reports.
- **Writes (3):** `submitDamageReport` and `submitBackHomeIntake`, which mirror the two Dynamics portals, and `submitActionPlanComment` (net-new; today it is an email box).
