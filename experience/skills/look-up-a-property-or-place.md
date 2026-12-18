# Look up a property or place

*Common government process — Know · Read · geography.* Part of the [NYC Programmable City](https://nyc.apievangelist.com/experience.html) experience layer.

**Resolve a NYC address, BBL, or BIN and return everything the city knows about that place across agencies — its districts, who represents it, and its records (buildings, housing, environment, complaints).**

## When to use

The question is anchored to a location ("what's near me?", "who represents this block?", "what's on file for this building?"). Resolve to a nyc-commons Place and fan out across the agencies keyed on its BBL/BIN.

## What it orchestrates

This skill spans **42 agencies** and **105 operations** across the corpus. It resolves the right agency for the task, then calls that agency's MCP tools (each backed by a REST operation) to complete it — anchoring any location on the [nyc-commons](https://nyc.apievangelist.com/commons.html) geography spine.

## Agencies

- [Bronx Borough President](https://nyc.apievangelist.com/bronxbp/)
- [Brooklyn Borough President](https://nyc.apievangelist.com/brooklynbp/)
- [NYC Standards & Appeals (BSA)](https://nyc.apievangelist.com/bsa/)
- [NYC Community Boards](https://nyc.apievangelist.com/communityboards/)
- [NYC Council](https://nyc.apievangelist.com/council.nyc.gov/)
- [NYC Citywide Admin Services (DCAS)](https://nyc.apievangelist.com/dcas/)
- [NYC City Planning (DCP)](https://nyc.apievangelist.com/dcp/)
- [NYC Homeless Services (DHS)](https://nyc.apievangelist.com/dhs/)
- [NYC Buildings (DOB)](https://nyc.apievangelist.com/dob/)
- [NYC Finance (DOF)](https://nyc.apievangelist.com/dof/)
- [NYC Probation (DOP)](https://nyc.apievangelist.com/dop/)
- [NYC Transportation (DOT)](https://nyc.apievangelist.com/dot/)
- [NYC Sanitation (DSNY)](https://nyc.apievangelist.com/dsny/)
- [NYC Youth & Community Dev (DYCD)](https://nyc.apievangelist.com/dycd/)
- [NYC Economic Development (EDC)](https://nyc.apievangelist.com/edc/)
- [NYC End Domestic & Gender-Based Violence (ENDGBV)](https://nyc.apievangelist.com/endgbv/)
- [NYC Fire (FDNY)](https://nyc.apievangelist.com/fdny/)
- [NYC Housing Development Corp (HDC)](https://nyc.apievangelist.com/hdc/)
- [NYC Health + Hospitals](https://nyc.apievangelist.com/hhc/)
- [NYC Housing (HPD)](https://nyc.apievangelist.com/hpd/)
- [NYC Landmarks (LPC)](https://nyc.apievangelist.com/lpc/)
- [Manhattan Borough President](https://nyc.apievangelist.com/manhattanbp/)
- [Manhattan District Attorney](https://nyc.apievangelist.com/manhattanda/)
- [NYC Climate & Environmental Justice (MOCEJ)](https://nyc.apievangelist.com/mocej/)
- [NYC Media & Entertainment (MOME)](https://nyc.apievangelist.com/mome/)
- [NYC Emergency Management (NYCEM)](https://nyc.apievangelist.com/nycem/)
- [NYC Parks & Recreation](https://nyc.apievangelist.com/nycgovparks.org/)
- [NYC Housing Authority (NYCHA)](https://nyc.apievangelist.com/nycha/)
- [New York Public Library (NYPL)](https://nyc.apievangelist.com/nypl/)
- [NYC Medical Examiner (OCME)](https://nyc.apievangelist.com/ocme/)
- [NYC Community Safety (OCS)](https://nyc.apievangelist.com/ocs/)
- [NYC Mayor's Office of Operations (OPS)](https://nyc.apievangelist.com/ops/)
- [NYC Technology & Innovation (OTI)](https://nyc.apievangelist.com/oti/)
- [NYC Public Advocate](https://nyc.apievangelist.com/pubadvocate/)
- [Queens Borough President](https://nyc.apievangelist.com/queensbp/)
- [Queens District Attorney](https://nyc.apievangelist.com/queensda/)
- [NYC Small Business Services (SBS)](https://nyc.apievangelist.com/sbs/)
- [NYC School Construction Authority (SCA)](https://nyc.apievangelist.com/sca/)
- [Staten Island Borough President](https://nyc.apievangelist.com/statenislandbp/)
- [NYC Tax Commission](https://nyc.apievangelist.com/taxcommission/)
- [NYC Taxi & Limousine (TLC)](https://nyc.apievangelist.com/tlc/)
- [NYC Board of Elections](https://nyc.apievangelist.com/vote.nyc/)

---
*Design-first Agent Skill · [all skills](https://nyc.apievangelist.com/experience/skills/index.json) · [experience.html](https://nyc.apievangelist.com/experience.html)*
