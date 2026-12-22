# Apply for a permit, license, or benefit

*Common government process — Act · Apply.* Part of the [NYC Programmable City](https://nyc.apievangelist.com/experience.html) experience layer.

**Start and track an application to the city — a building permit, business or professional license, benefit (SNAP/cash/Medicaid), grant, school or college admission, or lottery.**

## When to use

The resident wants to apply for, enroll in, or file for something the city grants. Resolve the right agency, collect the required fields against its schema, submit, and return a tracking id.

## What it orchestrates

This skill spans **46 agencies** and **49 designed operations**, **0** of them live. It resolves the right agency for the task, then calls that agency's REST operations on the live NYC API — anchoring any location on the [nyc-commons](https://nyc.apievangelist.com/commons.html) geography spine (`bbl`, `bin`, `borough` are the same keys across agencies).

## Call it

Every operation below answers live at `https://api.nyc.apievangelist.com`, read-only, from a weekly mirror of NYC Open Data, in the designed shape (`{data, meta, links}`; errors are RFC 9457 problem details). Get a free key at https://api.nyc.apievangelist.com/keys (GitHub sign-in; 1 call a second, 1,000 a day) and send it as `x-api-key`. `GET https://api.nyc.apievangelist.com/` lists the agencies and `GET https://api.nyc.apievangelist.com/<agency>` its routes, no key needed. Page with `limit` (up to 1,000) and follow `links.next`. A `partial` operation returns null for fields no public dataset holds; never fill them in.

```
curl -H "x-api-key: $NYC_API_KEY" "https://api.nyc.apievangelist.com<route>"
```

No operation in this process answers live yet.

### Not live

49 write operations (filing, applying, paying) stay designs: no public api exists, so send the person to the agency's own form or 311.

## When the operations don't cover it: the raw datasets

Underneath the operations is the cache itself: every NYC Open Data dataset these agencies publish and every table they post outside Open Data with more than 10 rows (`fruit.<agency>.<table>`), synced weekly and served as stored. Use it when no operation above answers the question.

1. Find the dataset: `GET https://api.nyc.apievangelist.com/datasets?domain=<agency>&q=<words>` (no key needed). Add `kind=opendata` or `kind=fruit` to narrow it.
2. Read its shape before querying: `GET https://api.nyc.apievangelist.com/datasets/<id>/schema` (no key). Column names are the source's, not the designed ones; `title` holds the original label.
3. Read rows: `GET https://api.nyc.apievangelist.com/datasets/<id>?<column>=<exact value>&fields=a,b&order=-col&limit=25`. Filters are exact matches on stored values; fruit values are all text. On datasets over 10 million rows only the sorted column filters (a 400 names it); page those without filters otherwise. For places, `bbox=minLon,minLat,maxLon,maxLat` or `near=lat,lon&radius=<meters, up to 2000>` work on any dataset with a geometry or latitude/longitude column (nearest first, each row with `distance_m`).
4. Tell the person which dataset and which weekly snapshot (`meta.snapshot`) the answer came from, and link `meta.source`. A raw dataset is not a designed resource: say so when its columns are ambiguous, and never present a guess as the agency's record.

### Datasets by agency (1,868 Open Data · 762 fruit)

| Agency | Open Data | Fruit tables | Catalog |
|---|---|---|---|
| NYC Parks & Recreation | 158 | 25 | `https://api.nyc.apievangelist.com/datasets?domain=nycgovparks.org` |
| NYC Public Schools (DOE) | 566 | 379 | `https://api.nyc.apievangelist.com/datasets?domain=schools.nyc.gov` |
| NYC Buildings (DOB) | 45 | 25 | `https://api.nyc.apievangelist.com/datasets?domain=dob` |
| NYC Housing (HPD) | 46 | 40 | `https://api.nyc.apievangelist.com/datasets?domain=hpd` |
| NYC Transportation (DOT) | 184 | 24 | `https://api.nyc.apievangelist.com/datasets?domain=dot` |
| NYC Taxi & Limousine (TLC) | 82 | 5 | `https://api.nyc.apievangelist.com/datasets?domain=tlc` |
| NYC Comptroller | 12 | 19 | `https://api.nyc.apievangelist.com/datasets?domain=comptroller.nyc.gov` |
| Brooklyn Public Library (BPL) | 1 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=bklynlibrary` |
| Bronx Borough President | 3 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=bronxbp` |
| Brooklyn Borough President | 21 | 3 | `https://api.nyc.apievangelist.com/datasets?domain=brooklynbp` |
| NYC Campaign Finance Board (CFB) | 16 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=cfb` |
| NYC City Clerk | 2 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=cityclerk` |
| NYC Community Boards | 17 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=communityboards` |
| NYC Cultural Affairs (DCLA) | 9 | 2 | `https://api.nyc.apievangelist.com/datasets?domain=dcla` |
| NYC Consumer & Worker Protection (DCWP) | 37 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=dcwp` |
| NYC Design & Construction (DDC) | 5 | 23 | `https://api.nyc.apievangelist.com/datasets?domain=ddc` |
| NYC Aging (DFTA) | 11 | 29 | `https://api.nyc.apievangelist.com/datasets?domain=dfta` |
| NYC Probation (DOP) | 18 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=dop` |
| NYC Records (DORIS) | 13 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=doris` |
| NYC Veterans' Services (DVS) | 7 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=dvs` |
| NYC Youth & Community Dev (DYCD) | 14 | 4 | `https://api.nyc.apievangelist.com/datasets?domain=dycd` |
| NYC End Domestic & Gender-Based Violence (ENDGBV) | 28 | 1 | `https://api.nyc.apievangelist.com/datasets?domain=endgbv` |
| NYC Fire (FDNY) | 16 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=fdny` |
| NYC Housing Development Corp (HDC) | 2 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=hdc` |
| NYC Social Services (HRA) | 50 | 9 | `https://api.nyc.apievangelist.com/datasets?domain=hra` |
| NYC Independent Budget Office (IBO) | 18 | 43 | `https://api.nyc.apievangelist.com/datasets?domain=ibo` |
| NYC Law Department | 7 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=law` |
| NYC Landmarks (LPC) | 10 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=lpc` |
| Manhattan Borough President | 22 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=manhattanbp` |
| NYC Climate & Environmental Justice (MOCEJ) | 32 | 10 | `https://api.nyc.apievangelist.com/datasets?domain=mocej` |
| NYC Criminal Justice (MOCJ) | 2 | 49 | `https://api.nyc.apievangelist.com/datasets?domain=mocj` |
| NYC Contract Services (MOCS) | 35 | 29 | `https://api.nyc.apievangelist.com/datasets?domain=mocs` |
| NYC Environmental Remediation (OER) | 9 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=moer` |
| NYC Media & Entertainment (MOME) | 6 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=mome` |
| NYC Emergency Management (NYCEM) | 11 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=nycem` |
| NYC Opportunity (Economic Opportunity) | 32 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=nycopportunity` |
| NYC Community Safety (OCS) | 6 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=ocs` |
| NYC Management & Budget (OMB) | 79 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=omb` |
| NYC Mayor's Office of Operations (OPS) | 41 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=ops` |
| NYC Technology & Innovation (OTI) | 115 | 33 | `https://api.nyc.apievangelist.com/datasets?domain=oti` |
| NYC Public Design Commission (PDC) | 3 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=pdc` |
| Queens Borough President | 4 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=queensbp` |
| Queens Public Library (QPL) | 1 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=queenslibrary` |
| NYC Small Business Services (SBS) | 27 | 2 | `https://api.nyc.apievangelist.com/datasets?domain=sbs` |
| NYC School Construction Authority (SCA) | 43 | 8 | `https://api.nyc.apievangelist.com/datasets?domain=sca` |
| Staten Island Borough President | 2 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=statenislandbp` |

## Agencies

- [Brooklyn Public Library (BPL)](https://nyc.apievangelist.com/bklynlibrary/)
- [Bronx Borough President](https://nyc.apievangelist.com/bronxbp/)
- [Brooklyn Borough President](https://nyc.apievangelist.com/brooklynbp/)
- [NYC Campaign Finance Board (CFB)](https://nyc.apievangelist.com/cfb/)
- [NYC City Clerk](https://nyc.apievangelist.com/cityclerk/)
- [NYC Community Boards](https://nyc.apievangelist.com/communityboards/)
- [NYC Comptroller](https://nyc.apievangelist.com/comptroller.nyc.gov/)
- [NYC Cultural Affairs (DCLA)](https://nyc.apievangelist.com/dcla/)
- [NYC Consumer & Worker Protection (DCWP)](https://nyc.apievangelist.com/dcwp/)
- [NYC Design & Construction (DDC)](https://nyc.apievangelist.com/ddc/)
- [NYC Aging (DFTA)](https://nyc.apievangelist.com/dfta/)
- [NYC Buildings (DOB)](https://nyc.apievangelist.com/dob/)
- [NYC Probation (DOP)](https://nyc.apievangelist.com/dop/)
- [NYC Records (DORIS)](https://nyc.apievangelist.com/doris/)
- [NYC Transportation (DOT)](https://nyc.apievangelist.com/dot/)
- [NYC Veterans' Services (DVS)](https://nyc.apievangelist.com/dvs/)
- [NYC Youth & Community Dev (DYCD)](https://nyc.apievangelist.com/dycd/)
- [NYC End Domestic & Gender-Based Violence (ENDGBV)](https://nyc.apievangelist.com/endgbv/)
- [NYC Fire (FDNY)](https://nyc.apievangelist.com/fdny/)
- [NYC Housing Development Corp (HDC)](https://nyc.apievangelist.com/hdc/)
- [NYC Housing (HPD)](https://nyc.apievangelist.com/hpd/)
- [NYC Social Services (HRA)](https://nyc.apievangelist.com/hra/)
- [NYC Independent Budget Office (IBO)](https://nyc.apievangelist.com/ibo/)
- [NYC Law Department](https://nyc.apievangelist.com/law/)
- [NYC Landmarks (LPC)](https://nyc.apievangelist.com/lpc/)
- [Manhattan Borough President](https://nyc.apievangelist.com/manhattanbp/)
- [NYC Climate & Environmental Justice (MOCEJ)](https://nyc.apievangelist.com/mocej/)
- [NYC Criminal Justice (MOCJ)](https://nyc.apievangelist.com/mocj/)
- [NYC Contract Services (MOCS)](https://nyc.apievangelist.com/mocs/)
- [NYC Environmental Remediation (OER)](https://nyc.apievangelist.com/moer/)
- [NYC Media & Entertainment (MOME)](https://nyc.apievangelist.com/mome/)
- [NYC Emergency Management (NYCEM)](https://nyc.apievangelist.com/nycem/)
- [NYC Parks & Recreation](https://nyc.apievangelist.com/nycgovparks.org/)
- [NYC Opportunity (Economic Opportunity)](https://nyc.apievangelist.com/nycopportunity/)
- [NYC Community Safety (OCS)](https://nyc.apievangelist.com/ocs/)
- [NYC Management & Budget (OMB)](https://nyc.apievangelist.com/omb/)
- [NYC Mayor's Office of Operations (OPS)](https://nyc.apievangelist.com/ops/)
- [NYC Technology & Innovation (OTI)](https://nyc.apievangelist.com/oti/)
- [NYC Public Design Commission (PDC)](https://nyc.apievangelist.com/pdc/)
- [Queens Borough President](https://nyc.apievangelist.com/queensbp/)
- [Queens Public Library (QPL)](https://nyc.apievangelist.com/queenslibrary/)
- [NYC Small Business Services (SBS)](https://nyc.apievangelist.com/sbs/)
- [NYC School Construction Authority (SCA)](https://nyc.apievangelist.com/sca/)
- [NYC Public Schools (DOE)](https://nyc.apievangelist.com/schools.nyc.gov/)
- [Staten Island Borough President](https://nyc.apievangelist.com/statenislandbp/)
- [NYC Taxi & Limousine (TLC)](https://nyc.apievangelist.com/tlc/)

---
*Agent Skill over the live [NYC API](https://nyc.apievangelist.com/api/) · [all skills](https://nyc.apievangelist.com/experience/skills/index.json) · [experience.html](https://nyc.apievangelist.com/experience.html)*
