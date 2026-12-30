# olr — Low-Hanging Fruit Assessment

Domain in the [NYC Exploration](../README.md) project. An outside-in [low-hanging-fruit assessment](https://apievangelist.com/2016/04/13/formalizing-my-approach-to-identifying-the-low-hanging-api-fruit/) of the **NYC Office of Labor Relations (OLR)**. Its About page says OLR represents the Mayor in all labor relations with the unions representing City employees (Executive Order 38 of 1967, amended by EO 13 of 1990), represents the Mayor before the Office of Collective Bargaining, and administers the Health Benefits Program, Management Benefits Fund, Employee Assistance Program, Medicare Part B reimbursement and pre-tax programs including the Deferred Compensation Plan and NYCE IRA. The assessment runs the full design-first method: assessment → tech/vendor inventory → APIs-observed → Open Data crosswalk → JSON Schemas → OpenAPI → MCP artifact → bindings.

**Privacy rule for this folder.** Nothing here binds, returns or quotes the name of an employee, grievant or arbitration party. Everything is union-, bargaining-unit-, title- or plan-level. The OLR Bulletin (arbitration summaries) is listed as fruit but not modelled.

## Files

- [low-hanging-fruit.md](low-hanging-fruit.md) / [fruit.json](fruit.json): the fruit index. Agreements, prevailing-rate determinations, represented titles, health plans, personnel orders, DCP finances and fees, FSA and health enrollment.
- [tech-stack.md](tech-stack.md): technology & vendor inventory. **nyc.gov Livesite** (Akamai, nginx, Dynatrace); **Voya** (DCP accounts); **TimeTap**; **LeapFile**; **TIAA** (VDC); **Mailchimp** (WorkWell).
- [apis-observed.md](apis-observed.md): **Socrata SODA** (1 OLR dataset + DCAS's title table), 173 static PDFs, vendor portals with no documented API found.
- [crosswalk.md](crosswalk.md): fruit ↔ APIs ↔ Open Data, including DCAS titles and OPA payroll.
- [opendata-olr.md](opendata-olr.md) / [opendata-olr.json](opendata-olr.json): OLR's one asset and the related DCAS / OPA assets.
- [schemas/](schemas/): one JSON Schema per object: `collective-bargaining-agreement` · `represented-title` · `health-plan` · `personnel-order` · `dcp-plan-finance` · `dcp-fee` · `fsa-enrollment` · `health-benefits-change` (+ shared `_common`).
- [openapi/olr.yaml](openapi/olr.yaml): OpenAPI 3.1 contract `$ref`ing each object (9 paths / 9 operations).
- [mcp/olr-mcp.json](mcp/olr-mcp.json): design-first MCP server definition (9 agent tools; an artifact, not a deployment).
- [bindings.json](bindings.json): each operation bound to its Open Data source (2 bound, 5 no-source, 2 write).

## What was found

1. **The contracts are PDFs with no index.** Recent Agreements lists **47** "2021-2026 Agreements" and **47** "2021-2026 Prevailing Rate Consent Determinations", plus the 2001-2021 Citywide Agreement, as **98** PDF links. All 98 returned 200 on HEAD. There is no agreement ID, no table and no dataset; term years appear only in link text, and file names are inconsistent (`cir-executed-contract-2021-2017.pdf` is listed as "CIR Executed Contract, 2021-2027").
2. **Terms are running out on paper.** By the end year in the link text, bargaining-unit agreements end in 2025 (1, the PBA MOU 2017-2025), 2026 (14), 2027 (24) and 2028 (8). Prevailing-rate entries end in 2025 (7), 2026 (29), 2027 (8), 2028 (2) and 2029 (1). The Labor page says the 2021-2026 round is "over 98% settled (subject to numerous union ratifications)".
3. **Other labor pages stopped years ago.** Mayoral Personnel Orders lists only 2015 items (11 PDFs). The OLR Bulletin's latest issue is October 2017. Collective Bargaining Updates' latest is "Winter 2016". The forms page offers the "2014-2016 State of the Agency" report.
4. **OLR owns one Open Data table, and it is stale.** `w65z-zif5`, DCP Summary of Administrative Revenues and Expenses: **40** rows (2014-2023 × 457, 401(k), 401(a), NYCE IRA), rows updated **2025-04-30** (609 days before 2026-12-30), stated "Annually", with no 2024 row. Revenues across plans rose from $15,045k (2014) to $27,492k (2023); expenses from $14,660k to $22,286k. Expenses exceed revenues on 17 of 40 plan-years.
5. **The union-to-title map is DCAS's.** `nzjr-3966` (3,399 rows, updated 2026-12-02) is the only published table naming a title's union (171 `union_cd` values) and bargaining unit (44 `barg_unit` values). 1,773 rows are Non-Union; 1,626 are represented (131 union codes, 43 units). `title` is not unique (2,643 distinct), even though `../dcas/bindings.json` declares it as the id.
6. **Health plans: summaries, no rates.** 11 plan summary PDFs and 13 Medicare plan PDFs. No premium or rate table was found on the pages crawled. No Health Benefits Program dataset found on Open Data.
7. **Services run on vendors and PDFs.** DCP accounts at Voya, appointments on TimeTap, retiree health documents by LeapFile upload, the FSA enrollment change as a PDF form.

**The gap here is an index.** OLR posts every current contract, and they all resolve. What it does not publish is the list itself as data (union, instrument, term start and end, PDF URL) that would let anyone ask "which contracts expire this year?" or join a contract to the titles and payroll it governs.

**Reframe (vs. the earlier domains):** HPD = *expose*; MOFP = *complete*; CEC = *tabulate*; CWI = *revive*; OPA = *aggregate*. **OLR = index**: turn the Recent Agreements page into a table with stable IDs, and key it to DCAS's union codes.

## What the API adds

- **Bound reads (2):** represented titles (`nzjr-3966`, filtered to `barg_unit != 'N/U'`, list only) and DCP plan finances (`w65z-zif5`, list only).
- **Modelled, no source (5):** agreement list and item, health plans, personnel orders, DCP fees.
- **Writes (2):** `submitFsaEnrollment` (today a PDF form) and `submitHealthBenefitsChange` (today HR paperwork or LeapFile).

## Related domains in this project

- [`dcas/`](../dcas/): civil service titles (`nzjr-3966`), which carry union and bargaining unit.
- [`opa/`](../opa/): citywide payroll (`k397-673e`), which has no union column.
- [`omb/`](../omb/), [`mofp/`](../mofp/): labor reserve and budget context.
