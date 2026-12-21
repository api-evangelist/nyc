# Search city data and records

*Common government process — Know · Read · data.* Part of the [NYC Programmable City](https://nyc.apievangelist.com/experience.html) experience layer.

**Search and read the city's open records and datasets — filings, permits, violations, licenses, budgets, contracts, results — the read surface across all 67 agencies.**

## When to use

The question needs facts from a city dataset or record. Pick the owning agency's search/get tools and return the records.

## What it orchestrates

This skill spans **79 agencies** and **623 designed operations**, **390** of them live. It resolves the right agency for the task, then calls that agency's REST operations on the live NYC API — anchoring any location on the [nyc-commons](https://nyc.apievangelist.com/commons.html) geography spine (`bbl`, `bin`, `borough` are the same keys across agencies).

## Call it

Every operation below answers live at `https://api.nyc.apievangelist.com`, read-only, from a weekly mirror of NYC Open Data, in the designed shape (`{data, meta, links}`; errors are RFC 9457 problem details). Get a free key at https://api.nyc.apievangelist.com/keys (GitHub sign-in; 1 call a second, 1,000 a day) and send it as `x-api-key`. `GET https://api.nyc.apievangelist.com/` lists the agencies and `GET https://api.nyc.apievangelist.com/<agency>` its routes, no key needed. Page with `limit` (up to 1,000) and follow `links.next`. A `partial` operation returns null for fields no public dataset holds; never fill them in.

```
curl -H "x-api-key: $NYC_API_KEY" "https://api.nyc.apievangelist.com<route>"
```

### Live operations (390)

| Agency | Route | Binding | Tested example |
|---|---|---|---|
| NYC Parks & Recreation | `GET /nycgovparks.org/facilities` | partial | `https://api.nyc.apievangelist.com/nycgovparks.org/facilities?limit=3` |
| NYC Parks & Recreation | `GET /nycgovparks.org/events` | partial | `https://api.nyc.apievangelist.com/nycgovparks.org/events?limit=3` |
| NYC Parks & Recreation | `GET /nycgovparks.org/events/{eventId}` | partial | `https://api.nyc.apievangelist.com/nycgovparks.org/events/2324944` |
| NYC Parks & Recreation | `GET /nycgovparks.org/monuments` | bound | `https://api.nyc.apievangelist.com/nycgovparks.org/monuments?limit=3` |
| NYC Parks & Recreation | `GET /nycgovparks.org/monuments/{id}` | bound | `https://api.nyc.apievangelist.com/nycgovparks.org/monuments/2270` |
| NYC Parks & Recreation | `GET /nycgovparks.org/trees` | bound | `https://api.nyc.apievangelist.com/nycgovparks.org/trees?limit=3` |
| NYC Parks & Recreation | `GET /nycgovparks.org/trees/{treeId}` | bound | `https://api.nyc.apievangelist.com/nycgovparks.org/trees/180683` |
| NYC Parks & Recreation | `GET /nycgovparks.org/capital-projects` | bound | `https://api.nyc.apievangelist.com/nycgovparks.org/capital-projects?limit=3` |
| NYC Public Schools (DOE) | `GET /schools.nyc.gov/schools` | partial | `https://api.nyc.apievangelist.com/schools.nyc.gov/schools?limit=3` |
| NYC Public Schools (DOE) | `GET /schools.nyc.gov/schools/{dbn}` | partial | `https://api.nyc.apievangelist.com/schools.nyc.gov/schools/15K001` |
| NYC Public Schools (DOE) | `GET /schools.nyc.gov/schools/{dbn}/demographics` | bound | `https://api.nyc.apievangelist.com/schools.nyc.gov/schools/15K001/demographics?limit=3` |
| NYC Public Schools (DOE) | `GET /schools.nyc.gov/schools/{dbn}/test-results` | bound | `https://api.nyc.apievangelist.com/schools.nyc.gov/schools/15K001/test-results?limit=3` |
| NYC Public Schools (DOE) | `GET /schools.nyc.gov/demographics` | bound | `https://api.nyc.apievangelist.com/schools.nyc.gov/demographics?limit=3` |
| NYC Public Schools (DOE) | `GET /schools.nyc.gov/test-results` | bound | `https://api.nyc.apievangelist.com/schools.nyc.gov/test-results?limit=3` |
| NYC Council | `GET /council.nyc.gov/members` | partial | `https://api.nyc.apievangelist.com/council.nyc.gov/members?limit=3` |
| NYC Council | `GET /council.nyc.gov/members/{councilMemberId}` | partial | `https://api.nyc.apievangelist.com/council.nyc.gov/members/5259` |
| NYC Council | `GET /council.nyc.gov/members/{councilMemberId}/legislation` | partial | `https://api.nyc.apievangelist.com/council.nyc.gov/members/5259/legislation?limit=3` |
| NYC Council | `GET /council.nyc.gov/committees` | partial | `https://api.nyc.apievangelist.com/council.nyc.gov/committees?limit=3` |
| NYC Council | `GET /council.nyc.gov/committees/{id}` | partial | `https://api.nyc.apievangelist.com/council.nyc.gov/committees/10` |
| NYC Council | `GET /council.nyc.gov/legislation` | partial | `https://api.nyc.apievangelist.com/council.nyc.gov/legislation?limit=3` |
| NYC Council | `GET /council.nyc.gov/legislation/{fileNumber}` | partial | `https://api.nyc.apievangelist.com/council.nyc.gov/legislation/Int%200719-2008` |
| NYC Council | `GET /council.nyc.gov/meetings` | partial | `https://api.nyc.apievangelist.com/council.nyc.gov/meetings?limit=3` |
| NYC Council | `GET /council.nyc.gov/meetings/{eventId}` | partial | `https://api.nyc.apievangelist.com/council.nyc.gov/meetings/21297` |
| NYC Council | `GET /council.nyc.gov/discretionary-funding` | partial | `https://api.nyc.apievangelist.com/council.nyc.gov/discretionary-funding?limit=3` |
| NYC311 | `GET /nyc311/services` | partial | `https://api.nyc.apievangelist.com/nyc311/services?limit=3` |
| NYC311 | `GET /nyc311/requests` | bound | `https://api.nyc.apievangelist.com/nyc311/requests?limit=3` |
| NYC311 | `GET /nyc311/agencies` | bound | `https://api.nyc.apievangelist.com/nyc311/agencies?limit=3` |
| NYC Buildings (DOB) | `GET /dob/filings` | bound | `https://api.nyc.apievangelist.com/dob/filings?limit=3` |
| NYC Buildings (DOB) | `GET /dob/filings/{jobNumber}` | bound | `https://api.nyc.apievangelist.com/dob/filings/301776291` |
| NYC Buildings (DOB) | `GET /dob/permits` | bound | `https://api.nyc.apievangelist.com/dob/permits?limit=3` |
| NYC Buildings (DOB) | `GET /dob/permits/{permitId}` | bound | `https://api.nyc.apievangelist.com/dob/permits/3765466` |
| NYC Buildings (DOB) | `GET /dob/violations` | bound | `https://api.nyc.apievangelist.com/dob/violations?limit=3` |
| NYC Buildings (DOB) | `GET /dob/violations/{violationNumber}` | bound | `https://api.nyc.apievangelist.com/dob/violations/1391F%2F03` |
| NYC Buildings (DOB) | `GET /dob/complaints/{complaintNumber}` | bound | `https://api.nyc.apievangelist.com/dob/complaints/1552336` |
| NYC Buildings (DOB) | `GET /dob/certificates-of-occupancy` | bound | `https://api.nyc.apievangelist.com/dob/certificates-of-occupancy?limit=3` |
| NYC Housing (HPD) | `GET /hpd/violations` | bound | `https://api.nyc.apievangelist.com/hpd/violations?limit=3` |
| NYC Housing (HPD) | `GET /hpd/violations/{violationId}` | bound | `https://api.nyc.apievangelist.com/hpd/violations/10000000` |
| NYC Housing (HPD) | `GET /hpd/complaints` | bound | `https://api.nyc.apievangelist.com/hpd/complaints?limit=3` |
| NYC Housing (HPD) | `GET /hpd/complaints/{complaintId}` | bound | `https://api.nyc.apievangelist.com/hpd/complaints/8206660` |
| NYC Housing (HPD) | `GET /hpd/registrations/{registrationId}` | partial | `https://api.nyc.apievangelist.com/hpd/registrations/138953` |
| NYC Housing (HPD) | `GET /hpd/litigation` | bound | `https://api.nyc.apievangelist.com/hpd/litigation?limit=3` |
| NYC Housing (HPD) | `GET /hpd/litigation/{litigationId}` | bound | `https://api.nyc.apievangelist.com/hpd/litigation/42481` |
| NYC Housing (HPD) | `GET /hpd/affordable-housing-projects` | bound | `https://api.nyc.apievangelist.com/hpd/affordable-housing-projects?limit=3` |
| NYC Housing (HPD) | `GET /hpd/affordable-housing-projects/{projectId}` | bound | `https://api.nyc.apievangelist.com/hpd/affordable-housing-projects/68872` |
| NYC Transportation (DOT) | `GET /dot/bike-routes` | bound | `https://api.nyc.apievangelist.com/dot/bike-routes?limit=3` |
| NYC Transportation (DOT) | `GET /dot/bike-routes/{bikeId}` | bound | `https://api.nyc.apievangelist.com/dot/bike-routes/4` |
| NYC Transportation (DOT) | `GET /dot/traffic-signals` | partial | `https://api.nyc.apievangelist.com/dot/traffic-signals?limit=3` |
| NYC Transportation (DOT) | `GET /dot/traffic-signals/{signalId}` | partial | `https://api.nyc.apievangelist.com/dot/traffic-signals/49aacf70b70c` |
| NYC Transportation (DOT) | `GET /dot/parking-regulations` | bound | `https://api.nyc.apievangelist.com/dot/parking-regulations?limit=3` |
| NYC Transportation (DOT) | `GET /dot/speed-humps` | bound | `https://api.nyc.apievangelist.com/dot/speed-humps?limit=3` |
| NYC Transportation (DOT) | `GET /dot/plazas` | bound | `https://api.nyc.apievangelist.com/dot/plazas?limit=3` |
| NYC Transportation (DOT) | `GET /dot/plazas/{objectId}` | bound | `https://api.nyc.apievangelist.com/dot/plazas/1` |
| NYC Transportation (DOT) | `GET /dot/bridges` | bound | `https://api.nyc.apievangelist.com/dot/bridges?limit=3` |
| NYC Transportation (DOT) | `GET /dot/street-work-permits` | bound | `https://api.nyc.apievangelist.com/dot/street-work-permits?limit=3` |
| NYC Transportation (DOT) | `GET /dot/street-work-permits/{permitNumber}` | bound | `https://api.nyc.apievangelist.com/dot/street-work-permits/B002022262A04` |
| NYC Health (DOHMH) | `GET /dohmh/food-establishments` | bound | `https://api.nyc.apievangelist.com/dohmh/food-establishments?limit=3` |
| NYC Health (DOHMH) | `GET /dohmh/food-establishments/{camis}` | bound | `https://api.nyc.apievangelist.com/dohmh/food-establishments/50109998` |
| NYC Health (DOHMH) | `GET /dohmh/food-establishments/{camis}/inspections` | bound | `https://api.nyc.apievangelist.com/dohmh/food-establishments/50109998/inspections?limit=3` |
| NYC Health (DOHMH) | `GET /dohmh/inspections` | bound | `https://api.nyc.apievangelist.com/dohmh/inspections?limit=3` |
| NYC Health (DOHMH) | `GET /dohmh/rodent-inspections` | partial | `https://api.nyc.apievangelist.com/dohmh/rodent-inspections?limit=3` |
| NYC Health (DOHMH) | `GET /dohmh/childcare-centers` | partial | `https://api.nyc.apievangelist.com/dohmh/childcare-centers?limit=3` |
| NYC Health (DOHMH) | `GET /dohmh/childcare-centers/{dcId}` | partial | `https://api.nyc.apievangelist.com/dohmh/childcare-centers/DC1000` |
| NYC Health (DOHMH) | `GET /dohmh/health-facilities` | partial | `https://api.nyc.apievangelist.com/dohmh/health-facilities?limit=3` |
| NYC Health (DOHMH) | `GET /dohmh/complaints` | bound | `https://api.nyc.apievangelist.com/dohmh/complaints?limit=3` |
| NYC Sanitation (DSNY) | `GET /dsny/drop-off-sites/{siteId}` | partial | `https://api.nyc.apievangelist.com/dsny/drop-off-sites/13205` |
| NYC Sanitation (DSNY) | `GET /dsny/litter-baskets` | partial | `https://api.nyc.apievangelist.com/dsny/litter-baskets?limit=3` |
| NYC Sanitation (DSNY) | `GET /dsny/litter-baskets/{basketId}` | partial | `https://api.nyc.apievangelist.com/dsny/litter-baskets/20620061` |
| NYPD | `GET /nypd/complaints` | bound | `https://api.nyc.apievangelist.com/nypd/complaints?limit=3` |
| NYPD | `GET /nypd/complaints/{complaintNumber}` | bound | `https://api.nyc.apievangelist.com/nypd/complaints/16784525` |
| NYPD | `GET /nypd/arrests` | bound | `https://api.nyc.apievangelist.com/nypd/arrests?limit=3` |
| NYPD | `GET /nypd/arrests/{arrestKey}` | bound | `https://api.nyc.apievangelist.com/nypd/arrests/279746974` |
| NYPD | `GET /nypd/shooting-incidents` | partial | `https://api.nyc.apievangelist.com/nypd/shooting-incidents?limit=3` |
| NYPD | `GET /nypd/shooting-incidents/{incidentKey}` | partial | `https://api.nyc.apievangelist.com/nypd/shooting-incidents/212200405` |
| NYPD | `GET /nypd/precincts` | partial | `https://api.nyc.apievangelist.com/nypd/precincts?limit=3` |
| NYPD | `GET /nypd/precincts/{precinct}` | partial | `https://api.nyc.apievangelist.com/nypd/precincts/79` |
| NYPD | `GET /nypd/officers` | partial | `https://api.nyc.apievangelist.com/nypd/officers?limit=3` |
| NYPD | `GET /nypd/officers/{profileId}` | partial | `https://api.nyc.apievangelist.com/nypd/officers/6987f1b2-2019-42b8-bff6-3f2cabdc585c` |
| NYC Taxi & Limousine (TLC) | `GET /tlc/trip-records` | partial | `https://api.nyc.apievangelist.com/tlc/trip-records?limit=3` |
| NYC Taxi & Limousine (TLC) | `GET /tlc/vehicles` | bound | `https://api.nyc.apievangelist.com/tlc/vehicles?limit=3` |
| NYC Taxi & Limousine (TLC) | `GET /tlc/vehicles/{licenseNumber}` | bound | `https://api.nyc.apievangelist.com/tlc/vehicles/5066089` |
| NYC Taxi & Limousine (TLC) | `GET /tlc/drivers` | bound | `https://api.nyc.apievangelist.com/tlc/drivers?limit=3` |
| NYC Taxi & Limousine (TLC) | `GET /tlc/drivers/{licenseNumber}` | bound | `https://api.nyc.apievangelist.com/tlc/drivers/6065464` |
| NYC Taxi & Limousine (TLC) | `GET /tlc/bases` | partial | `https://api.nyc.apievangelist.com/tlc/bases?limit=3` |
| NYC Taxi & Limousine (TLC) | `GET /tlc/bases/{baseNumber}` | bound | `https://api.nyc.apievangelist.com/tlc/bases/B00256` |
| NYC Taxi & Limousine (TLC) | `GET /tlc/inspections` | bound | `https://api.nyc.apievangelist.com/tlc/inspections?limit=3` |
| NYC Taxi & Limousine (TLC) | `GET /tlc/license-applications` | partial | `https://api.nyc.apievangelist.com/tlc/license-applications?limit=3` |
| NYC City Planning (DCP) | `GET /dcp/land-use-applications` | partial | `https://api.nyc.apievangelist.com/dcp/land-use-applications?limit=3` |
| NYC City Planning (DCP) | `GET /dcp/land-use-applications/{ulurpNumber}` | partial | `https://api.nyc.apievangelist.com/dcp/land-use-applications/N190534HIM` |
| NYC Comptroller | `GET /comptroller.nyc.gov/audits` | bound | `https://api.nyc.apievangelist.com/comptroller.nyc.gov/audits?limit=3` |
| NYC Comptroller | `GET /comptroller.nyc.gov/audits/{auditNo}` | bound | `https://api.nyc.apievangelist.com/comptroller.nyc.gov/audits/MG16-107A` |
| NYC Comptroller | `GET /comptroller.nyc.gov/claims` | bound | `https://api.nyc.apievangelist.com/comptroller.nyc.gov/claims?limit=3` |
| NYC Comptroller | `GET /comptroller.nyc.gov/pension-holdings` | bound | `https://api.nyc.apievangelist.com/comptroller.nyc.gov/pension-holdings?limit=3` |
| NYC Housing Authority (NYCHA) | `GET /nycha/developments` | bound | `https://api.nyc.apievangelist.com/nycha/developments?limit=3` |
| NYC Housing Authority (NYCHA) | `GET /nycha/developments/{tds}` | bound | `https://api.nyc.apievangelist.com/nycha/developments/180` |
| NYC Housing Authority (NYCHA) | `GET /nycha/facilities` | partial | `https://api.nyc.apievangelist.com/nycha/facilities?limit=3` |
| NYC Housing Authority (NYCHA) | `GET /nycha/utility-consumption` | bound | `https://api.nyc.apievangelist.com/nycha/utility-consumption?limit=3` |
| NYC Housing Authority (NYCHA) | `GET /nycha/resident-statistics` | partial | `https://api.nyc.apievangelist.com/nycha/resident-statistics?limit=3` |
| NYC Children's Services (ACS) | `GET /acs/providers` | partial | `https://api.nyc.apievangelist.com/acs/providers?limit=3` |
| NYC Children's Services (ACS) | `GET /acs/providers/{programCode}` | partial | `https://api.nyc.apievangelist.com/acs/providers/01dcbc85c1ff91532be2ec447d98ba7b` |
| NYC Children's Services (ACS) | `GET /acs/child-welfare-indicators` | partial | `https://api.nyc.apievangelist.com/acs/child-welfare-indicators?limit=3` |
| NYC Children's Services (ACS) | `GET /acs/foster-care-statistics` | partial | `https://api.nyc.apievangelist.com/acs/foster-care-statistics?limit=3` |
| NYC Children's Services (ACS) | `GET /acs/juvenile-justice-statistics` | partial | `https://api.nyc.apievangelist.com/acs/juvenile-justice-statistics?limit=3` |
| NYC Business Integrity Commission (BIC) | `GET /bic/licensees` | partial | `https://api.nyc.apievangelist.com/bic/licensees?limit=3` |
| NYC Business Integrity Commission (BIC) | `GET /bic/licensees/{bicNumber}` | bound | `https://api.nyc.apievangelist.com/bic/licensees/BIC-2766` |
| NYC Business Integrity Commission (BIC) | `GET /bic/licensees/{bicNumber}/vehicles` | bound | `https://api.nyc.apievangelist.com/bic/licensees/BIC-2766/vehicles?limit=3` |
| NYC Business Integrity Commission (BIC) | `GET /bic/registrants` | bound | `https://api.nyc.apievangelist.com/bic/registrants?limit=3` |
| NYC Business Integrity Commission (BIC) | `GET /bic/market-businesses` | bound | `https://api.nyc.apievangelist.com/bic/market-businesses?limit=3` |
| NYC Business Integrity Commission (BIC) | `GET /bic/vehicles` | bound | `https://api.nyc.apievangelist.com/bic/vehicles?limit=3` |
| NYC Business Integrity Commission (BIC) | `GET /bic/violations` | bound | `https://api.nyc.apievangelist.com/bic/violations?limit=3` |
| NYC Business Integrity Commission (BIC) | `GET /bic/violations/{violationNumber}` | bound | `https://api.nyc.apievangelist.com/bic/violations/TWC-222171` |
| NYC Business Integrity Commission (BIC) | `GET /bic/complaints` | bound | `https://api.nyc.apievangelist.com/bic/complaints?limit=3` |
| NYC Business Integrity Commission (BIC) | `GET /bic/applications` | partial | `https://api.nyc.apievangelist.com/bic/applications?limit=3` |
| Brooklyn Public Library (BPL) | `GET /bklynlibrary/branches` | partial | `https://api.nyc.apievangelist.com/bklynlibrary/branches?limit=3` |
| Brooklyn Public Library (BPL) | `GET /bklynlibrary/branches/{branchId}` | partial | `https://api.nyc.apievangelist.com/bklynlibrary/branches/06994ae1765308adf812985cb2204b7d` |
| Bronx Borough President | `GET /bronxbp/land-use-recommendations/{applicationId}` | partial | `https://api.nyc.apievangelist.com/bronxbp/land-use-recommendations/2026X0354` |
| Bronx Borough President | `GET /bronxbp/community-board-appointments` | bound | `https://api.nyc.apievangelist.com/bronxbp/community-board-appointments?limit=3` |
| Brooklyn Borough President | `GET /brooklynbp/land-use-recommendations` | bound | `https://api.nyc.apievangelist.com/brooklynbp/land-use-recommendations?limit=3` |
| Brooklyn Borough President | `GET /brooklynbp/land-use-recommendations/{ulurpNumber}` | bound | `https://api.nyc.apievangelist.com/brooklynbp/land-use-recommendations/190409%20HAK` |
| Brooklyn Borough President | `GET /brooklynbp/community-boards` | bound | `https://api.nyc.apievangelist.com/brooklynbp/community-boards?limit=3` |
| Brooklyn Borough President | `GET /brooklynbp/community-boards/{boardNumber}` | bound | `https://api.nyc.apievangelist.com/brooklynbp/community-boards/Community%20Board%201` |
| Brooklyn Borough President | `GET /brooklynbp/funding-awards` | partial | `https://api.nyc.apievangelist.com/brooklynbp/funding-awards?limit=3` |
| Brooklyn Borough President | `GET /brooklynbp/reports` | partial | `https://api.nyc.apievangelist.com/brooklynbp/reports?limit=3` |
| NYC Standards & Appeals (BSA) | `GET /bsa/applications` | bound | `https://api.nyc.apievangelist.com/bsa/applications?limit=3` |
| NYC Standards & Appeals (BSA) | `GET /bsa/applications/{calendar}` | bound | `https://api.nyc.apievangelist.com/bsa/applications/467-58-BZIV` |
| NYC Standards & Appeals (BSA) | `GET /bsa/applications/{calendar}/resolution` | partial | `https://api.nyc.apievangelist.com/bsa/applications/467-58-BZIV/resolution` |
| NYC Standards & Appeals (BSA) | `GET /bsa/resolutions` | partial | `https://api.nyc.apievangelist.com/bsa/resolutions?limit=3` |
| NYC Standards & Appeals (BSA) | `GET /bsa/pre-application-meetings` | bound | `https://api.nyc.apievangelist.com/bsa/pre-application-meetings?limit=3` |
| NYC Human Rights (CCHR) | `GET /cchr/statistics/inquiries` | bound | `https://api.nyc.apievangelist.com/cchr/statistics/inquiries?limit=3` |
| NYC Human Rights (CCHR) | `GET /cchr/statistics/resolutions` | partial | `https://api.nyc.apievangelist.com/cchr/statistics/resolutions?limit=3` |
| NYC Civilian Complaint Review (CCRB) | `GET /ccrb/complaints` | bound | `https://api.nyc.apievangelist.com/ccrb/complaints?limit=3` |
| NYC Civilian Complaint Review (CCRB) | `GET /ccrb/complaints/{complaintId}` | bound | `https://api.nyc.apievangelist.com/ccrb/complaints/201709170` |
| NYC Civilian Complaint Review (CCRB) | `GET /ccrb/complaints/{complaintId}/allegations` | bound | `https://api.nyc.apievangelist.com/ccrb/complaints/201709170/allegations?limit=3` |
| NYC Civilian Complaint Review (CCRB) | `GET /ccrb/allegations` | bound | `https://api.nyc.apievangelist.com/ccrb/allegations?limit=3` |
| NYC Civilian Complaint Review (CCRB) | `GET /ccrb/officers` | bound | `https://api.nyc.apievangelist.com/ccrb/officers?limit=3` |
| NYC Civilian Complaint Review (CCRB) | `GET /ccrb/officers/{taxId}` | bound | `https://api.nyc.apievangelist.com/ccrb/officers/930116` |
| NYC Civilian Complaint Review (CCRB) | `GET /ccrb/penalties` | bound | `https://api.nyc.apievangelist.com/ccrb/penalties?limit=3` |
| NYC Campaign Finance Board (CFB) | `GET /cfb/candidates` | partial | `https://api.nyc.apievangelist.com/cfb/candidates?limit=3` |
| NYC Campaign Finance Board (CFB) | `GET /cfb/candidates/{candidateId}` | partial | `https://api.nyc.apievangelist.com/cfb/candidates/81` |
| NYC Campaign Finance Board (CFB) | `GET /cfb/contributions` | bound | `https://api.nyc.apievangelist.com/cfb/contributions?limit=3` |
| NYC Campaign Finance Board (CFB) | `GET /cfb/expenditures` | bound | `https://api.nyc.apievangelist.com/cfb/expenditures?limit=3` |
| NYC Campaign Finance Board (CFB) | `GET /cfb/public-funds-payments` | bound | `https://api.nyc.apievangelist.com/cfb/public-funds-payments?limit=3` |
| NYC Campaign Finance Board (CFB) | `GET /cfb/disclosure-filings` | partial | `https://api.nyc.apievangelist.com/cfb/disclosure-filings?limit=3` |
| NYC City Clerk | `GET /cityclerk/lobbyist-registrations` | bound | `https://api.nyc.apievangelist.com/cityclerk/lobbyist-registrations?limit=3` |
| NYC City Clerk | `GET /cityclerk/lobbyist-registrations/{registrationId}` | bound | `https://api.nyc.apievangelist.com/cityclerk/lobbyist-registrations/441174` |
| NYC City Clerk | `GET /cityclerk/lobbyist-filings` | bound | `https://api.nyc.apievangelist.com/cityclerk/lobbyist-filings?limit=3` |
| NYC City Clerk | `GET /cityclerk/fundraising-reports` | bound | `https://api.nyc.apievangelist.com/cityclerk/fundraising-reports?limit=3` |
| NYC Conflicts of Interest Board (COIB) | `GET /coib/enforcement-dispositions` | bound | `https://api.nyc.apievangelist.com/coib/enforcement-dispositions?limit=3` |
| NYC Conflicts of Interest Board (COIB) | `GET /coib/enforcement-dispositions/{caseNumber}` | bound | `https://api.nyc.apievangelist.com/coib/enforcement-dispositions/2025-774` |
| NYC Conflicts of Interest Board (COIB) | `GET /coib/agency-donations` | bound | `https://api.nyc.apievangelist.com/coib/agency-donations?limit=3` |
| NYC Conflicts of Interest Board (COIB) | `GET /coib/policymakers` | bound | `https://api.nyc.apievangelist.com/coib/policymakers?limit=3` |
| NYC Conflicts of Interest Board (COIB) | `GET /coib/legal-defense-trust-transactions` | bound | `https://api.nyc.apievangelist.com/coib/legal-defense-trust-transactions?limit=3` |
| NYC Community Boards | `GET /communityboards/boards` | bound | `https://api.nyc.apievangelist.com/communityboards/boards?limit=3` |
| NYC Community Boards | `GET /communityboards/boards/{boroCD}` | bound | `https://api.nyc.apievangelist.com/communityboards/boards/409` |
| NYC Community Boards | `GET /communityboards/budget-requests` | partial | `https://api.nyc.apievangelist.com/communityboards/budget-requests?limit=3` |
| City University of New York (CUNY) | `GET /cuny/campuses` | partial | `https://api.nyc.apievangelist.com/cuny/campuses?limit=3` |
| City University of New York (CUNY) | `GET /cuny/campuses/{institutionCode}` | partial | `https://api.nyc.apievangelist.com/cuny/campuses/10c585f927aec1bde8b7173d69df8d61` |
| NYC Citywide Admin Services (DCAS) | `GET /dcas/job-postings` | bound | `https://api.nyc.apievangelist.com/dcas/job-postings?limit=3` |
| NYC Citywide Admin Services (DCAS) | `GET /dcas/job-postings/{jobId}` | bound | `https://api.nyc.apievangelist.com/dcas/job-postings/807175` |
| NYC Citywide Admin Services (DCAS) | `GET /dcas/civil-service-titles` | bound | `https://api.nyc.apievangelist.com/dcas/civil-service-titles?limit=3` |
| NYC Citywide Admin Services (DCAS) | `GET /dcas/civil-service-titles/{titleCode}` | bound | `https://api.nyc.apievangelist.com/dcas/civil-service-titles/21215` |
| NYC Citywide Admin Services (DCAS) | `GET /dcas/eligible-lists` | bound | `https://api.nyc.apievangelist.com/dcas/eligible-lists?limit=3` |
| NYC Citywide Admin Services (DCAS) | `GET /dcas/exam-schedule` | bound | `https://api.nyc.apievangelist.com/dcas/exam-schedule?limit=3` |
| NYC Citywide Admin Services (DCAS) | `GET /dcas/exam-schedule/{examNumber}` | bound | `https://api.nyc.apievangelist.com/dcas/exam-schedule/300` |
| NYC Citywide Admin Services (DCAS) | `GET /dcas/fleet` | partial | `https://api.nyc.apievangelist.com/dcas/fleet?limit=3` |
| NYC Cultural Affairs (DCLA) | `GET /dcla/cultural-organizations` | partial | `https://api.nyc.apievangelist.com/dcla/cultural-organizations?limit=3` |
| NYC Cultural Affairs (DCLA) | `GET /dcla/cultural-organizations/{orgId}` | partial | — |
| NYC Cultural Affairs (DCLA) | `GET /dcla/program-funding` | partial | `https://api.nyc.apievangelist.com/dcla/program-funding?limit=3` |
| NYC Cultural Affairs (DCLA) | `GET /dcla/capital-funding` | bound | `https://api.nyc.apievangelist.com/dcla/capital-funding?limit=3` |
| NYC Cultural Affairs (DCLA) | `GET /dcla/cultural-institutions` | bound | `https://api.nyc.apievangelist.com/dcla/cultural-institutions?limit=3` |
| NYC Cultural Affairs (DCLA) | `GET /dcla/public-artworks` | bound | `https://api.nyc.apievangelist.com/dcla/public-artworks?limit=3` |
| NYC Cultural Affairs (DCLA) | `GET /dcla/materials-for-the-arts` | bound | `https://api.nyc.apievangelist.com/dcla/materials-for-the-arts?limit=3` |
| NYC Consumer & Worker Protection (DCWP) | `GET /dcwp/licenses` | bound | `https://api.nyc.apievangelist.com/dcwp/licenses?limit=3` |
| NYC Consumer & Worker Protection (DCWP) | `GET /dcwp/licenses/{licenseNumber}` | bound | `https://api.nyc.apievangelist.com/dcwp/licenses/0202454-DCA` |
| NYC Consumer & Worker Protection (DCWP) | `GET /dcwp/license-applications` | bound | `https://api.nyc.apievangelist.com/dcwp/license-applications?limit=3` |
| NYC Consumer & Worker Protection (DCWP) | `GET /dcwp/license-applications/{applicationId}` | bound | `https://api.nyc.apievangelist.com/dcwp/license-applications/00001-2025-RHIC` |
| NYC Consumer & Worker Protection (DCWP) | `GET /dcwp/inspections` | bound | `https://api.nyc.apievangelist.com/dcwp/inspections?limit=3` |
| NYC Consumer & Worker Protection (DCWP) | `GET /dcwp/charges` | bound | `https://api.nyc.apievangelist.com/dcwp/charges?limit=3` |
| NYC Consumer & Worker Protection (DCWP) | `GET /dcwp/consumer-complaints` | bound | `https://api.nyc.apievangelist.com/dcwp/consumer-complaints?limit=3` |
| NYC Consumer & Worker Protection (DCWP) | `GET /dcwp/consumer-complaints/{recordId}` | bound | `https://api.nyc.apievangelist.com/dcwp/consumer-complaints/000001-2026-CMPL` |
| NYC Consumer & Worker Protection (DCWP) | `GET /dcwp/worker-protection-cases` | partial | `https://api.nyc.apievangelist.com/dcwp/worker-protection-cases?limit=3` |
| NYC Design & Construction (DDC) | `GET /ddc/projects` | partial | `https://api.nyc.apievangelist.com/ddc/projects?limit=3` |
| NYC Design & Construction (DDC) | `GET /ddc/projects/{projectId}` | partial | `https://api.nyc.apievangelist.com/ddc/projects/227DUFFIELD` |
| NYC Design & Construction (DDC) | `GET /ddc/contracts` | partial | `https://api.nyc.apievangelist.com/ddc/contracts?limit=3` |
| NYC Design & Construction (DDC) | `GET /ddc/contracts/{pin}` | partial | `https://api.nyc.apievangelist.com/ddc/contracts/8502013PD0002C` |
| NYC Design & Construction (DDC) | `GET /ddc/vendors` | partial | `https://api.nyc.apievangelist.com/ddc/vendors?limit=3` |
| NYC Design & Construction (DDC) | `GET /ddc/divisions` | partial | `https://api.nyc.apievangelist.com/ddc/divisions?limit=3` |
| NYC Design & Construction (DDC) | `GET /ddc/solicitations` | partial | `https://api.nyc.apievangelist.com/ddc/solicitations?limit=3` |
| NYC Environmental Protection (DEP) | `GET /dep/reservoir-levels` | partial | `https://api.nyc.apievangelist.com/dep/reservoir-levels?limit=3` |
| NYC Environmental Protection (DEP) | `GET /dep/water-consumption` | bound | `https://api.nyc.apievangelist.com/dep/water-consumption?limit=3` |
| NYC Environmental Protection (DEP) | `GET /dep/water-quality` | partial | `https://api.nyc.apievangelist.com/dep/water-quality?limit=3` |
| NYC Environmental Protection (DEP) | `GET /dep/green-infrastructure` | bound | `https://api.nyc.apievangelist.com/dep/green-infrastructure?limit=3` |
| NYC Environmental Protection (DEP) | `GET /dep/green-infrastructure/{giId}` | bound | `https://api.nyc.apievangelist.com/dep/green-infrastructure/1A` |
| NYC Environmental Protection (DEP) | `GET /dep/hydrants` | bound | `https://api.nyc.apievangelist.com/dep/hydrants?limit=3` |
| NYC Environmental Protection (DEP) | `GET /dep/hydrants/{unitId}` | bound | `https://api.nyc.apievangelist.com/dep/hydrants/H425919a` |
| NYC Environmental Protection (DEP) | `GET /dep/permits` | partial | `https://api.nyc.apievangelist.com/dep/permits?limit=3` |
| NYC Environmental Protection (DEP) | `GET /dep/water-service-requests` | partial | `https://api.nyc.apievangelist.com/dep/water-service-requests?limit=3` |
| NYC Environmental Protection (DEP) | `GET /dep/water-service-requests/{requestId}` | partial | `https://api.nyc.apievangelist.com/dep/water-service-requests/45284958` |
| NYC Aging (DFTA) | `GET /dfta/providers` | bound | `https://api.nyc.apievangelist.com/dfta/providers?limit=3` |
| NYC Aging (DFTA) | `GET /dfta/providers/{dftaId}` | bound | `https://api.nyc.apievangelist.com/dfta/providers/D3510` |
| NYC Aging (DFTA) | `GET /dfta/older-adult-centers` | partial | `https://api.nyc.apievangelist.com/dfta/older-adult-centers?limit=3` |
| NYC Aging (DFTA) | `GET /dfta/activities` | bound | `https://api.nyc.apievangelist.com/dfta/activities?limit=3` |
| NYC Aging (DFTA) | `GET /dfta/service-units` | bound | `https://api.nyc.apievangelist.com/dfta/service-units?limit=3` |
| NYC Aging (DFTA) | `GET /dfta/participation` | bound | `https://api.nyc.apievangelist.com/dfta/participation?limit=3` |
| NYC Homeless Services (DHS) | `GET /dhs/shelter-census` | bound | `https://api.nyc.apievangelist.com/dhs/shelter-census?limit=3` |
| NYC Homeless Services (DHS) | `GET /dhs/shelter-census/{date}` | bound | `https://api.nyc.apievangelist.com/dhs/shelter-census/2021-03-01` |
| NYC Homeless Services (DHS) | `GET /dhs/drop-in-centers` | bound | `https://api.nyc.apievangelist.com/dhs/drop-in-centers?limit=3` |
| NYC Homeless Services (DHS) | `GET /dhs/facilities` | partial | `https://api.nyc.apievangelist.com/dhs/facilities?limit=3` |
| NYC Homeless Services (DHS) | `GET /dhs/contacts` | bound | `https://api.nyc.apievangelist.com/dhs/contacts?limit=3` |
| NYC Homeless Services (DHS) | `GET /dhs/street-homeless-counts` | partial | `https://api.nyc.apievangelist.com/dhs/street-homeless-counts?limit=3` |
| NYC Homeless Services (DHS) | `GET /dhs/outreach-requests` | partial | `https://api.nyc.apievangelist.com/dhs/outreach-requests?limit=3` |
| NYC Homeless Services (DHS) | `GET /dhs/outreach-requests/{requestId}` | partial | `https://api.nyc.apievangelist.com/dhs/outreach-requests/45285180` |
| NYC Correction (DOC) | `GET /doc/people-in-custody` | partial | `https://api.nyc.apievangelist.com/doc/people-in-custody?limit=3` |
| NYC Correction (DOC) | `GET /doc/people-in-custody/{inmateId}` | partial | `https://api.nyc.apievangelist.com/doc/people-in-custody/20204077` |
| NYC Correction (DOC) | `GET /doc/daily-population` | partial | `https://api.nyc.apievangelist.com/doc/daily-population?limit=3` |
| NYC Correction (DOC) | `GET /doc/incidents` | partial | `https://api.nyc.apievangelist.com/doc/incidents?limit=3` |
| NYC Finance (DOF) | `GET /dof/acris/documents` | partial | `https://api.nyc.apievangelist.com/dof/acris/documents?limit=3` |
| NYC Finance (DOF) | `GET /dof/acris/documents/{documentId}` | partial | `https://api.nyc.apievangelist.com/dof/acris/documents/2002122000001001` |
| NYC Finance (DOF) | `GET /dof/parking/violations` | partial | `https://api.nyc.apievangelist.com/dof/parking/violations?limit=3` |
| NYC Finance (DOF) | `GET /dof/parking/violations/{summonsNumber}` | partial | — |
| NYC Investigation (DOI) | `GET /doi/recommendations` | bound | `https://api.nyc.apievangelist.com/doi/recommendations?limit=3` |
| NYC Investigation (DOI) | `GET /doi/evictions` | bound | `https://api.nyc.apievangelist.com/doi/evictions?limit=3` |
| NYC Investigation (DOI) | `GET /doi/marshal-revenue` | partial | `https://api.nyc.apievangelist.com/doi/marshal-revenue?limit=3` |
| NYC Investigation (DOI) | `GET /doi/performance-indicators` | partial | `https://api.nyc.apievangelist.com/doi/performance-indicators?limit=3` |
| NYC Probation (DOP) | `GET /dop/offices` | partial | `https://api.nyc.apievangelist.com/dop/offices?limit=3` |
| NYC Probation (DOP) | `GET /dop/offices/{officeId}` | partial | `https://api.nyc.apievangelist.com/dop/offices/30375ae107a0` |
| NYC Probation (DOP) | `GET /dop/programs` | partial | `https://api.nyc.apievangelist.com/dop/programs?limit=3` |
| NYC Probation (DOP) | `GET /dop/programs/{programId}` | partial | `https://api.nyc.apievangelist.com/dop/programs/e08070c806e0` |
| NYC Probation (DOP) | `GET /dop/metrics/supervision` | bound | `https://api.nyc.apievangelist.com/dop/metrics/supervision?limit=3` |
| NYC Probation (DOP) | `GET /dop/metrics/rearrest-rates` | bound | `https://api.nyc.apievangelist.com/dop/metrics/rearrest-rates?limit=3` |
| NYC Records (DORIS) | `GET /doris/collections` | partial | `https://api.nyc.apievangelist.com/doris/collections?limit=3` |
| NYC Records (DORIS) | `GET /doris/collections/{identifier}` | partial | `https://api.nyc.apievangelist.com/doris/collections/REC.0009` |
| NYC Records (DORIS) | `GET /doris/collections/{identifier}/items` | bound | `https://api.nyc.apievangelist.com/doris/collections/REC.0009/items?limit=3` |
| NYC Records (DORIS) | `GET /doris/digital-items` | bound | `https://api.nyc.apievangelist.com/doris/digital-items?limit=3` |
| NYC Records (DORIS) | `GET /doris/digital-items/{identifier}` | bound | `https://api.nyc.apievangelist.com/doris/digital-items/REC0052` |
| NYC Records (DORIS) | `GET /doris/vital-records` | bound | `https://api.nyc.apievangelist.com/doris/vital-records?limit=3` |
| NYC Records (DORIS) | `GET /doris/publications` | bound | `https://api.nyc.apievangelist.com/doris/publications?limit=3` |
| NYC Records (DORIS) | `GET /doris/honorary-street-names` | bound | `https://api.nyc.apievangelist.com/doris/honorary-street-names?limit=3` |
| NYC Records (DORIS) | `GET /doris/records-requests` | partial | `https://api.nyc.apievangelist.com/doris/records-requests?limit=3` |
| NYC Records (DORIS) | `GET /doris/records-requests/{requestId}` | partial | `https://api.nyc.apievangelist.com/doris/records-requests/FOIL-2006-030-00001` |
| NYC Veterans' Services (DVS) | `GET /dvs/veteran-resources` | bound | `https://api.nyc.apievangelist.com/dvs/veteran-resources?limit=3` |
| NYC Veterans' Services (DVS) | `GET /dvs/veteran-resources/{dvsResId}` | bound | `https://api.nyc.apievangelist.com/dvs/veteran-resources/1` |
| NYC Veterans' Services (DVS) | `GET /dvs/veteran-owned-businesses` | bound | `https://api.nyc.apievangelist.com/dvs/veteran-owned-businesses?limit=3` |
| NYC Veterans' Services (DVS) | `GET /dvs/assistance-requests` | partial | `https://api.nyc.apievangelist.com/dvs/assistance-requests?limit=3` |
| NYC Veterans' Services (DVS) | `GET /dvs/cases` | bound | `https://api.nyc.apievangelist.com/dvs/cases?limit=3` |
| NYC Veterans' Services (DVS) | `GET /dvs/client-statistics` | bound | `https://api.nyc.apievangelist.com/dvs/client-statistics?limit=3` |
| NYC Youth & Community Dev (DYCD) | `GET /dycd/programs` | partial | `https://api.nyc.apievangelist.com/dycd/programs?limit=3` |
| NYC Youth & Community Dev (DYCD) | `GET /dycd/programs/{programType}` | partial | `https://api.nyc.apievangelist.com/dycd/programs/Year%20Round%20Sector%20Focus` |
| NYC Youth & Community Dev (DYCD) | `GET /dycd/program-sites` | bound | `https://api.nyc.apievangelist.com/dycd/program-sites?limit=3` |
| NYC Youth & Community Dev (DYCD) | `GET /dycd/program-sites/{portfolioId}` | bound | `https://api.nyc.apievangelist.com/dycd/program-sites/220116-YSE-1` |
| NYC Youth & Community Dev (DYCD) | `GET /dycd/providers` | partial | `https://api.nyc.apievangelist.com/dycd/providers?limit=3` |
| NYC Youth & Community Dev (DYCD) | `GET /dycd/contracts` | bound | `https://api.nyc.apievangelist.com/dycd/contracts?limit=3` |
| NYC Youth & Community Dev (DYCD) | `GET /dycd/service-areas` | bound | `https://api.nyc.apievangelist.com/dycd/service-areas?limit=3` |
| NYC Economic Development (EDC) | `GET /edc/properties` | partial | `https://api.nyc.apievangelist.com/edc/properties?limit=3` |
| NYC Economic Development (EDC) | `GET /edc/solicitations` | partial | `https://api.nyc.apievangelist.com/edc/solicitations?limit=3` |
| NYC Economic Development (EDC) | `GET /edc/solicitations/{solicitationId}` | partial | `https://api.nyc.apievangelist.com/edc/solicitations/20230714141` |
| NYC Economic Development (EDC) | `GET /edc/mapped-companies` | bound | `https://api.nyc.apievangelist.com/edc/mapped-companies?limit=3` |
| NYC Economic Development (EDC) | `GET /edc/ferry-ridership` | bound | `https://api.nyc.apievangelist.com/edc/ferry-ridership?limit=3` |
| NYC End Domestic & Gender-Based Violence (ENDGBV) | `GET /endgbv/providers` | partial | `https://api.nyc.apievangelist.com/endgbv/providers?limit=3` |
| NYC End Domestic & Gender-Based Violence (ENDGBV) | `GET /endgbv/providers/{providerId}` | partial | `https://api.nyc.apievangelist.com/endgbv/providers/4c4a6a0d-2a41-4ec1-a0ee-71349d7e5547` |
| NYC End Domestic & Gender-Based Violence (ENDGBV) | `GET /endgbv/family-justice-centers` | bound | `https://api.nyc.apievangelist.com/endgbv/family-justice-centers?limit=3` |
| NYC End Domestic & Gender-Based Violence (ENDGBV) | `GET /endgbv/funding/grants` | bound | `https://api.nyc.apievangelist.com/endgbv/funding/grants?limit=3` |
| NYC End Domestic & Gender-Based Violence (ENDGBV) | `GET /endgbv/funding/participants` | bound | `https://api.nyc.apievangelist.com/endgbv/funding/participants?limit=3` |
| NYC Fire (FDNY) | `GET /fdny/firehouses` | bound | `https://api.nyc.apievangelist.com/fdny/firehouses?limit=3` |
| NYC Fire (FDNY) | `GET /fdny/incidents` | bound | `https://api.nyc.apievangelist.com/fdny/incidents?limit=3` |
| NYC Fire (FDNY) | `GET /fdny/incidents/{incidentId}` | bound | `https://api.nyc.apievangelist.com/fdny/incidents/500127850130001` |
| NYC Fire (FDNY) | `GET /fdny/inspections` | partial | `https://api.nyc.apievangelist.com/fdny/inspections?limit=3` |
| NYC Fire (FDNY) | `GET /fdny/violations` | partial | `https://api.nyc.apievangelist.com/fdny/violations?limit=3` |
| NYC Fire (FDNY) | `GET /fdny/certificates-of-fitness` | partial | `https://api.nyc.apievangelist.com/fdny/certificates-of-fitness?limit=3` |
| NYC Housing Development Corp (HDC) | `GET /hdc/developments` | partial | `https://api.nyc.apievangelist.com/hdc/developments?limit=3` |
| NYC Housing Development Corp (HDC) | `GET /hdc/bond-issues/{seriesId}` | partial | — |
| NYC Health + Hospitals | `GET /hhc/facilities` | partial | `https://api.nyc.apievangelist.com/hhc/facilities?limit=3` |
| NYC Social Services (HRA) | `GET /hra/programs` | bound | `https://api.nyc.apievangelist.com/hra/programs?limit=3` |
| NYC Social Services (HRA) | `GET /hra/programs/{programCode}` | bound | `https://api.nyc.apievangelist.com/hra/programs/S2R007` |
| NYC Social Services (HRA) | `GET /hra/centers` | partial | `https://api.nyc.apievangelist.com/hra/centers?limit=3` |
| NYC Social Services (HRA) | `GET /hra/centers/{centerNumber}` | partial | — |
| NYC Social Services (HRA) | `GET /hra/caseload-statistics` | partial | `https://api.nyc.apievangelist.com/hra/caseload-statistics?limit=3` |
| NYC Social Services (HRA) | `GET /hra/case-actions` | bound | `https://api.nyc.apievangelist.com/hra/case-actions?limit=3` |
| NYC Independent Budget Office (IBO) | `GET /ibo/fiscal-series` | partial | `https://api.nyc.apievangelist.com/ibo/fiscal-series?limit=3` |
| NYC Independent Budget Office (IBO) | `GET /ibo/school-spending` | partial | `https://api.nyc.apievangelist.com/ibo/school-spending?limit=3` |
| NYC Independent Budget Office (IBO) | `GET /ibo/tax-distribution` | partial | `https://api.nyc.apievangelist.com/ibo/tax-distribution?limit=3` |
| NYC Law Department | `GET /law/cases` | bound | `https://api.nyc.apievangelist.com/law/cases?limit=3` |
| NYC Law Department | `GET /law/cases/{docketIndex}` | bound | `https://api.nyc.apievangelist.com/law/cases/206456%2F1995` |
| NYC Law Department | `GET /law/divisions` | bound | `https://api.nyc.apievangelist.com/law/divisions?limit=3` |
| NYC Law Department | `GET /law/publications` | partial | `https://api.nyc.apievangelist.com/law/publications?limit=3` |
| NYC Law Department | `GET /law/mwbe-statistics` | bound | `https://api.nyc.apievangelist.com/law/mwbe-statistics?limit=3` |
| NYC Law Department | `GET /law/public-service-program` | bound | `https://api.nyc.apievangelist.com/law/public-service-program?limit=3` |
| NYC Landmarks (LPC) | `GET /lpc/designation-reports` | partial | `https://api.nyc.apievangelist.com/lpc/designation-reports?limit=3` |
| NYC Landmarks (LPC) | `GET /lpc/permits` | bound | `https://api.nyc.apievangelist.com/lpc/permits?limit=3` |
| Manhattan Borough President | `GET /manhattanbp/community-boards` | bound | `https://api.nyc.apievangelist.com/manhattanbp/community-boards?limit=3` |
| Manhattan Borough President | `GET /manhattanbp/land-use-recommendations` | bound | `https://api.nyc.apievangelist.com/manhattanbp/land-use-recommendations?limit=3` |
| Manhattan Borough President | `GET /manhattanbp/funding-awards` | partial | `https://api.nyc.apievangelist.com/manhattanbp/funding-awards?limit=3` |
| Manhattan Borough President | `GET /manhattanbp/legislation` | bound | `https://api.nyc.apievangelist.com/manhattanbp/legislation?limit=3` |
| Manhattan Borough President | `GET /manhattanbp/constituent-cases` | bound | `https://api.nyc.apievangelist.com/manhattanbp/constituent-cases?limit=3` |
| NYC Climate & Environmental Justice (MOCEJ) | `GET /mocej/emissions-inventory` | partial | `https://api.nyc.apievangelist.com/mocej/emissions-inventory?limit=3` |
| NYC Climate & Environmental Justice (MOCEJ) | `GET /mocej/climate-projections` | partial | `https://api.nyc.apievangelist.com/mocej/climate-projections?limit=3` |
| NYC Climate & Environmental Justice (MOCEJ) | `GET /mocej/flood-vulnerability` | bound | `https://api.nyc.apievangelist.com/mocej/flood-vulnerability?limit=3` |
| NYC Climate & Environmental Justice (MOCEJ) | `GET /mocej/flood-vulnerability/{geoid}` | bound | `https://api.nyc.apievangelist.com/mocej/flood-vulnerability/36005009200` |
| NYC Criminal Justice (MOCJ) | `GET /mocj/supervised-release-dockets` | bound | `https://api.nyc.apievangelist.com/mocj/supervised-release-dockets?limit=3` |
| NYC Criminal Justice (MOCJ) | `GET /mocj/jail-population-metrics` | partial | `https://api.nyc.apievangelist.com/mocj/jail-population-metrics?limit=3` |
| NYC Contract Services (MOCS) | `GET /mocs/solicitations` | partial | `https://api.nyc.apievangelist.com/mocs/solicitations?limit=3` |
| NYC Contract Services (MOCS) | `GET /mocs/solicitations/{epin}` | partial | `https://api.nyc.apievangelist.com/mocs/solicitations/RFQPQLPB1` |
| NYC Contract Services (MOCS) | `GET /mocs/vendors` | partial | `https://api.nyc.apievangelist.com/mocs/vendors?limit=3` |
| NYC Contract Services (MOCS) | `GET /mocs/vendors/{supplierId}` | partial | `https://api.nyc.apievangelist.com/mocs/vendors/357418` |
| NYC Contract Services (MOCS) | `GET /mocs/contracts` | partial | `https://api.nyc.apievangelist.com/mocs/contracts?limit=3` |
| NYC Contract Services (MOCS) | `GET /mocs/contracts/{contractId}` | partial | `https://api.nyc.apievangelist.com/mocs/contracts/20040816023` |
| NYC Contract Services (MOCS) | `GET /mocs/doing-business` | bound | `https://api.nyc.apievangelist.com/mocs/doing-business?limit=3` |
| NYC Contract Services (MOCS) | `GET /mocs/discretionary-awards` | partial | `https://api.nyc.apievangelist.com/mocs/discretionary-awards?limit=3` |
| NYC Contract Services (MOCS) | `GET /mocs/city-record/notices` | bound | `https://api.nyc.apievangelist.com/mocs/city-record/notices?limit=3` |
| NYC Environmental Remediation (OER) | `GET /moer/sites` | bound | `https://api.nyc.apievangelist.com/moer/sites?limit=3` |
| NYC Environmental Remediation (OER) | `GET /moer/sites/{oerProjectNumber}` | bound | `https://api.nyc.apievangelist.com/moer/sites/15TMP0176M%2C15EH-A176M%2C15CVCP096M` |
| NYC Environmental Remediation (OER) | `GET /moer/e-designations` | partial | `https://api.nyc.apievangelist.com/moer/e-designations?limit=3` |
| NYC Environmental Remediation (OER) | `GET /moer/e-designations/{eNumber}` | partial | `https://api.nyc.apievangelist.com/moer/e-designations/E-1` |
| NYC Environmental Remediation (OER) | `GET /moer/cleanup-projects` | partial | `https://api.nyc.apievangelist.com/moer/cleanup-projects?limit=3` |
| NYC Environmental Remediation (OER) | `GET /moer/cleanup-projects/{oerProjectNumber}` | partial | `https://api.nyc.apievangelist.com/moer/cleanup-projects/15TMP0176M%2C15EH-A176M%2C15CVCP096M` |
| NYC Media & Entertainment (MOME) | `GET /mome/film-permits` | bound | `https://api.nyc.apievangelist.com/mome/film-permits?limit=3` |
| NYC Media & Entertainment (MOME) | `GET /mome/film-permits/{eventId}` | bound | `https://api.nyc.apievangelist.com/mome/film-permits/856670` |
| NYC Media & Entertainment (MOME) | `GET /mome/march-inspections` | bound | `https://api.nyc.apievangelist.com/mome/march-inspections?limit=3` |
| NYC Emergency Management (NYCEM) | `GET /nycem/notifications` | partial | `https://api.nyc.apievangelist.com/nycem/notifications?limit=3` |
| NYC Emergency Management (NYCEM) | `GET /nycem/notifications/{recordId}` | partial | `https://api.nyc.apievangelist.com/nycem/notifications/1` |
| NYC Emergency Management (NYCEM) | `GET /nycem/incidents` | bound | `https://api.nyc.apievangelist.com/nycem/incidents?limit=3` |
| NYC Emergency Management (NYCEM) | `GET /nycem/mitigation-actions` | bound | `https://api.nyc.apievangelist.com/nycem/mitigation-actions?limit=3` |
| NYC Emergency Management (NYCEM) | `GET /nycem/preparedness-resources` | bound | `https://api.nyc.apievangelist.com/nycem/preparedness-resources?limit=3` |
| NYC Opportunity (Economic Opportunity) | `GET /nycopportunity/programs` | bound | `https://api.nyc.apievangelist.com/nycopportunity/programs?limit=3` |
| NYC Opportunity (Economic Opportunity) | `GET /nycopportunity/programs/{programCode}` | bound | `https://api.nyc.apievangelist.com/nycopportunity/programs/S2R015` |
| NYC Opportunity (Economic Opportunity) | `GET /nycopportunity/poverty-measure/records` | partial | `https://api.nyc.apievangelist.com/nycopportunity/poverty-measure/records?limit=3` |
| NYC Opportunity (Economic Opportunity) | `GET /nycopportunity/equity-indicators` | bound | `https://api.nyc.apievangelist.com/nycopportunity/equity-indicators?limit=3` |
| NYC Opportunity (Economic Opportunity) | `GET /nycopportunity/workforce-metrics` | bound | `https://api.nyc.apievangelist.com/nycopportunity/workforce-metrics?limit=3` |
| NYC Opportunity (Economic Opportunity) | `GET /nycopportunity/social-service-sites` | bound | `https://api.nyc.apievangelist.com/nycopportunity/social-service-sites?limit=3` |
| NYC Opportunity (Economic Opportunity) | `GET /nycopportunity/social-service-sites/{siteId}` | bound | `https://api.nyc.apievangelist.com/nycopportunity/social-service-sites/26` |
| NYC Admin Trials & Hearings (OATH) | `GET /oath/summonses` | bound | `https://api.nyc.apievangelist.com/oath/summonses?limit=3` |
| NYC Admin Trials & Hearings (OATH) | `GET /oath/summonses/{ticketNumber}` | bound | `https://api.nyc.apievangelist.com/oath/summonses/%270003267C_DELETED` |
| NYC Admin Trials & Hearings (OATH) | `GET /oath/summonses/{ticketNumber}/hearing` | bound | `https://api.nyc.apievangelist.com/oath/summonses/%270003267C_DELETED/hearing` |
| NYC Admin Trials & Hearings (OATH) | `GET /oath/summonses/{ticketNumber}/decision` | bound | `https://api.nyc.apievangelist.com/oath/summonses/%270003267C_DELETED/decision` |
| NYC Admin Trials & Hearings (OATH) | `GET /oath/trial-cases` | bound | `https://api.nyc.apievangelist.com/oath/trial-cases?limit=3` |
| NYC Admin Trials & Hearings (OATH) | `GET /oath/trial-cases/{caseNumber}` | bound | `https://api.nyc.apievangelist.com/oath/trial-cases/211134` |
| NYC Medical Examiner (OCME) | `GET /ocme/indicators` | bound | `https://api.nyc.apievangelist.com/ocme/indicators?limit=3` |
| NYC Community Safety (OCS) | `GET /ocs/crisis-responses` | partial | `https://api.nyc.apievangelist.com/ocs/crisis-responses?limit=3` |
| NYC Community Safety (OCS) | `GET /ocs/indicators` | partial | `https://api.nyc.apievangelist.com/ocs/indicators?limit=3` |
| NYC Community Safety (OCS) | `GET /ocs/grants` | partial | `https://api.nyc.apievangelist.com/ocs/grants?limit=3` |
| NYC Management & Budget (OMB) | `GET /omb/expense-budget` | bound | `https://api.nyc.apievangelist.com/omb/expense-budget?limit=3` |
| NYC Management & Budget (OMB) | `GET /omb/financial-plan` | bound | `https://api.nyc.apievangelist.com/omb/financial-plan?limit=3` |
| NYC Management & Budget (OMB) | `GET /omb/revenue` | partial | `https://api.nyc.apievangelist.com/omb/revenue?limit=3` |
| NYC Management & Budget (OMB) | `GET /omb/capital` | partial | `https://api.nyc.apievangelist.com/omb/capital?limit=3` |
| NYC Management & Budget (OMB) | `GET /omb/community-board-budget-requests` | bound | `https://api.nyc.apievangelist.com/omb/community-board-budget-requests?limit=3` |
| NYC Management & Budget (OMB) | `GET /omb/me/community-board-budget-requests` | partial | `https://api.nyc.apievangelist.com/omb/me/community-board-budget-requests?limit=3` |
| NYC Mayor's Office of Operations (OPS) | `GET /ops/indicators` | bound | `https://api.nyc.apievangelist.com/ops/indicators?limit=3` |
| NYC Mayor's Office of Operations (OPS) | `GET /ops/indicators/{id}` | bound | `https://api.nyc.apievangelist.com/ops/indicators/15708` |
| NYC Mayor's Office of Operations (OPS) | `GET /ops/agencies/{agency}/indicators` | bound | `https://api.nyc.apievangelist.com/ops/agencies/VZ/indicators?limit=3` |
| NYC Mayor's Office of Operations (OPS) | `GET /ops/agencies/{agency}/goals` | bound | `https://api.nyc.apievangelist.com/ops/agencies/VZ/goals?limit=3` |
| NYC Mayor's Office of Operations (OPS) | `GET /ops/agencies/{agency}/resources` | bound | `https://api.nyc.apievangelist.com/ops/agencies/VZ/resources?limit=3` |
| NYC Mayor's Office of Operations (OPS) | `GET /ops/capital-projects` | bound | `https://api.nyc.apievangelist.com/ops/capital-projects?limit=3` |
| NYC Mayor's Office of Operations (OPS) | `GET /ops/capital-projects/{fmsId}` | bound | `https://api.nyc.apievangelist.com/ops/capital-projects/P-208LTCS` |
| NYC Technology & Innovation (OTI) | `GET /oti/datasets` | partial | `https://api.nyc.apievangelist.com/oti/datasets?limit=3` |
| NYC Technology & Innovation (OTI) | `GET /oti/datasets/{uid}` | partial | `https://api.nyc.apievangelist.com/oti/datasets/2hrw-qfsu` |
| NYC Technology & Innovation (OTI) | `GET /oti/linknyc/kiosks` | partial | `https://api.nyc.apievangelist.com/oti/linknyc/kiosks?limit=3` |
| NYC Technology & Innovation (OTI) | `GET /oti/linknyc/kiosks/{siteId}` | bound | `https://api.nyc.apievangelist.com/oti/linknyc/kiosks/bk-01-108703` |
| NYC Technology & Innovation (OTI) | `GET /oti/broadband/assets` | bound | `https://api.nyc.apievangelist.com/oti/broadband/assets?limit=3` |
| NYC Technology & Innovation (OTI) | `GET /oti/wifi-hotspots` | bound | `https://api.nyc.apievangelist.com/oti/wifi-hotspots?limit=3` |
| NYC Technology & Innovation (OTI) | `GET /oti/service-requests` | bound | `https://api.nyc.apievangelist.com/oti/service-requests?limit=3` |
| NYC Technology & Innovation (OTI) | `GET /oti/service-requests/{uniqueKey}` | bound | `https://api.nyc.apievangelist.com/oti/service-requests/40287734` |
| NYC Public Design Commission (PDC) | `GET /pdc/projects` | bound | `https://api.nyc.apievangelist.com/pdc/projects?limit=3` |
| NYC Public Design Commission (PDC) | `GET /pdc/projects/{projectId}` | bound | `https://api.nyc.apievangelist.com/pdc/projects/6431` |
| NYC Public Design Commission (PDC) | `GET /pdc/meetings` | partial | `https://api.nyc.apievangelist.com/pdc/meetings?limit=3` |
| NYC Public Design Commission (PDC) | `GET /pdc/meetings/{meetingId}` | partial | `https://api.nyc.apievangelist.com/pdc/meetings/2021-11-15T00%3A00%3A00.000` |
| NYC Public Design Commission (PDC) | `GET /pdc/collection` | bound | `https://api.nyc.apievangelist.com/pdc/collection?limit=3` |
| NYC Public Design Commission (PDC) | `GET /pdc/collection/{title}` | bound | `https://api.nyc.apievangelist.com/pdc/collection/Column%20of%20Jerash` |
| Queens Borough President | `GET /queensbp/community-boards` | bound | `https://api.nyc.apievangelist.com/queensbp/community-boards?limit=3` |
| Queens Borough President | `GET /queensbp/community-boards/{board}` | bound | `https://api.nyc.apievangelist.com/queensbp/community-boards/Community%20Board%209` |
| Queens Borough President | `GET /queensbp/community-boards/{board}/members` | partial | `https://api.nyc.apievangelist.com/queensbp/community-boards/9/members?limit=3` |
| Queens Borough President | `GET /queensbp/appointments` | partial | `https://api.nyc.apievangelist.com/queensbp/appointments?limit=3` |
| Queens Borough President | `GET /queensbp/land-use-recommendations/{ulurpNumber}` | partial | `https://api.nyc.apievangelist.com/queensbp/land-use-recommendations/N270065ZCQ` |
| Queens Public Library (QPL) | `GET /queenslibrary/branches` | partial | `https://api.nyc.apievangelist.com/queenslibrary/branches?limit=3` |
| Queens Public Library (QPL) | `GET /queenslibrary/branches/{branchId}` | partial | — |
| NYC Small Business Services (SBS) | `GET /sbs/certified-businesses` | bound | `https://api.nyc.apievangelist.com/sbs/certified-businesses?limit=3` |
| NYC Small Business Services (SBS) | `GET /sbs/certified-businesses/{accountNumber}` | bound | `https://api.nyc.apievangelist.com/sbs/certified-businesses/357418` |
| NYC Small Business Services (SBS) | `GET /sbs/workforce-events` | bound | `https://api.nyc.apievangelist.com/sbs/workforce-events?limit=3` |
| NYC Small Business Services (SBS) | `GET /sbs/job-listings` | bound | `https://api.nyc.apievangelist.com/sbs/job-listings?limit=3` |
| NYC Small Business Services (SBS) | `GET /sbs/incentives` | partial | `https://api.nyc.apievangelist.com/sbs/incentives?limit=3` |
| NYC School Construction Authority (SCA) | `GET /sca/capital-projects` | bound | `https://api.nyc.apievangelist.com/sca/capital-projects?limit=3` |
| NYC School Construction Authority (SCA) | `GET /sca/upcoming-contracts` | bound | `https://api.nyc.apievangelist.com/sca/upcoming-contracts?limit=3` |
| NYC School Construction Authority (SCA) | `GET /sca/solicitations` | bound | `https://api.nyc.apievangelist.com/sca/solicitations?limit=3` |
| NYC School Construction Authority (SCA) | `GET /sca/vendors` | bound | `https://api.nyc.apievangelist.com/sca/vendors?limit=3` |
| NYC School Construction Authority (SCA) | `GET /sca/enrollment-capacity` | bound | `https://api.nyc.apievangelist.com/sca/enrollment-capacity?limit=3` |
| NYC School Construction Authority (SCA) | `GET /sca/inspections` | bound | `https://api.nyc.apievangelist.com/sca/inspections?limit=3` |
| Staten Island Borough President | `GET /statenislandbp/land-use-recommendations/{applicationId}` | partial | `https://api.nyc.apievangelist.com/statenislandbp/land-use-recommendations/2026R0338` |
| Staten Island Borough President | `GET /statenislandbp/constituent-requests` | partial | `https://api.nyc.apievangelist.com/statenislandbp/constituent-requests?limit=3` |
| NYC Tax Commission | `GET /taxcommission/assessment-actions` | bound | `https://api.nyc.apievangelist.com/taxcommission/assessment-actions?limit=3` |
| NYC Tax Commission | `GET /taxcommission/article7-petitions` | bound | `https://api.nyc.apievangelist.com/taxcommission/article7-petitions?limit=3` |
| NYC Tax Commission | `GET /taxcommission/article7-petitions/{indexNumber}` | bound | `https://api.nyc.apievangelist.com/taxcommission/article7-petitions/804388` |
| NYC Tax Commission | `GET /taxcommission/appeals/{applicationId}/determination` | partial | — |

### Not live

233 read operations have no public dataset behind them and do not answer.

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
*Agent Skill over the live [NYC API](https://nyc.apievangelist.com/api/) · [all skills](https://nyc.apievangelist.com/experience/skills/index.json) · [experience.html](https://nyc.apievangelist.com/experience.html)*
