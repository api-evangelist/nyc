# Low-Hanging Fruit Index — OMB

**Agency:** New York City Mayor's Office of Management and Budget (OMB)
**Assessed:** 2026-12-18
**Method:** Outside-in crawl (browser UA). `nyc.gov/site/omb/index.page` is a Livesite stub that meta-refreshes to `www.nyc.gov/content/omb/pages/`, the NYC.gov Content API client-side shell. Pulled the nav tree (`apps.nyc.gov/content-api/v2/nav/omb`) and page JSON (`/content-api/v1/content/omb/<slug>`) for home, publications, FY 2026, the November 2026 Financial Plan, Budget Cycle, Budget FAQ, Send Message, Public Notices, Doing Business, Related Entities. Verified the Open Data label `Mayor's Office of Management & Budget (OMB)` via the Socrata Discovery API and pulled all **79** assets with columns.

Companion artifacts: [tech-stack.md](tech-stack.md), [apis-observed.md](apis-observed.md), [crosswalk.md](crosswalk.md), [opendata-omb.md](opendata-omb.md).

## Headline findings

1. **79 OMB datasets on NYC Open Data** — Expense Budget (`mwzb-yiwb`, 40,362 views), Capital Budget (`46m8-77gv`), Revenue Budget & Financial Plan (`ugzk-a6x4`), Expense Financial Plan per release (`sqmu-2ixd` Qtr1, `x5tk-fa54` Exec, `e4p3-6ecr` Adpt/Prel), headcount, debt, monthly FPS, Climate Budgeting, and the Register of Community Board Budget Requests (`vn4m-mk4t`).
2. **Publication-shaped, not resource-shaped.** 0/79 automated; 29 `Other`, 28 `Annually`, 6 `Monthly`. Budget condition and publication date are columns, so "the current plan for agency X" is a query you must know how to write.
3. **The narrative is PDF.** The November 2026 Financial Plan page links 8 PDFs + 5 XLSX; FY 2026 publications link 17 PDFs, 22 CSVs, 1 XLSX; the September 2026 Capital Commitment Plan is 4 PDF volumes.
4. **An API already backs the site** — the undocumented NYC.gov Content API — but it returns HTML blobs; `custom-contents/omb` returns 404, so there is no structured publications collection (unlike IBO).
5. **No write surface.** Only the reCAPTCHA "Email the Budget Director" form. Public Notices: "There are no public notices at this time."

> **Reframe:** the Comptroller reports what the City *spent*; IBO re-analyzes it (*formalize*). **OMB authors the plan — and ships it as PDFs plus snapshots → structure.** Turn each release into fiscal-year × condition × agency resources and give community boards a real request API.

## The fruit

| # | Name | Entity | Where the data lives | Open Data twin |
|---|---|---|---|---|
| 1 | Budget Publications (Prelim/Exec/Adopted/Nov) | `BudgetPublication` | Content API page + PDF/XLSX | ❌ no structured record |
| 2 | Expense Budget | `ExpenseBudgetLine` | SODA | ✅ `mwzb-yiwb` (+ `39g5-gbp3`, `gzfs-3h4m`, `f9xn-fiww`) |
| 3 | Expense Financial Plan (4-year) | `FinancialPlanLine` | SODA, one table per release | ✅ `sqmu-2ixd`, `x5tk-fa54`, `e4p3-6ecr`, `e64w-ctmw` |
| 4 | Revenue budget, forecast & actuals | `RevenueBudgetLine` | SODA + methodology PDF | ✅ `ugzk-a6x4`, `vf4p-p8ui`, `qbvv-9nzz`, `j3uq-sh95` |
| 5 | Capital Budget & Commitment Plan | `CapitalBudgetLine` | SODA + PDF volumes | ✅ `46m8-77gv`, `2cmn-uidm`, `4utb-pisg`, `b37a-3faw` |
| 6 | Register of CB Budget Requests | `CommunityBoardBudgetRequest` | SODA | ✅ `vn4m-mk4t` (BBL-keyed) |
| 7 | **Submit a Community Board Budget Request** | `CommunityBoardBudgetRequest` | not verified | ❌ **net-new (B2G)** |

Supporting (opendata sweep): monthly Financial Plan Statements (6 tables), headcount/staffing, debt & financing, NYC Climate Budgeting (12 tables), NYC economy/employment.

## APIs & vendors observed

- **Socrata SODA** — 79 OMB datasets.
- **NYC.gov Content API** (`apps.nyc.gov/content-api`) — undocumented JSON behind the site.
- **Static downloads** — `/assets/omb/downloads/{pdf,xlsx,csv}/`.
- **DORIS Government Publications Portal** (`a860-gpp.nyc.gov`) for historical reports; **OMB Investor Relations** (`nyc.gov/site/investorrelations`) for bonds.

## Next

Schemas ([schemas/](schemas/)), OpenAPI ([openapi/omb.yaml](openapi/omb.yaml)) and MCP ([mcp/omb-mcp.json](mcp/omb-mcp.json)) — done. Tools: `find_budget_publications`, `get_budget_publication`, `query_expense_budget`, `query_financial_plan`, `query_revenue`, `query_capital_budget`, `find_community_board_budget_requests`, `get_community_board_budget_request`, `list_my_community_board_budget_requests`, `submit_community_board_budget_request`.
