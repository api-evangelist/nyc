# Technology & Vendor Inventory — NYC Office of Payroll Administration (FISA-OPA)

This file lists what OPA's public surfaces run on and which third parties they depend on. I fingerprinted them from response headers, page markup and page titles on 2026-12-30, without logging in. **OPA runs one brochure site. Its employee and vendor services sit in separate login portals.**

## Front doors

| Surface | URL | What it does |
|---|---|---|
| OPA site | `www.nyc.gov/site/opa/` | About, My Pay, Commuters, Taxes, Forms, Other Services; home plus 20 subpages, all 200 |
| FISA (former) | `www.nyc.gov/site/fisa/index.page` | **404** on 2026-12-30 |
| NYCAPS Employee Self-Service | `a127-ess.nyc.gov/psp/prdess/` | W-2s, direct deposit, commuter benefits for City employees |
| Payee Information Portal (Pi) | `a127-pip.nyc.gov/webapp/PRDPCW/SelfService` | Vendors and payees ("Welcome to NYC Payee Information Portal") |
| DOE payroll portal | `payrollportal.nycboe.net` | DOE staff; redirects to DOE's identity service (`idpcloud.nycenet.edu`) |
| Commuter benefits | `www.commuterbenefitsnyc.com` | Edenred-run accounts |
| Downloads | `www.nyc.gov/assets/opa/downloads/pdf/` | Calendars, forms, training schedules |

## nyc.gov site

| Layer | Technology / Vendor | Evidence |
|---|---|---|
| CDN | Akamai | `server-timing: ak_p`, `x-akamai-transformed` |
| Origin | nginx behind AWS ALB | `server: nginx`, `AWSALB` / `AWSALBCORS` cookies |
| CMS | nyc.gov Livesite | `livesite-version: 22`, `/site/opa/….page` URLs |
| RUM | Dynatrace | `x-oneagent-js-injection`, `dtCookie` |
| Session | Java servlet container | `JSESSIONID` cookie |
| Calculator | Client-side JavaScript | Pay Rate Calculator computes in the browser |

The home page footer reads "© City of New York. 2025", and its vendor block displays "There was an error - check the logs for details".

## Service portals

| Portal | Technology | Evidence |
|---|---|---|
| NYCAPS ESS | Oracle PeopleSoft | 302 to `?cmd=login&languageCd=ENG&`; page title "Oracle \| PeopleSoft Enterprise Sign-in" |
| Pi | Java servlet application | `X-Powered-By: Servlet/3.1` |
| DOE payroll portal | OAuth 2.0 to DOE identity cloud | 302 to `idpcloud.nycenet.edu/oauth2/authorize` |
| Commuter benefits | Edenred | Links to `commuterbenefitsnyc.com`; Commuters page refers to "the Edenred Commuter Benefits website" |

## Back-office systems named on the site

| System | Where named |
|---|---|
| NYCAPS / CHRMS | W-2 page (NYCAPS ESS); Training Calendar (CHRMS class schedule) |
| CityTime | Training Calendar (CityTime class schedule) |
| Pi | Home page, Training Calendar (Pi Admin class schedule), Commuters page |
| FMS | Training Calendar (FMS workshop schedules) |
| PMS | Payroll dataset description ("Personnel Management System"); W-2 page ("other PMS agencies") |

PayServ was not named on any page crawled.

## Contact & request channels

| Channel | Path |
|---|---|
| NYCAPS help | Phone, on the W-2 page |
| Records requests | Notarized signed letter or form, by mail (Record Requests page) |
| FOIL | NYC OpenRecords |
| Training | Through each agency's training coordinator |

## Data

| Store | Owner | Notes |
|---|---|---|
| NYC Open Data (Socrata) | OPA label | 2 datasets: `k397-673e` (payroll), `8k4x-9mp5` (auto fringe) |
| PMS | City agencies / OPA | Source of the payroll table, per its description |
