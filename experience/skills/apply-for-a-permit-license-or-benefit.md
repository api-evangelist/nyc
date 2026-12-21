# Apply for a permit, license, or benefit

*Common government process — Act · Apply.* Part of the [NYC Programmable City](https://nyc.apievangelist.com/experience.html) experience layer.

**Start and track an application to the city — a building permit, business or professional license, benefit (SNAP/cash/Medicaid), grant, school or college admission, or lottery.**

## When to use

The resident wants to apply for, enroll in, or file for something the city grants. Resolve the right agency, collect the required fields against its schema, submit, and return a tracking id.

## What it orchestrates

This skill spans **47 agencies** and **50 designed operations**, **0** of them live. It resolves the right agency for the task, then calls that agency's REST operations on the live NYC API — anchoring any location on the [nyc-commons](https://nyc.apievangelist.com/commons.html) geography spine (`bbl`, `bin`, `borough` are the same keys across agencies).

## Call it

Every operation below answers live at `https://api.nyc.apievangelist.com`, read-only, from a weekly mirror of NYC Open Data, in the designed shape (`{data, meta, links}`; errors are RFC 9457 problem details). Get a free key at https://api.nyc.apievangelist.com/keys (GitHub sign-in; 1 call a second, 1,000 a day) and send it as `x-api-key`. `GET https://api.nyc.apievangelist.com/` lists the agencies and `GET https://api.nyc.apievangelist.com/<agency>` its routes, no key needed. Page with `limit` (up to 1,000) and follow `links.next`. A `partial` operation returns null for fields no public dataset holds; never fill them in.

```
curl -H "x-api-key: $NYC_API_KEY" "https://api.nyc.apievangelist.com<route>"
```

No operation in this process answers live yet.

### Not live

50 write operations (filing, applying, paying) stay designs: no public api exists, so send the person to the agency's own form or 311.

## Agencies

- [Brooklyn Public Library (BPL)](https://nyc.apievangelist.com/bklynlibrary/)
- [Bronx Borough President](https://nyc.apievangelist.com/bronxbp/)
- [Brooklyn Borough President](https://nyc.apievangelist.com/brooklynbp/)
- [NYC Campaign Finance Board (CFB)](https://nyc.apievangelist.com/cfb/)
- [NYC City Clerk](https://nyc.apievangelist.com/cityclerk/)
- [NYC Community Boards](https://nyc.apievangelist.com/communityboards/)
- [NYC Comptroller](https://nyc.apievangelist.com/comptroller.nyc.gov/)
- [City University of New York (CUNY)](https://nyc.apievangelist.com/cuny/)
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
