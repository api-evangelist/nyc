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
