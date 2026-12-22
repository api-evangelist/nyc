# Check application or case status

*Common government process — Know · Read · status.* Part of the [NYC Programmable City](https://nyc.apievangelist.com/experience.html) experience layer.

**Look up the status of an application, permit, complaint, case, or request across agencies.**

## When to use

The resident wants to know where something stands. Identify the case by its id/owner and return its current status and history.

## What it orchestrates

This skill spans **32 agencies** and **33 designed operations**, **6** of them live. It resolves the right agency for the task, then calls that agency's REST operations on the live NYC API — anchoring any location on the [nyc-commons](https://nyc.apievangelist.com/commons.html) geography spine (`bbl`, `bin`, `borough` are the same keys across agencies).

## Call it

Every operation below answers live at `https://api.nyc.apievangelist.com`, read-only, from a weekly mirror of NYC Open Data, in the designed shape (`{data, meta, links}`; errors are RFC 9457 problem details). Get a free key at https://api.nyc.apievangelist.com/keys (GitHub sign-in; 1 call a second, 1,000 a day) and send it as `x-api-key`. `GET https://api.nyc.apievangelist.com/` lists the agencies and `GET https://api.nyc.apievangelist.com/<agency>` its routes, no key needed. Page with `limit` (up to 1,000) and follow `links.next`. A `partial` operation returns null for fields no public dataset holds; never fill them in.

```
curl -H "x-api-key: $NYC_API_KEY" "https://api.nyc.apievangelist.com<route>"
```

### Live operations (6)

| Agency | Route | Binding | Tested example |
|---|---|---|---|
| NYC Parks & Recreation | `GET /nycgovparks.org/capital-projects/{trackerId}` | bound | `https://api.nyc.apievangelist.com/nycgovparks.org/capital-projects/10438` |
| NYC311 | `GET /nyc311/requests/{serviceRequestId}` | bound | `https://api.nyc.apievangelist.com/nyc311/requests/40287734` |
| NYC Taxi & Limousine (TLC) | `GET /tlc/license-applications/{applicationId}` | bound | `https://api.nyc.apievangelist.com/tlc/license-applications/6160177` |
| NYC Community Boards | `GET /communityboards/budget-requests/{trackingCode}` | bound | `https://api.nyc.apievangelist.com/communityboards/budget-requests/101201901C` |
| NYC Environmental Remediation (OER) | `GET /moer/cleanup-projects/{oerProjectNumber}/status` | partial | `https://api.nyc.apievangelist.com/moer/cleanup-projects/15TMP0176M%2C15EH-A176M%2C15CVCP096M/status` |
| NYC Management & Budget (OMB) | `GET /omb/community-board-budget-requests/{trackingCode}` | bound | `https://api.nyc.apievangelist.com/omb/community-board-budget-requests/101201901C` |

### Not live

27 read operations have no public dataset behind them and do not answer.

## When the operations don't cover it: the raw datasets

Underneath the operations is the cache itself: every NYC Open Data dataset these agencies publish and every table they post outside Open Data with more than 10 rows (`fruit.<agency>.<table>`), synced weekly and served as stored. Use it when no operation above answers the question.

1. Find the dataset: `GET https://api.nyc.apievangelist.com/datasets?domain=<agency>&q=<words>` (no key needed). Add `kind=opendata` or `kind=fruit` to narrow it.
2. Read its shape before querying: `GET https://api.nyc.apievangelist.com/datasets/<id>/schema` (no key). Column names are the source's, not the designed ones; `title` holds the original label.
3. Read rows: `GET https://api.nyc.apievangelist.com/datasets/<id>?<column>=<exact value>&fields=a,b&order=-col&limit=25`. Filters are exact matches on stored values; fruit values are all text. On datasets over 10 million rows only the sorted column filters (a 400 names it); page those without filters otherwise. For places, `bbox=minLon,minLat,maxLon,maxLat` or `near=lat,lon&radius=<meters, up to 2000>` work on any dataset with a geometry or latitude/longitude column (nearest first, each row with `distance_m`).
4. Tell the person which dataset and which weekly snapshot (`meta.snapshot`) the answer came from, and link `meta.source`. A raw dataset is not a designed resource: say so when its columns are ambiguous, and never present a guess as the agency's record.

### Datasets by agency (1,299 Open Data · 607 fruit)

| Agency | Open Data | Fruit tables | Catalog |
|---|---|---|---|
| NYC Parks & Recreation | 158 | 25 | `https://api.nyc.apievangelist.com/datasets?domain=nycgovparks.org` |
| NYC Public Schools (DOE) | 566 | 379 | `https://api.nyc.apievangelist.com/datasets?domain=schools.nyc.gov` |
| NYC Board of Elections | 3 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=vote.nyc` |
| NYC311 | 15 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=nyc311` |
| NYC Buildings (DOB) | 45 | 25 | `https://api.nyc.apievangelist.com/datasets?domain=dob` |
| NYC Health (DOHMH) | 75 | 62 | `https://api.nyc.apievangelist.com/datasets?domain=dohmh` |
| NYC Taxi & Limousine (TLC) | 82 | 5 | `https://api.nyc.apievangelist.com/datasets?domain=tlc` |
| Brooklyn Borough President | 21 | 3 | `https://api.nyc.apievangelist.com/datasets?domain=brooklynbp` |
| Brooklyn District Attorney | 0 | 1 | `https://api.nyc.apievangelist.com/datasets?domain=brooklynda` |
| NYC Human Rights (CCHR) | 3 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=cchr` |
| NYC Civilian Complaint Review (CCRB) | 4 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=ccrb` |
| NYC City Clerk | 2 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=cityclerk` |
| NYC Community Boards | 17 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=communityboards` |
| NYC Correction (DOC) | 15 | 2 | `https://api.nyc.apievangelist.com/datasets?domain=doc` |
| NYC Probation (DOP) | 18 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=dop` |
| NYC End Domestic & Gender-Based Violence (ENDGBV) | 28 | 1 | `https://api.nyc.apievangelist.com/datasets?domain=endgbv` |
| NYC Housing Development Corp (HDC) | 2 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=hdc` |
| NYC Climate & Environmental Justice (MOCEJ) | 32 | 10 | `https://api.nyc.apievangelist.com/datasets?domain=mocej` |
| NYC Criminal Justice (MOCJ) | 2 | 49 | `https://api.nyc.apievangelist.com/datasets?domain=mocj` |
| NYC Contract Services (MOCS) | 35 | 29 | `https://api.nyc.apievangelist.com/datasets?domain=mocs` |
| NYC Environmental Remediation (OER) | 9 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=moer` |
| NYC Opportunity (Economic Opportunity) | 32 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=nycopportunity` |
| NYC Admin Trials & Hearings (OATH) | 2 | 7 | `https://api.nyc.apievangelist.com/datasets?domain=oath` |
| NYC Community Safety (OCS) | 6 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=ocs` |
| NYC Management & Budget (OMB) | 79 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=omb` |
| NYC Mayor's Office of Operations (OPS) | 41 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=ops` |
| NYC Public Design Commission (PDC) | 3 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=pdc` |
| Queens Borough President | 4 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=queensbp` |
| Queens District Attorney | 0 | 9 | `https://api.nyc.apievangelist.com/datasets?domain=queensda` |

## Agencies

- [Bronx District Attorney](https://nyc.apievangelist.com/bronxda/)
- [Brooklyn Borough President](https://nyc.apievangelist.com/brooklynbp/)
- [Brooklyn District Attorney](https://nyc.apievangelist.com/brooklynda/)
- [NYC Human Rights (CCHR)](https://nyc.apievangelist.com/cchr/)
- [NYC Civilian Complaint Review (CCRB)](https://nyc.apievangelist.com/ccrb/)
- [NYC City Clerk](https://nyc.apievangelist.com/cityclerk/)
- [NYC Community Boards](https://nyc.apievangelist.com/communityboards/)
- [NYC Buildings (DOB)](https://nyc.apievangelist.com/dob/)
- [NYC Correction (DOC)](https://nyc.apievangelist.com/doc/)
- [NYC Health (DOHMH)](https://nyc.apievangelist.com/dohmh/)
- [NYC Probation (DOP)](https://nyc.apievangelist.com/dop/)
- [NYC End Domestic & Gender-Based Violence (ENDGBV)](https://nyc.apievangelist.com/endgbv/)
- [NYC Housing Development Corp (HDC)](https://nyc.apievangelist.com/hdc/)
- [Manhattan District Attorney](https://nyc.apievangelist.com/manhattanda/)
- [NYC Climate & Environmental Justice (MOCEJ)](https://nyc.apievangelist.com/mocej/)
- [NYC Criminal Justice (MOCJ)](https://nyc.apievangelist.com/mocj/)
- [NYC Contract Services (MOCS)](https://nyc.apievangelist.com/mocs/)
- [NYC Environmental Remediation (OER)](https://nyc.apievangelist.com/moer/)
- [NYC311](https://nyc.apievangelist.com/nyc311/)
- [NYC Parks & Recreation](https://nyc.apievangelist.com/nycgovparks.org/)
- [NYC Opportunity (Economic Opportunity)](https://nyc.apievangelist.com/nycopportunity/)
- [NYC Admin Trials & Hearings (OATH)](https://nyc.apievangelist.com/oath/)
- [NYC Community Safety (OCS)](https://nyc.apievangelist.com/ocs/)
- [NYC Management & Budget (OMB)](https://nyc.apievangelist.com/omb/)
- [NYC Mayor's Office of Operations (OPS)](https://nyc.apievangelist.com/ops/)
- [NYC Public Design Commission (PDC)](https://nyc.apievangelist.com/pdc/)
- [Queens Borough President](https://nyc.apievangelist.com/queensbp/)
- [Queens District Attorney](https://nyc.apievangelist.com/queensda/)
- [NYC Public Schools (DOE)](https://nyc.apievangelist.com/schools.nyc.gov/)
- [Staten Island District Attorney](https://nyc.apievangelist.com/statenislandda/)
- [NYC Taxi & Limousine (TLC)](https://nyc.apievangelist.com/tlc/)
- [NYC Board of Elections](https://nyc.apievangelist.com/vote.nyc/)

---
*Agent Skill over the live [NYC API](https://nyc.apievangelist.com/api/) · [all skills](https://nyc.apievangelist.com/experience/skills/index.json) · [experience.html](https://nyc.apievangelist.com/experience.html)*
