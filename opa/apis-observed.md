# APIs Observed While Crawling — NYC Office of Payroll Administration (FISA-OPA)

This file lists the backend and service APIs that OPA's surfaces call or expose, as observed on 2026-12-30. **OPA's only APIs are its two Open Data tables. Both are one row per employee, with names.** No documented API was found for NYCAPS ESS, Pi or the DOE payroll portal. Machine-readable index: [fruit.json](fruit.json) `apis_observed`.

| API / endpoint | Type | Owner | Public? | Notes |
|---|---|---|---|---|
| **`data.cityofnewyork.us/resource/k397-673e.json`** | Open Data API | OPA | **Yes, open** | Citywide Payroll Data (Fiscal Year): 7,337,410 rows, FY2014-FY2026, updated 2026-10-29. Named rows. Aggregate SoQL (`$query=SELECT … GROUP BY …`) works against it. |
| **`data.cityofnewyork.us/resource/8k4x-9mp5.json`** | Open Data API | OPA | **Yes, open** | Citywide Auto Fringe Benefits: 29,573 rows, 2014-2025, updated 2026-04-17. Full names in `first_name`. |
| `a127-ess.nyc.gov/psp/prdess/` | Oracle PeopleSoft | NYCAPS | Login | Employee Self-Service. Not logged in. |
| `a127-pip.nyc.gov/webapp/PRDPCW/SelfService` | Java servlet portal | FISA-OPA | Login | Payee Information Portal. Not logged in. |
| `payrollportal.nycboe.net` | Portal behind OAuth | DOE | Login | Redirects to `idpcloud.nycenet.edu`. |
| `www.nyc.gov/assets/opa/downloads/pdf/*` | Static PDF | OPA | Yes | 23 links; 22 x 200, `f420-036_change_of_employee_address_fica_refund_claim.pdf` 404. |
| `www.commuterbenefitsnyc.com` | Vendor site | Edenred | Login | Not assessed. |

## Takeaways

- **The data API exists; the summary does not.** SODA can already aggregate `k397-673e`, but only someone who knows SoQL will do that. Everyone else downloads 7.3 million named rows.
- **FY2026 needs a fix before any API sits on it.** With `agency_name` blank for the whole year, an agency filter on the newest year returns nothing.
- **Self-service is PeopleSoft.** W-2s and direct deposit are screens in ESS. An API in front of them would let agency HR tools and agents file the common requests.
