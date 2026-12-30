# opa — Low-Hanging Fruit Assessment

Domain in the [NYC Exploration](../README.md) project. An outside-in [low-hanging-fruit assessment](https://apievangelist.com/2016/04/13/formalizing-my-approach-to-identifying-the-low-hanging-api-fruit/) of the **NYC Office of Payroll Administration (OPA)**, which signs its own pages **FISA-OPA**. OPA pays City employees, retirees and vendors, funds and reconciles payrolls, reports wages to tax authorities, administers the commuter benefits program and collects union dues (its About page). It publishes the City's most-viewed payroll table on NYC Open Data. The assessment runs the full design-first method: assessment → tech/vendor inventory → APIs-observed → Open Data crosswalk → JSON Schemas → OpenAPI → MCP artifact → bindings.

**Privacy rule for this folder.** Both OPA datasets are one row per employee and carry names. Nothing here binds, returns or quotes a name, a middle initial or an agency start date, and no route is keyed on a person.

## Files

- [low-hanging-fruit.md](low-hanging-fruit.md) / [fruit.json](fruit.json): the fruit index. Two Open Data tables, the aggregates OPA does not publish, calendars, forms, training, the Pay Rate Calculator, NYCAPS ESS, Pi and commuter benefits.
- [tech-stack.md](tech-stack.md): technology & vendor inventory. **nyc.gov Livesite** (Akamai, nginx, AWS ALB, Dynatrace); **Oracle PeopleSoft** (NYCAPS ESS); **Pi** (Java servlet); DOE payroll portal; **Edenred** commuter benefits.
- [apis-observed.md](apis-observed.md): **Socrata SODA** (2 OPA datasets) and three login portals with no documented API found.
- [crosswalk.md](crosswalk.md): fruit ↔ APIs ↔ Open Data, including DCAS's title table.
- [opendata-opa.md](opendata-opa.md) / [opendata-opa.json](opendata-opa.json): both OPA assets with row counts, freshness, nulls and columns, and related DCAS / Comptroller assets.
- [schemas/](schemas/): one JSON Schema per object: `payroll-record` · `agency-payroll-summary` · `title-pay-summary` · `auto-fringe-benefit` · `pay-calendar` · `opa-form` · `training-class` · `w2-duplicate-request` · `direct-deposit-enrollment` · `records-request` (+ shared `_common`, whose borough values follow nyc-commons).
- [openapi/opa.yaml](openapi/opa.yaml): OpenAPI 3.1 contract `$ref`ing each object (10 paths / 10 operations).
- [mcp/opa-mcp.json](mcp/opa-mcp.json): design-first MCP server definition (10 agent tools; an artifact, not a deployment).
- [bindings.json](bindings.json): each operation bound to its Open Data source (2 bound, 5 no-source, 3 write).

## What was found

1. **One very popular, person-level table.** `k397-673e`, Citywide Payroll Data (Fiscal Year): **7,337,410** rows, FY2014-FY2026, **1,095,378** views and 82,164 downloads, updated 2026-10-29. Each row is one employee in one fiscal year, with name, title, agency, borough, salary, hours, overtime and other pay.
2. **FY2026 has no agency names.** `agency_name` is blank on all **561,580** FY2026 rows. `payroll_number` is present on every one (158 distinct), so the agency is recoverable only by code.
3. **The agency code is missing for three earlier years.** `payroll_number` is blank on every FY2015-FY2017 row and 60,477 FY2014 rows (1,745,440 in all). No single column identifies the agency across all 13 years.
4. **No aggregates.** Everyone asking "how much overtime did the City pay?" scans named rows. Computed here with aggregate SoQL: FY2026 regular gross **$30,943,372,944.89**, overtime **$3,023,144,099.69**, other pay $2,498,011,634.64. FY2025 overtime: Police $1,087,616,024.57, Fire $568,017,988.31, Correction $363,358,738.68.
5. **Overtime hours break at FY2023.** The dataset's own note says a new method stops double-counting "companion code" hours from FY2023 on. Hours before and after are not comparable; dollars are.
6. **Auto fringe names sit in `first_name`.** `8k4x-9mp5` (29,573 rows, 2014-2025) puts the full name in `first_name` on every row; `last_name` is empty on all of them. It is labelled "Historical data" but got 2025 rows on 2026-04-17.
7. **Services are PeopleSoft and PDFs.** W-2s and direct deposit live in NYCAPS Employee Self-Service (an Oracle PeopleSoft sign-in). Direct deposit also has PDF form F240-009. Records requests need a notarized letter. 1 of 23 linked PDFs returns 404.

**The gap here is aggregation.** OPA already publishes the hard part, every paycheck total for 13 years. What it does not publish is the summary that most users want, so they download a named table to compute it. Publishing agency and title totals, with small cells suppressed, would answer the common questions without anyone touching a name.

**Reframe (vs. the earlier domains):** HPD = *expose*; MOFP = *complete*; CEC = *tabulate*; MOIA = *publish*; CWI = *revive*; HRO = *closeout*. **OPA = aggregate**: fix the FY2026 agency names, then publish the totals so the person-level table stops being the only door.

## What the API adds

- **Bound reads (2):** name-free pay records (`k397-673e`) and auto fringe benefits (`8k4x-9mp5`), list only.
- **Modelled, no source (5):** agency payroll totals, title pay distributions, pay calendar, forms, training classes.
- **Writes (3):** `requestW2Duplicate`, `submitDirectDepositEnrollment` (mirror ESS and PDFs) and `submitRecordsRequest` (net-new; today a notarized letter).

## Related domains in this project

- [`dcas/`](../dcas/): civil service titles (`nzjr-3966`, bound there) and the Civil List (`ye3c-m4ga`).
- [`comptroller.nyc.gov/`](../comptroller.nyc.gov/): Checkbook NYC, which also reports payroll spending.
- [`mofp/`](../mofp/), [`omb/`](../omb/): budget and headcount context.
