# Search city data and records

*Common government process — Know · Read · data.* Part of the [NYC Programmable City](https://nyc.apievangelist.com/experience.html) experience layer.

**Search and read the city's open records and datasets — filings, permits, violations, licenses, budgets, contracts, results — the read surface across all 67 agencies.**

## When to use

The question needs facts from a city dataset or record. Pick the owning agency's search/get tools and return the records.

## What it orchestrates

This skill spans **79 agencies** and **623 operations** across the corpus. It resolves the right agency for the task, then calls that agency's MCP tools (each backed by a REST operation) to complete it — anchoring any location on the [nyc-commons](https://nyc.apievangelist.com/commons.html) geography spine.

## Agencies

- [NYC Children's Services (ACS)](https://nyc.apievangelist.com/acs/)
- [NYC Business Integrity Commission (BIC)](https://nyc.apievangelist.com/bic/)
- [Brooklyn Public Library (BPL)](https://nyc.apievangelist.com/bklynlibrary/)
- [Bronx Borough President](https://nyc.apievangelist.com/bronxbp/)
- [Bronx District Attorney](https://nyc.apievangelist.com/bronxda/)
- [Brooklyn Borough President](https://nyc.apievangelist.com/brooklynbp/)
- [Brooklyn District Attorney](https://nyc.apievangelist.com/brooklynda/)
- [NYC Standards & Appeals (BSA)](https://nyc.apievangelist.com/bsa/)
- [NYC Human Rights (CCHR)](https://nyc.apievangelist.com/cchr/)
- [NYC Civilian Complaint Review (CCRB)](https://nyc.apievangelist.com/ccrb/)
- [NYC Campaign Finance Board (CFB)](https://nyc.apievangelist.com/cfb/)
- [NYC City Clerk](https://nyc.apievangelist.com/cityclerk/)
- [NYC Conflicts of Interest Board (COIB)](https://nyc.apievangelist.com/coib/)
- [NYC Community Boards](https://nyc.apievangelist.com/communityboards/)
- [NYC Comptroller](https://nyc.apievangelist.com/comptroller.nyc.gov/)
- [NYC Council](https://nyc.apievangelist.com/council.nyc.gov/)
- [City University of New York (CUNY)](https://nyc.apievangelist.com/cuny/)
- [NYC Citywide Admin Services (DCAS)](https://nyc.apievangelist.com/dcas/)
- [NYC Cultural Affairs (DCLA)](https://nyc.apievangelist.com/dcla/)
- [NYC City Planning (DCP)](https://nyc.apievangelist.com/dcp/)
- [NYC Consumer & Worker Protection (DCWP)](https://nyc.apievangelist.com/dcwp/)
- [NYC Design & Construction (DDC)](https://nyc.apievangelist.com/ddc/)
- [NYC Environmental Protection (DEP)](https://nyc.apievangelist.com/dep/)
- [NYC Aging (DFTA)](https://nyc.apievangelist.com/dfta/)
- [NYC Homeless Services (DHS)](https://nyc.apievangelist.com/dhs/)
- [NYC Buildings (DOB)](https://nyc.apievangelist.com/dob/)
- [NYC Correction (DOC)](https://nyc.apievangelist.com/doc/)
- [NYC Finance (DOF)](https://nyc.apievangelist.com/dof/)
- [NYC Health (DOHMH)](https://nyc.apievangelist.com/dohmh/)
- [NYC Investigation (DOI)](https://nyc.apievangelist.com/doi/)
- [NYC Probation (DOP)](https://nyc.apievangelist.com/dop/)
- [NYC Records (DORIS)](https://nyc.apievangelist.com/doris/)
- [NYC Transportation (DOT)](https://nyc.apievangelist.com/dot/)
- [NYC Sanitation (DSNY)](https://nyc.apievangelist.com/dsny/)
- [NYC Veterans' Services (DVS)](https://nyc.apievangelist.com/dvs/)
- [NYC Youth & Community Dev (DYCD)](https://nyc.apievangelist.com/dycd/)
- [NYC Economic Development (EDC)](https://nyc.apievangelist.com/edc/)
- [NYC End Domestic & Gender-Based Violence (ENDGBV)](https://nyc.apievangelist.com/endgbv/)
- [NYC Fire (FDNY)](https://nyc.apievangelist.com/fdny/)
- [NYC Housing Development Corp (HDC)](https://nyc.apievangelist.com/hdc/)
- [NYC Health + Hospitals](https://nyc.apievangelist.com/hhc/)
- [NYC Housing (HPD)](https://nyc.apievangelist.com/hpd/)
- [NYC Social Services (HRA)](https://nyc.apievangelist.com/hra/)
- [NYC Independent Budget Office (IBO)](https://nyc.apievangelist.com/ibo/)
- [NYC Law Department](https://nyc.apievangelist.com/law/)
- [NYC Landmarks (LPC)](https://nyc.apievangelist.com/lpc/)
- [Manhattan Borough President](https://nyc.apievangelist.com/manhattanbp/)
- [Manhattan District Attorney](https://nyc.apievangelist.com/manhattanda/)
- [NYC Climate & Environmental Justice (MOCEJ)](https://nyc.apievangelist.com/mocej/)
- [NYC Criminal Justice (MOCJ)](https://nyc.apievangelist.com/mocj/)
- [NYC Contract Services (MOCS)](https://nyc.apievangelist.com/mocs/)
- [NYC Environmental Remediation (OER)](https://nyc.apievangelist.com/moer/)
- [NYC Media & Entertainment (MOME)](https://nyc.apievangelist.com/mome/)
- [NYC311](https://nyc.apievangelist.com/nyc311/)
- [NYC Emergency Management (NYCEM)](https://nyc.apievangelist.com/nycem/)
- [NYC Parks & Recreation](https://nyc.apievangelist.com/nycgovparks.org/)
- [NYC Housing Authority (NYCHA)](https://nyc.apievangelist.com/nycha/)
- [NYC Opportunity (Economic Opportunity)](https://nyc.apievangelist.com/nycopportunity/)
- [NYPD](https://nyc.apievangelist.com/nypd/)
- [New York Public Library (NYPL)](https://nyc.apievangelist.com/nypl/)
- [NYC Admin Trials & Hearings (OATH)](https://nyc.apievangelist.com/oath/)
- [NYC Medical Examiner (OCME)](https://nyc.apievangelist.com/ocme/)
- [NYC Community Safety (OCS)](https://nyc.apievangelist.com/ocs/)
- [NYC Management & Budget (OMB)](https://nyc.apievangelist.com/omb/)
- [NYC Mayor's Office of Operations (OPS)](https://nyc.apievangelist.com/ops/)
- [NYC Technology & Innovation (OTI)](https://nyc.apievangelist.com/oti/)
- [NYC Public Design Commission (PDC)](https://nyc.apievangelist.com/pdc/)
- [NYC Public Advocate](https://nyc.apievangelist.com/pubadvocate/)
- [Queens Borough President](https://nyc.apievangelist.com/queensbp/)
- [Queens District Attorney](https://nyc.apievangelist.com/queensda/)
- [Queens Public Library (QPL)](https://nyc.apievangelist.com/queenslibrary/)
- [NYC Small Business Services (SBS)](https://nyc.apievangelist.com/sbs/)
- [NYC School Construction Authority (SCA)](https://nyc.apievangelist.com/sca/)
- [NYC Public Schools (DOE)](https://nyc.apievangelist.com/schools.nyc.gov/)
- [Staten Island Borough President](https://nyc.apievangelist.com/statenislandbp/)
- [Staten Island District Attorney](https://nyc.apievangelist.com/statenislandda/)
- [NYC Tax Commission](https://nyc.apievangelist.com/taxcommission/)
- [NYC Taxi & Limousine (TLC)](https://nyc.apievangelist.com/tlc/)
- [NYC Board of Elections](https://nyc.apievangelist.com/vote.nyc/)

---
*Design-first Agent Skill · [all skills](https://nyc.apievangelist.com/experience/skills/index.json) · [experience.html](https://nyc.apievangelist.com/experience.html)*
