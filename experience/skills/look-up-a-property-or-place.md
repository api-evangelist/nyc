# Look up a property or place

*Common government process — Know · Read · geography.* Part of the [NYC Programmable City](https://nyc.apievangelist.com/experience.html) experience layer.

**Resolve a NYC address, BBL, or BIN and return everything the city knows about that place across agencies — its districts, who represents it, and its records (buildings, housing, environment, complaints).**

## When to use

The question is anchored to a location ("what's near me?", "who represents this block?", "what's on file for this building?"). Resolve to a nyc-commons Place and fan out across the agencies keyed on its BBL/BIN.

## What it orchestrates

This skill spans **43 agencies** and **159 designed operations**, **144** of them live. It resolves the right agency for the task, then calls that agency's REST operations on the live NYC API — anchoring any location on the [nyc-commons](https://nyc.apievangelist.com/commons.html) geography spine (`bbl`, `bin`, `borough` are the same keys across agencies).

## Call it

Every operation below answers live at `https://api.nyc.apievangelist.com`, read-only, from a weekly mirror of NYC Open Data, in the designed shape (`{data, meta, links}`; errors are RFC 9457 problem details). Get a free key at https://api.nyc.apievangelist.com/keys (GitHub sign-in; 1 call a second, 1,000 a day) and send it as `x-api-key`. `GET https://api.nyc.apievangelist.com/` lists the agencies and `GET https://api.nyc.apievangelist.com/<agency>` its routes, no key needed. Page with `limit` (up to 1,000) and follow `links.next`. A `partial` operation returns null for fields no public dataset holds; never fill them in.

```
curl -H "x-api-key: $NYC_API_KEY" "https://api.nyc.apievangelist.com<route>"
```

### Live operations (144)

| Agency | Route | Binding | Tested example |
|---|---|---|---|
| NYC Parks & Recreation | `GET /nycgovparks.org/parks` | bound | `https://api.nyc.apievangelist.com/nycgovparks.org/parks?limit=3` |
| NYC Parks & Recreation | `GET /nycgovparks.org/parks/{gisPropNum}` | bound | `https://api.nyc.apievangelist.com/nycgovparks.org/parks/X163` |
| NYC Parks & Recreation | `GET /nycgovparks.org/parks/{gisPropNum}/facilities` | partial | `https://api.nyc.apievangelist.com/nycgovparks.org/parks/X163/facilities?limit=3` |
| NYC Parks & Recreation | `GET /nycgovparks.org/facilities/{id}` | partial | `https://api.nyc.apievangelist.com/nycgovparks.org/facilities/e4bd31b81862` |
| NYC Council | `GET /council.nyc.gov/districts` | partial | `https://api.nyc.apievangelist.com/council.nyc.gov/districts?limit=3` |
| NYC Council | `GET /council.nyc.gov/districts/{district}` | partial | `https://api.nyc.apievangelist.com/council.nyc.gov/districts/6` |
| NYC Board of Elections | `GET /vote.nyc/poll-sites` | partial | `https://api.nyc.apievangelist.com/vote.nyc/poll-sites?limit=3` |
| NYC Board of Elections | `GET /vote.nyc/poll-sites/{siteNumber}` | partial | `https://api.nyc.apievangelist.com/vote.nyc/poll-sites/Q0073` |
| NYC Board of Elections | `GET /vote.nyc/election-districts/{electionDistrict}` | partial | `https://api.nyc.apievangelist.com/vote.nyc/election-districts/23001` |
| NYC Buildings (DOB) | `GET /dob/buildings` | partial | `https://api.nyc.apievangelist.com/dob/buildings?limit=3` |
| NYC Buildings (DOB) | `GET /dob/buildings/{bin}` | partial | `https://api.nyc.apievangelist.com/dob/buildings/3153146` |
| NYC Buildings (DOB) | `GET /dob/buildings/{bin}/filings` | bound | `https://api.nyc.apievangelist.com/dob/buildings/3153146/filings?limit=3` |
| NYC Buildings (DOB) | `GET /dob/complaints` | bound | `https://api.nyc.apievangelist.com/dob/complaints?limit=3` |
| NYC Buildings (DOB) | `GET /dob/buildings/{bin}/certificate-of-occupancy` | bound | — |
| NYC Housing (HPD) | `GET /hpd/buildings` | bound | `https://api.nyc.apievangelist.com/hpd/buildings?limit=3` |
| NYC Housing (HPD) | `GET /hpd/buildings/{buildingId}` | bound | `https://api.nyc.apievangelist.com/hpd/buildings/3` |
| NYC Housing (HPD) | `GET /hpd/buildings/{buildingId}/violations` | bound | `https://api.nyc.apievangelist.com/hpd/buildings/3/violations?limit=3` |
| NYC Housing (HPD) | `GET /hpd/buildings/{buildingId}/complaints` | bound | `https://api.nyc.apievangelist.com/hpd/buildings/3/complaints?limit=3` |
| NYC Housing (HPD) | `GET /hpd/registrations` | partial | `https://api.nyc.apievangelist.com/hpd/registrations?limit=3` |
| NYC Transportation (DOT) | `GET /dot/bridges/{bin}` | bound | `https://api.nyc.apievangelist.com/dot/bridges/1065210` |
| NYC Sanitation (DSNY) | `GET /dsny/collection-schedule` | partial | — |
| NYC Sanitation (DSNY) | `GET /dsny/districts` | bound | `https://api.nyc.apievangelist.com/dsny/districts?limit=3` |
| NYC Sanitation (DSNY) | `GET /dsny/districts/{district}` | bound | `https://api.nyc.apievangelist.com/dsny/districts/BKN05` |
| NYC Sanitation (DSNY) | `GET /dsny/drop-off-sites` | partial | `https://api.nyc.apievangelist.com/dsny/drop-off-sites?limit=3` |
| NYC Sanitation (DSNY) | `GET /dsny/tonnage` | bound | `https://api.nyc.apievangelist.com/dsny/tonnage?limit=3` |
| NYC Taxi & Limousine (TLC) | `GET /tlc/trip-records/daily-totals` | bound | `https://api.nyc.apievangelist.com/tlc/trip-records/daily-totals?limit=3` |
| NYC Taxi & Limousine (TLC) | `GET /tlc/taxi-zones` | partial | `https://api.nyc.apievangelist.com/tlc/taxi-zones?limit=3` |
| NYC Taxi & Limousine (TLC) | `GET /tlc/taxi-zones/{locationId}` | bound | `https://api.nyc.apievangelist.com/tlc/taxi-zones/1` |
| NYC City Planning (DCP) | `GET /dcp/lots` | bound | `https://api.nyc.apievangelist.com/dcp/lots?limit=3` |
| NYC City Planning (DCP) | `GET /dcp/lots/{bbl}` | bound | `https://api.nyc.apievangelist.com/dcp/lots/4087790057` |
| NYC City Planning (DCP) | `GET /dcp/zoning-districts` | partial | `https://api.nyc.apievangelist.com/dcp/zoning-districts?limit=3` |
| NYC City Planning (DCP) | `GET /dcp/zoning-districts/{code}` | partial | `https://api.nyc.apievangelist.com/dcp/zoning-districts/R3-2` |
| NYC City Planning (DCP) | `GET /dcp/community-districts` | partial | `https://api.nyc.apievangelist.com/dcp/community-districts?limit=3` |
| NYC City Planning (DCP) | `GET /dcp/community-districts/{borocd}` | partial | `https://api.nyc.apievangelist.com/dcp/community-districts/313` |
| NYC City Planning (DCP) | `GET /dcp/ntas` | bound | `https://api.nyc.apievangelist.com/dcp/ntas?limit=3` |
| NYC City Planning (DCP) | `GET /dcp/ntas/{nta2020}` | bound | `https://api.nyc.apievangelist.com/dcp/ntas/BK0101` |
| NYC City Planning (DCP) | `GET /dcp/census-tracts/{geoid}` | bound | `https://api.nyc.apievangelist.com/dcp/census-tracts/36061000100` |
| NYC City Planning (DCP) | `GET /dcp/geocode` | partial | — |
| NYC Housing Authority (NYCHA) | `GET /nycha/developments/{tds}/addresses` | bound | `https://api.nyc.apievangelist.com/nycha/developments/180/addresses?limit=3` |
| NYC Housing Authority (NYCHA) | `GET /nycha/addresses` | bound | `https://api.nyc.apievangelist.com/nycha/addresses?limit=3` |
| Bronx Borough President | `GET /bronxbp/land-use-recommendations` | partial | `https://api.nyc.apievangelist.com/bronxbp/land-use-recommendations?limit=3` |
| Bronx Borough President | `GET /bronxbp/discretionary-funding-awards` | bound | `https://api.nyc.apievangelist.com/bronxbp/discretionary-funding-awards?limit=3` |
| Brooklyn Borough President | `GET /brooklynbp/appointments` | partial | `https://api.nyc.apievangelist.com/brooklynbp/appointments?limit=3` |
| NYC Standards & Appeals (BSA) | `GET /bsa/zoning-lots` | partial | `https://api.nyc.apievangelist.com/bsa/zoning-lots?limit=3` |
| NYC Community Boards | `GET /communityboards/lookup` | partial | — |
| NYC Community Boards | `GET /communityboards/profiles/{boroCD}` | partial | `https://api.nyc.apievangelist.com/communityboards/profiles/101` |
| City University of New York (CUNY) | `GET /cuny/colleges/baruch` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/bmcc` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/bmcc/degrees-granted` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/bmcc/employees` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/bmcc/enrollment` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/bmcc/enrollment-by-level` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/bmcc/programs` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/bmcc/research-datasets` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/bmcc/retention` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/bmcc/scholarship` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/bmcc/state-aid` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/bronx-cc` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/brooklyn` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/ccny` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/city-tech` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/csi` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/graduate-center` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/guttman` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/hostos` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/hunter` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/john-jay` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/journalism` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/kingsborough` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/kingsborough/degrees-granted` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/kingsborough/employees` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/kingsborough/enrollment` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/kingsborough/enrollment-by-level` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/kingsborough/programs` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/kingsborough/research-datasets` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/kingsborough/retention` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/kingsborough/scholarship` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/kingsborough/state-aid` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/labor-urban` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/laguardia` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/law` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/lehman` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/macaulay` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/medgar-evers` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/medicine` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/public-health` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/queens` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/queensborough` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/queensborough/degrees-granted` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/queensborough/employees` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/queensborough/enrollment` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/queensborough/enrollment-by-level` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/queensborough/programs` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/queensborough/research-datasets` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/queensborough/retention` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/queensborough/scholarship` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/queensborough/state-aid` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/sps` | bound | — |
| City University of New York (CUNY) | `GET /cuny/colleges/york` | bound | — |
| NYC Citywide Admin Services (DCAS) | `GET /dcas/buildings` | partial | `https://api.nyc.apievangelist.com/dcas/buildings?limit=3` |
| NYC Homeless Services (DHS) | `GET /dhs/facilities/{buildingId}` | partial | `https://api.nyc.apievangelist.com/dhs/facilities/35594` |
| NYC Finance (DOF) | `GET /dof/property/valuations` | bound | `https://api.nyc.apievangelist.com/dof/property/valuations?limit=3` |
| NYC Finance (DOF) | `GET /dof/property/valuations/{bbl}` | bound | `https://api.nyc.apievangelist.com/dof/property/valuations/5000010010` |
| NYC Finance (DOF) | `GET /dof/property/valuations/{bbl}/exemptions` | bound | `https://api.nyc.apievangelist.com/dof/property/valuations/5000010010/exemptions?limit=3` |
| NYC Finance (DOF) | `GET /dof/property/exemptions` | bound | `https://api.nyc.apievangelist.com/dof/property/exemptions?limit=3` |
| NYC Finance (DOF) | `GET /dof/property/tax-bills` | bound | `https://api.nyc.apievangelist.com/dof/property/tax-bills?limit=3` |
| NYC Finance (DOF) | `GET /dof/property/tax-bills/{bbl}` | bound | `https://api.nyc.apievangelist.com/dof/property/tax-bills/1000010010` |
| NYC Probation (DOP) | `GET /dop/metrics/annual` | bound | `https://api.nyc.apievangelist.com/dop/metrics/annual?limit=3` |
| NYC Youth & Community Dev (DYCD) | `GET /dycd/participant-demographics` | bound | `https://api.nyc.apievangelist.com/dycd/participant-demographics?limit=3` |
| NYC Economic Development (EDC) | `GET /edc/properties/{assetId}` | partial | `https://api.nyc.apievangelist.com/edc/properties/3070710130` |
| NYC Economic Development (EDC) | `GET /edc/wired-buildings` | partial | `https://api.nyc.apievangelist.com/edc/wired-buildings?limit=3` |
| NYC End Domestic & Gender-Based Violence (ENDGBV) | `GET /endgbv/family-justice-centers/{fjcId}` | partial | `https://api.nyc.apievangelist.com/endgbv/family-justice-centers/4458616` |
| NYC End Domestic & Gender-Based Violence (ENDGBV) | `GET /endgbv/indicators` | partial | `https://api.nyc.apievangelist.com/endgbv/indicators?limit=3` |
| NYC Fire (FDNY) | `GET /fdny/firehouses/{bin}` | bound | `https://api.nyc.apievangelist.com/fdny/firehouses/1000867` |
| NYC Housing Development Corp (HDC) | `GET /hdc/developments/{bbl}` | partial | `https://api.nyc.apievangelist.com/hdc/developments/2030880022` |
| NYC Health + Hospitals | `GET /hhc/facilities/{facilityId}` | partial | `https://api.nyc.apievangelist.com/hhc/facilities/000961f714aac4560e19d13dc1398a79` |
| NYC Landmarks (LPC) | `GET /lpc/landmarks` | bound | `https://api.nyc.apievangelist.com/lpc/landmarks?limit=3` |
| NYC Landmarks (LPC) | `GET /lpc/landmarks/{lpNumber}` | bound | `https://api.nyc.apievangelist.com/lpc/landmarks/LP-00656` |
| NYC Landmarks (LPC) | `GET /lpc/landmarks/{lpNumber}/buildings` | partial | `https://api.nyc.apievangelist.com/lpc/landmarks/LP-00656/buildings?limit=3` |
| NYC Landmarks (LPC) | `GET /lpc/buildings` | bound | `https://api.nyc.apievangelist.com/lpc/buildings?limit=3` |
| NYC Landmarks (LPC) | `GET /lpc/historic-districts` | bound | `https://api.nyc.apievangelist.com/lpc/historic-districts?limit=3` |
| NYC Landmarks (LPC) | `GET /lpc/violations` | bound | `https://api.nyc.apievangelist.com/lpc/violations?limit=3` |
| Manhattan Borough President | `GET /manhattanbp/community-boards/{district}` | bound | `https://api.nyc.apievangelist.com/manhattanbp/community-boards/109` |
| Manhattan Borough President | `GET /manhattanbp/appointments` | bound | `https://api.nyc.apievangelist.com/manhattanbp/appointments?limit=3` |
| NYC Climate & Environmental Justice (MOCEJ) | `GET /mocej/building-benchmarks` | bound | `https://api.nyc.apievangelist.com/mocej/building-benchmarks?limit=3` |
| NYC Climate & Environmental Justice (MOCEJ) | `GET /mocej/building-benchmarks/{bbl}` | bound | `https://api.nyc.apievangelist.com/mocej/building-benchmarks/1009970029?limit=3` |
| NYC Media & Entertainment (MOME) | `GET /mome/film-permits/{eventId}/locations` | partial | `https://api.nyc.apievangelist.com/mome/film-permits/856670/locations?limit=3` |
| NYC Media & Entertainment (MOME) | `GET /mome/screen-activity` | partial | `https://api.nyc.apievangelist.com/mome/screen-activity?limit=3` |
| NYC Emergency Management (NYCEM) | `GET /nycem/evacuation-zones` | bound | `https://api.nyc.apievangelist.com/nycem/evacuation-zones?limit=3` |
| NYC Emergency Management (NYCEM) | `GET /nycem/evacuation-centers` | bound | `https://api.nyc.apievangelist.com/nycem/evacuation-centers?limit=3` |
| New York Public Library (NYPL) | `GET /nypl/branches` | partial | `https://api.nyc.apievangelist.com/nypl/branches?limit=3` |
| New York Public Library (NYPL) | `GET /nypl/branches/{slug}` | partial | `https://api.nyc.apievangelist.com/nypl/branches/morrisania-library` |
| NYC Community Safety (OCS) | `GET /ocs/locations` | partial | `https://api.nyc.apievangelist.com/ocs/locations?limit=3` |
| NYC Community Safety (OCS) | `GET /ocs/locations/{locationId}` | partial | — |
| NYC Mayor's Office of Operations (OPS) | `GET /ops/facility-inspections` | bound | `https://api.nyc.apievangelist.com/ops/facility-inspections?limit=3` |
| NYC Technology & Innovation (OTI) | `GET /oti/geo/search` | partial | — |
| Queens Borough President | `GET /queensbp/land-use-recommendations` | partial | `https://api.nyc.apievangelist.com/queensbp/land-use-recommendations?limit=3` |
| NYC Small Business Services (SBS) | `GET /sbs/business-improvement-districts` | bound | `https://api.nyc.apievangelist.com/sbs/business-improvement-districts?limit=3` |
| NYC Small Business Services (SBS) | `GET /sbs/business-improvement-districts/{orgId}` | bound | `https://api.nyc.apievangelist.com/sbs/business-improvement-districts/69` |
| NYC Small Business Services (SBS) | `GET /sbs/service-locations` | bound | `https://api.nyc.apievangelist.com/sbs/service-locations?limit=3` |
| NYC School Construction Authority (SCA) | `GET /sca/capital-projects/{buildingId}` | bound | `https://api.nyc.apievangelist.com/sca/capital-projects/M015` |
| Staten Island Borough President | `GET /statenislandbp/land-use-recommendations` | partial | `https://api.nyc.apievangelist.com/statenislandbp/land-use-recommendations?limit=3` |
| NYC Tax Commission | `GET /taxcommission/properties` | bound | `https://api.nyc.apievangelist.com/taxcommission/properties?limit=3` |
| NYC Tax Commission | `GET /taxcommission/properties/{bbl}` | bound | `https://api.nyc.apievangelist.com/taxcommission/properties/5000010010` |

### Not live

15 read operations have no public dataset behind them and do not answer.

## When the operations don't cover it: the raw datasets

Underneath the operations is the cache itself: every NYC Open Data dataset these agencies publish and every table they post outside Open Data with more than 10 rows (`fruit.<agency>.<table>`), synced weekly and served as stored. Use it when no operation above answers the question.

1. Find the dataset: `GET https://api.nyc.apievangelist.com/datasets?domain=<agency>&q=<words>` (no key needed). Add `kind=opendata` or `kind=fruit` to narrow it.
2. Read its shape before querying: `GET https://api.nyc.apievangelist.com/datasets/<id>/schema` (no key). Column names are the source's, not the designed ones; `title` holds the original label.
3. Read rows: `GET https://api.nyc.apievangelist.com/datasets/<id>?<column>=<exact value>&fields=a,b&order=-col&limit=25`. Filters are exact matches on stored values; fruit values are all text. On datasets over 10 million rows only the sorted column filters (a 400 names it); page those without filters otherwise. For places, `bbox=minLon,minLat,maxLon,maxLat` or `near=lat,lon&radius=<meters, up to 2000>` work on any dataset with a geometry or latitude/longitude column (nearest first, each row with `distance_m`).
4. Tell the person which dataset and which weekly snapshot (`meta.snapshot`) the answer came from, and link `meta.source`. A raw dataset is not a designed resource: say so when its columns are ambiguous, and never present a guess as the agency's record.

### Datasets by agency (1,334 Open Data · 483 fruit)

| Agency | Open Data | Fruit tables | Catalog |
|---|---|---|---|
| NYC Parks & Recreation | 158 | 25 | `https://api.nyc.apievangelist.com/datasets?domain=nycgovparks.org` |
| NYC Council | 12 | 9 | `https://api.nyc.apievangelist.com/datasets?domain=council.nyc.gov` |
| NYC Board of Elections | 3 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=vote.nyc` |
| NYC Buildings (DOB) | 45 | 25 | `https://api.nyc.apievangelist.com/datasets?domain=dob` |
| NYC Housing (HPD) | 46 | 40 | `https://api.nyc.apievangelist.com/datasets?domain=hpd` |
| NYC Transportation (DOT) | 184 | 24 | `https://api.nyc.apievangelist.com/datasets?domain=dot` |
| NYC Sanitation (DSNY) | 35 | 51 | `https://api.nyc.apievangelist.com/datasets?domain=dsny` |
| NYC Taxi & Limousine (TLC) | 82 | 5 | `https://api.nyc.apievangelist.com/datasets?domain=tlc` |
| NYC City Planning (DCP) | 102 | 41 | `https://api.nyc.apievangelist.com/datasets?domain=dcp` |
| NYC Housing Authority (NYCHA) | 20 | 3 | `https://api.nyc.apievangelist.com/datasets?domain=nycha` |
| Bronx Borough President | 3 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=bronxbp` |
| Brooklyn Borough President | 21 | 3 | `https://api.nyc.apievangelist.com/datasets?domain=brooklynbp` |
| NYC Standards & Appeals (BSA) | 3 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=bsa` |
| NYC Community Boards | 17 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=communityboards` |
| City University of New York (CUNY) | 8 | 4 | `https://api.nyc.apievangelist.com/datasets?domain=cuny` |
| NYC Citywide Admin Services (DCAS) | 30 | 1 | `https://api.nyc.apievangelist.com/datasets?domain=dcas` |
| NYC Homeless Services (DHS) | 24 | 24 | `https://api.nyc.apievangelist.com/datasets?domain=dhs` |
| NYC Finance (DOF) | 126 | 148 | `https://api.nyc.apievangelist.com/datasets?domain=dof` |
| NYC Probation (DOP) | 18 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=dop` |
| NYC Youth & Community Dev (DYCD) | 14 | 4 | `https://api.nyc.apievangelist.com/datasets?domain=dycd` |
| NYC Economic Development (EDC) | 7 | 13 | `https://api.nyc.apievangelist.com/datasets?domain=edc` |
| NYC End Domestic & Gender-Based Violence (ENDGBV) | 28 | 1 | `https://api.nyc.apievangelist.com/datasets?domain=endgbv` |
| NYC Fire (FDNY) | 16 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=fdny` |
| NYC Housing Development Corp (HDC) | 2 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=hdc` |
| NYC Health + Hospitals | 1 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=hhc` |
| NYC Landmarks (LPC) | 10 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=lpc` |
| Manhattan Borough President | 22 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=manhattanbp` |
| NYC Climate & Environmental Justice (MOCEJ) | 32 | 10 | `https://api.nyc.apievangelist.com/datasets?domain=mocej` |
| NYC Media & Entertainment (MOME) | 6 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=mome` |
| NYC Emergency Management (NYCEM) | 11 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=nycem` |
| New York Public Library (NYPL) | 6 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=nypl` |
| NYC Medical Examiner (OCME) | 1 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=ocme` |
| NYC Community Safety (OCS) | 6 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=ocs` |
| NYC Mayor's Office of Operations (OPS) | 41 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=ops` |
| NYC Technology & Innovation (OTI) | 115 | 33 | `https://api.nyc.apievangelist.com/datasets?domain=oti` |
| Queens Borough President | 4 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=queensbp` |
| Queens District Attorney | 0 | 9 | `https://api.nyc.apievangelist.com/datasets?domain=queensda` |
| NYC Small Business Services (SBS) | 27 | 2 | `https://api.nyc.apievangelist.com/datasets?domain=sbs` |
| NYC School Construction Authority (SCA) | 43 | 8 | `https://api.nyc.apievangelist.com/datasets?domain=sca` |
| Staten Island Borough President | 2 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=statenislandbp` |
| NYC Tax Commission | 3 | 0 | `https://api.nyc.apievangelist.com/datasets?domain=taxcommission` |

## Agencies

- [Bronx Borough President](https://nyc.apievangelist.com/bronxbp/)
- [Brooklyn Borough President](https://nyc.apievangelist.com/brooklynbp/)
- [NYC Standards & Appeals (BSA)](https://nyc.apievangelist.com/bsa/)
- [NYC Community Boards](https://nyc.apievangelist.com/communityboards/)
- [NYC Council](https://nyc.apievangelist.com/council.nyc.gov/)
- [City University of New York (CUNY)](https://nyc.apievangelist.com/cuny/)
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
*Agent Skill over the live [NYC API](https://nyc.apievangelist.com/api/) · [all skills](https://nyc.apievangelist.com/experience/skills/index.json) · [experience.html](https://nyc.apievangelist.com/experience.html)*
