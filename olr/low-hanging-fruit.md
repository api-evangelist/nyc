# Low-Hanging Fruit Index — NYC Office of Labor Relations (OLR)

**Agency:** NYC Office of Labor Relations. It represents the Mayor in labor relations with the unions representing City employees and before the Office of Collective Bargaining, and administers the Health Benefits Program, Management Benefits Fund, Employee Assistance Program, Medicare Part B reimbursement, the Deferred Compensation Plan and NYCE IRA, flexible spending accounts and WorkWell (its About page and menus).
**Assessed:** 2026-12-30
**Method:** Outside-in crawl (browser UA, paced). I fetched `nyc.gov/site/olr` (home plus 20 linked subpages, all 200; 8 URLs I guessed returned 404, none of them linked). I HEAD-checked all 173 distinct PDF links on those pages (98 on Recent Agreements, 75 elsewhere): every one returned 200. I noted vendor services from links and headers only (not logged in, nothing submitted). I checked the Open Data label through the Socrata Discovery API agency facet and searched the catalog for labor relations, collective bargaining, union, bargaining unit, health benefits, deferred compensation, employee benefits and OLR. Counts are aggregate SoQL.

Companion artifacts: [tech-stack.md](tech-stack.md), [apis-observed.md](apis-observed.md), [crosswalk.md](crosswalk.md), [opendata-olr.md](opendata-olr.md).

## Headline findings

1. **One OLR dataset.** The agency facet lists "Office of Labor Relations (OLR)" with **1** asset: `w65z-zif5`, DCP Summary of Administrative Revenues and Expenses (40 rows, 2014-2023, rows updated 2025-04-30).
2. **94 current agreements, 98 PDFs, no index.** 47 bargaining-unit agreements and 47 prevailing-rate consent determinations for 2021-2026, plus the 2001-2021 Citywide Agreement. No catalog search returned any agreement dataset.
3. **Term years in link text only.** Bargaining-unit end years: 2025 (1), 2026 (14), 2027 (24), 2028 (8). Prevailing-rate end years: 2025 (7), 2026 (29), 2027 (8), 2028 (2), 2029 (1). Some file names disagree with their labels (`cir-executed-contract-2021-2017.pdf` for 2021-2027).
4. **Stopped pages.** Mayoral Personnel Orders: 2015 only. OLR Bulletin: latest October 2017. Collective Bargaining Updates: latest Winter 2016.
5. **Union-to-title data lives at DCAS.** `nzjr-3966`: 44 bargaining units, 171 union codes, 1,626 represented rows. `title` alone is not unique (2,643 distinct of 3,399).
6. **Health plans without rates.** 11 summary PDFs and 13 Medicare PDFs; no premium table found.
7. **DCP fees as prose.** $20.00 a quarter plus a 0.0375% annual asset fee (from 0.04%, effective 2026-01-01); loan $50 + $8.75 a quarter; SDBO $12.50 a quarter.
8. **Services.** DCP accounts at Voya, appointments on TimeTap, retiree uploads on LeapFile, FSA changes on a 2027 PDF form.

> **Reframe:** HPD = *expose*; MOFP = *complete*; CEC = *tabulate*; CWI = *revive*; OPA = *aggregate*. **OLR = index.** The contracts are all there. What is missing is the list as data, keyed to the union codes DCAS already publishes.

## The fruit

| # | Name | Entity | Where the data lives | Open Data twin |
|---|---|---|---|---|
| 1 | 2021-2026 agreements | `CollectiveBargainingAgreement` | 47 entries, PDFs | — |
| 2 | Prevailing rate determinations | `CollectiveBargainingAgreement` | 47 entries, PDFs | — |
| 3 | Archived agreements | `CollectiveBargainingAgreement` | PDFs by round | — |
| 4 | Titles by union / unit | `RepresentedTitle` | SODA (DCAS) | ✅ `nzjr-3966` (bound, represented rows) |
| 5 | Health plans | `HealthPlan` | 24 PDFs | — |
| 6 | Mayoral Personnel Orders | `MayoralPersonnelOrder` | 11 PDFs (2015) | — |
| 7 | DCP finances | `DcpPlanFinance` | SODA | 🟡 `w65z-zif5` (stale, ends 2023) |
| 8 | DCP fees | `DcpFee` | page prose | — |
| 9 | OLR Bulletin | — | 7 PDFs (to 2017) | — |
| 10 | FSA enrollment | **`FsaEnrollment`** | PDF form | ❌ write |
| 11 | Health plan change | **`HealthBenefitsChange`** | HR paperwork + LeapFile | ❌ write |
| 12 | DCP accounts | — | Voya portal | — |
| 13 | WorkWell events | — | HTML page | — |

## Prioritized fruit

1. **Publish the agreement index** as an Open Data table: union, DCAS `union_cd`/`barg_unit`, instrument type, term start and end dates, round, PDF URL, ratification status.
2. **Give each agreement a stable ID** and fix the file names that contradict their labels.
3. **Update `w65z-zif5`** with 2024 and 2025, as its "Annually" label promises.
4. **Publish health plan data:** plans, carriers, audiences and any premium contributions as a table.
5. **Refresh or retire** the Mayoral Personnel Orders, Bulletin and Bargaining Updates pages, which stop in 2015-2017.
6. **Put an API in front of FSA enrollment and health plan changes.**
