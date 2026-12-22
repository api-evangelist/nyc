# Register or enroll

*Common government process — Act · Register.* Part of the [NYC Programmable City](https://nyc.apievangelist.com/experience.html) experience layer.

**Register or enroll with the city — register to vote or request a ballot, register a business or vendor, enroll in a program.**

## When to use

The resident is establishing a standing status. Collect the required identity/eligibility fields, register, and confirm.

## What it orchestrates

This skill spans **6 agencies** and **6 designed operations**, **0** of them live. It resolves the right agency for the task, then calls that agency's REST operations on the live NYC API — anchoring any location on the [nyc-commons](https://nyc.apievangelist.com/commons.html) geography spine (`bbl`, `bin`, `borough` are the same keys across agencies).

## Call it

Every operation below answers live at `https://api.nyc.apievangelist.com`, read-only, from a weekly mirror of NYC Open Data, in the designed shape (`{data, meta, links}`; errors are RFC 9457 problem details). Get a free key at https://api.nyc.apievangelist.com/keys (GitHub sign-in; 1 call a second, 1,000 a day) and send it as `x-api-key`. `GET https://api.nyc.apievangelist.com/` lists the agencies and `GET https://api.nyc.apievangelist.com/<agency>` its routes, no key needed. Page with `limit` (up to 1,000) and follow `links.next`. A `partial` operation returns null for fields no public dataset holds; never fill them in.

```
curl -H "x-api-key: $NYC_API_KEY" "https://api.nyc.apievangelist.com<route>"
```

No operation in this process answers live yet.

### Not live

6 write operations (filing, applying, paying) stay designs: no public api exists, so send the person to the agency's own form or 311.

## When the operations don't cover it: the raw datasets

Underneath the operations is the cache itself: every NYC Open Data dataset these agencies publish and every table they post outside Open Data with more than 10 rows (`fruit.<agency>.<table>`), synced weekly and served as stored. Use it when no operation above answers the question.

1. Find the dataset: `GET https://api.nyc.apievangelist.com/datasets?domain=<agency>&q=<words>` (no key needed). Add `kind=opendata` or `kind=fruit` to narrow it.
2. Read its shape before querying: `GET https://api.nyc.apievangelist.com/datasets/<id>/schema` (no key). Column names are the source's, not the designed ones; `title` holds the original label.
3. Read rows: `GET https://api.nyc.apievangelist.com/datasets/<id>?<column>=<exact value>&fields=a,b&order=-col&limit=25`. Filters are exact matches on stored values; fruit values are all text. On datasets over 10 million rows only the sorted column filters (a 400 names it); page those without filters otherwise. For places, `bbox=minLon,minLat,maxLon,maxLat` or `near=lat,lon&radius=<meters, up to 2000>` work on any dataset with a geometry or latitude/longitude column (nearest first, each row with `distance_m`).
4. Tell the person which dataset and which weekly snapshot (`meta.snapshot`) the answer came from, and link `meta.source`. A raw dataset is not a designed resource: say so when its columns are ambiguous, and never present a guess as the agency's record.

### Datasets by agency (176 Open Data · 56 fruit)

| Agency | Open Data | Fruit tables | Catalog |
|---|---|---|---|
| NYC Council | 12 | 9 | `https://api.nyc.apievangelist.com/datasets?domain=council.nyc.gov` |
| NYC Board of Elections | 3 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=vote.nyc` |
| NYC Business Integrity Commission (BIC) | 9 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=bic` |
| NYC Citywide Admin Services (DCAS) | 30 | 1 | `https://api.nyc.apievangelist.com/datasets?domain=dcas` |
| NYC Economic Development (EDC) | 7 | 13 | `https://api.nyc.apievangelist.com/datasets?domain=edc` |
| NYC Technology & Innovation (OTI) | 115 | 33 | `https://api.nyc.apievangelist.com/datasets?domain=oti` |

## Agencies

- [NYC Business Integrity Commission (BIC)](https://nyc.apievangelist.com/bic/)
- [NYC Council](https://nyc.apievangelist.com/council.nyc.gov/)
- [NYC Citywide Admin Services (DCAS)](https://nyc.apievangelist.com/dcas/)
- [NYC Economic Development (EDC)](https://nyc.apievangelist.com/edc/)
- [NYC Technology & Innovation (OTI)](https://nyc.apievangelist.com/oti/)
- [NYC Board of Elections](https://nyc.apievangelist.com/vote.nyc/)

---
*Agent Skill over the live [NYC API](https://nyc.apievangelist.com/api/) · [all skills](https://nyc.apievangelist.com/experience/skills/index.json) · [experience.html](https://nyc.apievangelist.com/experience.html)*
