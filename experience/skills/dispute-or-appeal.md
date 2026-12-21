# Dispute or appeal

*Common government process — Act · Dispute/File.* Part of the [NYC Programmable City](https://nyc.apievangelist.com/experience.html) experience layer.

**Challenge a city determination — appeal a property-tax assessment, dispute a violation or ticket, respond to a summons, file a grievance.**

## When to use

The resident is contesting a charge or decision. Identify the case, assemble the response against the agency's rules, and file the dispute/appeal.

## What it orchestrates

This skill spans **3 agencies** and **3 designed operations**, **0** of them live. It resolves the right agency for the task, then calls that agency's REST operations on the live NYC API — anchoring any location on the [nyc-commons](https://nyc.apievangelist.com/commons.html) geography spine (`bbl`, `bin`, `borough` are the same keys across agencies).

## Call it

Every operation below answers live at `https://api.nyc.apievangelist.com`, read-only, from a weekly mirror of NYC Open Data, in the designed shape (`{data, meta, links}`; errors are RFC 9457 problem details). Get a free key at https://api.nyc.apievangelist.com/keys (GitHub sign-in; 1 call a second, 1,000 a day) and send it as `x-api-key`. `GET https://api.nyc.apievangelist.com/` lists the agencies and `GET https://api.nyc.apievangelist.com/<agency>` its routes, no key needed. Page with `limit` (up to 1,000) and follow `links.next`. A `partial` operation returns null for fields no public dataset holds; never fill them in.

```
curl -H "x-api-key: $NYC_API_KEY" "https://api.nyc.apievangelist.com<route>"
```

No operation in this process answers live yet.

### Not live

3 write operations (filing, applying, paying) stay designs: no public api exists, so send the person to the agency's own form or 311.

## Agencies

- [NYC Standards & Appeals (BSA)](https://nyc.apievangelist.com/bsa/)
- [NYC Admin Trials & Hearings (OATH)](https://nyc.apievangelist.com/oath/)
- [NYC Tax Commission](https://nyc.apievangelist.com/taxcommission/)

---
*Agent Skill over the live [NYC API](https://nyc.apievangelist.com/api/) · [all skills](https://nyc.apievangelist.com/experience/skills/index.json) · [experience.html](https://nyc.apievangelist.com/experience.html)*
