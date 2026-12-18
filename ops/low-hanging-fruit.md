# Low-Hanging Fruit Index — OPS

**Agency:** New York City Mayor's Office of Operations (OPS)
**Assessed:** 2026-12-18
**Method:** see [fruit.json](fruit.json) `method`. Companion artifacts: [tech-stack.md](tech-stack.md), [apis-observed.md](apis-observed.md), [crosswalk.md](crosswalk.md), [opendata-ops.md](opendata-ops.md).

## Headline findings

1. **The City's self-measurement is open.** `rbed-zzin` — 836,746 rows, 6,426 indicators, 56 agency codes, FY2016–2027, last updated 2026-11-16.
2. **It is the cross-agency spine.** 46 of 56 codes resolve to agencies already in this project; NYPD alone has 137,196 indicator rows, DSNY 93,289.
3. **Delivery is documents.** 230 MMR PDFs; DMMR is a Gatsby static site (Strapi data in page-data JSON); no OPS API.
4. **Half the corpus is frozen.** 20 of 43 assets are "Historical data"; services/goals exist only as FY2017–FY2021 snapshots.
5. **Feedback isn't data.** The NYC Customer Service Survey is an ASP.NET event-registration form — the net-new write.

> **Reframe:** OER had open data and a trapped workflow → *expose*. **OPS has open data about every other agency, delivered as reports → *measure*:** turn the MMR into a resource API keyed by agency, so every agency API in this project can answer "and how well is it doing?"

## Fruit

| # | Name | Type | Entity | Machine-readable | Open Data |
|--:|---|---|---|---|---|
| 1 | MMR Agency Performance Indicators | data table | PerformanceIndicator | SODA | `rbed-zzin` |
| 2 | Mayor's Management Report (PDF chapters) | report | PerformanceIndicator | ❌ PDF | `rbed-zzin` (values only) |
| 3 | Dynamic MMR (dmmr.nyc.gov) | interactive site | PerformanceIndicator | partial (page-data JSON) | `rbed-zzin` |
| 4 | MMR Services and Goals | data table | AgencyServiceGoal | historical only | 8 snapshots FY17–21 |
| 5 | MMR Agency Resources / Spending & Budget | data table | AgencyResource | SODA | `4qmi-txnk`, `nvzu-6t9y`, `2jrp-puwz`, `w4ne-9ea9` |
| 6 | Capital Projects Dashboard | data + Power BI | CapitalProject | SODA | `fb86-vt7u` + 4 |
| 7 | CORE walk-in center inspections | data table | FacilityInspection | SODA | `xrwg-eczf` |
| 8 | **NYC Customer Service Survey** | form (write) | **CustomerServiceFeedback** | ❌ | — (net-new) |
| 9 | Scorecard cleanliness ratings | data table | PerformanceIndicator | SODA | `rqhp-hivt` |
| 10 | 911 End-to-End | data table | PerformanceIndicator | SODA | `t7p9-n9dy`, `gpny-cuvw` |
| 11 | Public Restrooms | data + map | — | SODA | `i7jb-7jku`, `vzrx-zg6z` |
| 12 | Temporary Housing Assistance Usage | data table | PerformanceIndicator | SODA | `jiwc-ncpi`, `bdft-9t6c` |

## Unverified / caveats

- No standalone language-access or customer-service *report* page was found on the OPS pages crawled.
- Survey questions beyond the language picker were not enumerated.
