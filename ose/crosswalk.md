# Crosswalk — Website/Portal Fruit ↔ APIs ↔ NYC Open Data (OSE)

This crosswalk maps the low-hanging fruit on **nyc.gov/site/specialenforcement** and the **STR Registration portal** (Salesforce Experience Cloud) to two things: (a) the **existing APIs**, meaning Socrata SODA, the portal's Aura framework and the private booking-service verification system, and (b) the **3 OSE datasets** on NYC Open Data, plus the **311** complaint trail. Built 2026-12-29 from [fruit.json](fruit.json) × [opendata-ose.json](opendata-ose.json).

## The reframe: an owned check, shared privately

- **HPD:** a private, owned REST API behind an Angular app → *expose.*
- **MOME:** the busiest dataset in the city, with intake locked in a portal → *greenlight.*
- **NYC Service:** the whole domain rented, the Open Data copy frozen → *reclaim.*
- **OSE:** the registry is open and current; the **verification** that booking platforms run against it is partner-only; registration is locked in a Salesforce portal; complaints are DOB's → **expose the verification.**

Most of OSE's fruit is **already connected**. All three lists are on Open Data, newer than the Excel copies on nyc.gov, and keyed on BIN. The real gaps are the **verification** contract, the **registration** and Prohibited Buildings List **applications**, and a **complaint** record that belongs to OSE rather than DOB.

Coverage: ✅ strong open twin · 🟡 stale/partial (disconnect) · ❌ gap (no API, no data).

## Entity crosswalk

| Entity | Website / Portal | API today | Open Data | Cov. |
|---|---|---|---|---|
| `ShortTermRentalRegistration` | registration-data page + XLSX (2026-11-02) | SODA | `abkk-hidd` (3,861 registrations, 2026-11-17) | ✅ monthly, manual; `Revoked` undocumented |
| `RegisteredListing` | XLSX continuation rows | SODA | `abkk-hidd` rows with `listing_url` (3,714) | 🟡 no listing key; 19 free-text platform values |
| `ListingVerification` | (none public) | **partner-only** verification system | derivable from `abkk-hidd` + `69ex-gps3` | 🟡 **disconnect**: the check exists, privately |
| `ProhibitedBuilding` | pbl.page + XLSX (2026-10-13); portal address search | SODA; portal Aura | `mg6v-5sva` (76,425 rows, 21,531 BINs) | ✅ BIN not a row key |
| `ClassBMultipleDwelling` | class-b-mdl.page + XLSX (2026-09-24); review PDF | SODA | `69ex-gps3` (6,361 rows) | ✅ |
| `IllegalRentalComplaint` | OSE home → 311 KA-02317 | 311 portal (offline 2026-12-29) | `erm2-nwe9`, DOB `SPIT` / `Illegal Hotel Rooms In Residential Building` (14,672) | 🟡 published as **DOB**'s, not OSE's |
| `ProhibitedBuildingApplication` | portal (NYC.ID) | Aura only | — | ❌ gap |
| **`ShortTermRentalRegistrationApplication`** | portal (NYC.ID, $145) | **Aura only** | — | ❌ **net-new** |

## Joins to neighboring domains

| Key | OSE | DOB | HPD |
|---|---|---|---|
| **BIN** | all 3 datasets | certificates of occupancy, complaints, violations | registrations, violations |
| **BBL** | all 3 datasets | jobs, permits | buildings, rent-regulated context |
| Complaint | (none of its own) | **SPIT** complaints in 311 carry the OSE workload | — |

The eligibility rules on the tips page (no open hazardous violations, legal occupancy, a legal sleeping space) are lookups against DOB and HPD data by BIN. A registration application API could pre-check them.

## Gaps vs disconnects

| Kind | Fruit | What fixes it |
|---|---|---|
| **Disconnect** | verification ↔ `abkk-hidd` / `69ex-gps3` | A public `GET /verifications` that returns the platform answer (registered / exempt / prohibited / unregistered) |
| **Disconnect** | Excel copies ↔ Open Data | Retire the Excel files or generate them from the same automated export (promised for early 2027) |
| **Disconnect** | complaints ↔ DOB SPIT | Publish complaints with OSE as the handling agency, tagged with listing URL and registration number |
| **Gap** | registration | The net-new `POST /registration-applications` |
| **Gap** | complaint intake | The net-new `POST /complaints` |
| **Gap** | Prohibited Buildings List application | Same pattern as registration (not modeled here) |

## The sources, side by side

| Source | Strength | Weakness |
|---|---|---|
| **Socrata SODA (3 datasets)** | Open, current (42 days), keyed on BIN + BBL with the geography spine | Manual monthly; listing-level rows; undocumented `Revoked`; free-text platforms; 17 expired-but-`Registered` registrations |
| **STR Registration portal (Salesforce)** | The live system of record for registrations and applications | NYC.ID login; Aura-only; the public address search has no API |
| **Booking-service verification** | Real-time, authoritative, already integrated by Airbnb and others | Not public; no documentation found |
| **311 → DOB (`erm2-nwe9`)** | Open, daily, 14,672 complaints since 2020 | Filed under DOB; listing and registration buried in free text |

## Implications for the API-first + MCP proposal

1. **Publish the check** as `verifyListing` ([OpenAPI](openapi/ose.yaml)). Today it can only be partially bound to `abkk-hidd`. It should be served from the same service the platforms use.
2. **Bind the three lists and the complaint trail** to Open Data now ([bindings.json](bindings.json)); all of them bind.
3. **Add two net-new writes**: `createRegistrationApplication` and `createIllegalRentalComplaint`.
4. **Keep hosts' identities private.** Model the applicant only on the application, never as a published resource, and leave Reporting Law transactions out of the public contract.
5. **MCP server**, so an agent can answer "is this Airbnb legal?", "can anyone in my building host?", and "report the unit upstairs that rents nightly."
