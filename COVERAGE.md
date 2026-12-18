# Coverage check — December 2026

Are all of New York City's agencies covered? Checked 2026-12-18 against two lists: the **budget** (Expense Financial Plan Qtr1, `sqmu-2ixd`, published 2026-11-12 — 90 budget codes, about 75 of them agencies once debt, reserves and adjustment lines are dropped) and the **Open Data catalog** (every `Dataset-Information_Agency` publisher). The project assesses **70** domains.

**Result:** the operating agencies are covered. The gaps are (1) one new agency, (2) Probation, (3) the Mayor's offices that live inside budget code 002 "Mayoralty" but publish heavily to Open Data, and (4) a set of small oversight and back-office bodies.

## Tier 1 — ✅ assessed 2026-12-18 (now 79 domains)
All nine below now have full domain folders: `ocs` (converge) · `dop` (refresh) · `omb` (structure) · `mocs` (unbundle) · `mocej` (curate) · `ops` (measure) · `nycopportunity` (open) · `endgbv` (reconcile) · `communityboards` (federate). Stale counts in this table were **datasets only**; the assessments count every asset type (maps, files, links), so they report higher: MOCS 45/47, MOCEJ 41/46, NYC Opportunity 31/33.

| Agency | Why | Evidence |
|---|---|---|
| **Office of Community Safety (OCS)** | New in 2026 (executive order, March; commissioner May). Budget code 058. Centralizes non-police public safety: mental-health response, violence prevention; the context for the 311 encampment re-routing. | nyc.gov/communitysafety; 0 Open Data assets |
| **Department of Probation (DOP)** | Budget 781; 18 Open Data datasets, 14 updated since July — more active than many assessed agencies. | OD agency `Department of Probation (DOP)` |
| **Mayor's Office of Management & Budget (OMB)** | 79 Open Data assets — the city's budget. Every other agency's money flows through it. | OD `OMB` |
| **Mayor's Office of Contract Services (MOCS)** | 47 assets; PASSPort procurement — the vendor/contract layer behind TECHNOLOGY.md. | OD `MOCS` |
| **Mayor's Office of Climate & Environmental Justice (MOCEJ)** | 46 assets (25 stale >1y); Local Law 97 building emissions. | OD `MOCEJ` |
| **Mayor's Office of Operations (OPS)** | 43 assets; Mayor's Management Report, performance indicators — the city measuring itself. | OD `OPS` |
| **NYC Opportunity** | 33 assets (30 stale); poverty measure, benefits eligibility. | OD |
| **Mayor's Office to End Domestic & Gender-Based Violence (ENDGBV)** | 29 assets; published 2 new datasets in Nov 2026. | OD |
| **Community Boards (59)** | Budget 499; the most local layer of government, already listed in domains.md but never assessed. | domains.md |

## Tier 2 — smaller offices with an Open Data or service footprint
Mayor's Office of Immigrant Affairs (MOIA) · Civic Engagement Commission (CEC) · NYC Service · Mayor's Office of Food Policy · Office of Special Enforcement (OSE) · Office of Citywide Event Coordination & Management (CECM — the permit feed behind the Central Park work) · Office of Labor Relations (OLR) · Office of Payroll Administration (OPA) · Board of Correction (BOC) · Office of Administrative Tax Appeals (OATA) · Office of Racial Equity + Commission on Racial Equity · Special Narcotics Prosecutor · Commission to Combat Police Corruption (CCPC) · Mayor's Office of Environmental Coordination (MOEC) · Mayor's Office of Ethnic & Community Media (MOECM).

## Tier 3 — back-office / record only (inventory, no full assessment)
Office of the Actuary · Financial Information Services Agency (FISA) · Equal Employment Practices Commission · Civil Service Commission · Districting Commission · Office of Collective Bargaining · the five Public Administrators.

## Outside city government (noted, not assessed)
MTA (state authority; 5 datasets on the city portal) · NYC & Company · Trust for Governors Island · Brooklyn Navy Yard · NYC Water Board / Municipal Water Finance Authority.

## Note on naming
The budget still says "D.O.I.T.T." (858) for what is now OTI, and "Department of Social Services" (069) for HRA/DHS's parent. The project's `hra` folder covers DSS.
