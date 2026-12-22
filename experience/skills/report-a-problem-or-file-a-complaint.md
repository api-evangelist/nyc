# Report a problem or file a complaint

*Common government process — Act · Report/Complain.* Part of the [NYC Programmable City](https://nyc.apievangelist.com/experience.html) experience layer.

**File a 311-style service request or a complaint/tip with the agency that owns it — noise, a pothole, a building condition, a consumer or rights complaint, a tip to an investigator.**

## When to use

The resident is reporting an issue or misconduct. Classify the problem, route it to the owning agency's report tool, attach a location (BBL/BIN/coordinates), and return a service-request id.

## What it orchestrates

This skill spans **20 agencies** and **20 designed operations**, **0** of them live. It resolves the right agency for the task, then calls that agency's REST operations on the live NYC API — anchoring any location on the [nyc-commons](https://nyc.apievangelist.com/commons.html) geography spine (`bbl`, `bin`, `borough` are the same keys across agencies).

## Call it

Every operation below answers live at `https://api.nyc.apievangelist.com`, read-only, from a weekly mirror of NYC Open Data, in the designed shape (`{data, meta, links}`; errors are RFC 9457 problem details). Get a free key at https://api.nyc.apievangelist.com/keys (GitHub sign-in; 1 call a second, 1,000 a day) and send it as `x-api-key`. `GET https://api.nyc.apievangelist.com/` lists the agencies and `GET https://api.nyc.apievangelist.com/<agency>` its routes, no key needed. Page with `limit` (up to 1,000) and follow `links.next`. A `partial` operation returns null for fields no public dataset holds; never fill them in.

```
curl -H "x-api-key: $NYC_API_KEY" "https://api.nyc.apievangelist.com<route>"
```

No operation in this process answers live yet.

### Not live

20 write operations (filing, applying, paying) stay designs: no public api exists, so send the person to the agency's own form or 311.

## When the operations don't cover it: the raw datasets

Underneath the operations is the cache itself: every NYC Open Data dataset these agencies publish and every table they post outside Open Data with more than 10 rows (`fruit.<agency>.<table>`), synced weekly and served as stored. Use it when no operation above answers the question.

1. Find the dataset: `GET https://api.nyc.apievangelist.com/datasets?domain=<agency>&q=<words>` (no key needed). Add `kind=opendata` or `kind=fruit` to narrow it.
2. Read its shape before querying: `GET https://api.nyc.apievangelist.com/datasets/<id>/schema` (no key). Column names are the source's, not the designed ones; `title` holds the original label.
3. Read rows: `GET https://api.nyc.apievangelist.com/datasets/<id>?<column>=<exact value>&fields=a,b&order=-col&limit=25`. Filters are exact matches on stored values; fruit values are all text. On datasets over 10 million rows only the sorted column filters (a 400 names it); page those without filters otherwise. For places, `bbox=minLon,minLat,maxLon,maxLat` or `near=lat,lon&radius=<meters, up to 2000>` work on any dataset with a geometry or latitude/longitude column (nearest first, each row with `distance_m`).
4. Tell the person which dataset and which weekly snapshot (`meta.snapshot`) the answer came from, and link `meta.source`. A raw dataset is not a designed resource: say so when its columns are ambiguous, and never present a guess as the agency's record.

### Datasets by agency (254 Open Data · 467 fruit)

| Agency | Open Data | Fruit tables | Catalog |
|---|---|---|---|
| NYC311 | 15 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=nyc311` |
| NYC Housing (HPD) | 46 | 40 | `https://api.nyc.apievangelist.com/datasets?domain=hpd` |
| NYPD | 34 | 290 | `https://api.nyc.apievangelist.com/datasets?domain=nypd` |
| NYC Housing Authority (NYCHA) | 20 | 3 | `https://api.nyc.apievangelist.com/datasets?domain=nycha` |
| NYC Children's Services (ACS) | 5 | 2 | `https://api.nyc.apievangelist.com/datasets?domain=acs` |
| Brooklyn District Attorney | 0 | 1 | `https://api.nyc.apievangelist.com/datasets?domain=brooklynda` |
| NYC Human Rights (CCHR) | 3 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=cchr` |
| NYC Civilian Complaint Review (CCRB) | 4 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=ccrb` |
| NYC Conflicts of Interest Board (COIB) | 8 | 4 | `https://api.nyc.apievangelist.com/datasets?domain=coib` |
| NYC Consumer & Worker Protection (DCWP) | 37 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=dcwp` |
| NYC Environmental Protection (DEP) | 37 | 92 | `https://api.nyc.apievangelist.com/datasets?domain=dep` |
| NYC Homeless Services (DHS) | 24 | 24 | `https://api.nyc.apievangelist.com/datasets?domain=dhs` |
| NYC Correction (DOC) | 15 | 2 | `https://api.nyc.apievangelist.com/datasets?domain=doc` |
| NYC Investigation (DOI) | 4 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=doi` |
| Queens District Attorney | 0 | 9 | `https://api.nyc.apievangelist.com/datasets?domain=queensda` |
| Staten Island Borough President | 2 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=statenislandbp` |

## Agencies

- [NYC Children's Services (ACS)](https://nyc.apievangelist.com/acs/)
- [Bronx District Attorney](https://nyc.apievangelist.com/bronxda/)
- [Brooklyn District Attorney](https://nyc.apievangelist.com/brooklynda/)
- [NYC Human Rights (CCHR)](https://nyc.apievangelist.com/cchr/)
- [NYC Civilian Complaint Review (CCRB)](https://nyc.apievangelist.com/ccrb/)
- [NYC Conflicts of Interest Board (COIB)](https://nyc.apievangelist.com/coib/)
- [NYC Consumer & Worker Protection (DCWP)](https://nyc.apievangelist.com/dcwp/)
- [NYC Environmental Protection (DEP)](https://nyc.apievangelist.com/dep/)
- [NYC Homeless Services (DHS)](https://nyc.apievangelist.com/dhs/)
- [NYC Correction (DOC)](https://nyc.apievangelist.com/doc/)
- [NYC Investigation (DOI)](https://nyc.apievangelist.com/doi/)
- [NYC Housing (HPD)](https://nyc.apievangelist.com/hpd/)
- [Manhattan District Attorney](https://nyc.apievangelist.com/manhattanda/)
- [NYC311](https://nyc.apievangelist.com/nyc311/)
- [NYC Housing Authority (NYCHA)](https://nyc.apievangelist.com/nycha/)
- [NYPD](https://nyc.apievangelist.com/nypd/)
- [NYC Public Advocate](https://nyc.apievangelist.com/pubadvocate/)
- [Queens District Attorney](https://nyc.apievangelist.com/queensda/)
- [Staten Island Borough President](https://nyc.apievangelist.com/statenislandbp/)
- [Staten Island District Attorney](https://nyc.apievangelist.com/statenislandda/)

---
*Agent Skill over the live [NYC API](https://nyc.apievangelist.com/api/) · [all skills](https://nyc.apievangelist.com/experience/skills/index.json) · [experience.html](https://nyc.apievangelist.com/experience.html)*
