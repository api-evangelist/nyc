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

## Agencies

- [NYC Business Integrity Commission (BIC)](https://nyc.apievangelist.com/bic/)
- [NYC Council](https://nyc.apievangelist.com/council.nyc.gov/)
- [NYC Citywide Admin Services (DCAS)](https://nyc.apievangelist.com/dcas/)
- [NYC Economic Development (EDC)](https://nyc.apievangelist.com/edc/)
- [NYC Technology & Innovation (OTI)](https://nyc.apievangelist.com/oti/)
- [NYC Board of Elections](https://nyc.apievangelist.com/vote.nyc/)

---
*Agent Skill over the live [NYC API](https://nyc.apievangelist.com/api/) · [all skills](https://nyc.apievangelist.com/experience/skills/index.json) · [experience.html](https://nyc.apievangelist.com/experience.html)*
