# Low-Hanging Fruit Index — Mayor's Office of Special Enforcement (OSE)

**Agency:** Mayor's Office of Special Enforcement (OSE): illegal short-term rentals (Local Law 18 of 2022 registration) and multi-agency quality-of-life enforcement
**Assessed:** 2026-12-29
**Method:** Outside-in crawl (browser UA, paced ~1 request/second). `nyc.gov/robots.txt` disallows only `/html/misc/`; `strr-portal.ose.nyc.gov/robots.txt` is the default Salesforce communities file (`Allow: /`). I fetched 14 OSE pages under `nyc.gov/site/specialenforcement/` (a 15th link, `registration-law/str-registration.page`, is **404**), the three Excel downloads and the Class B review PDF. I also fetched the short-term rental registration portal at **strr-portal.ose.nyc.gov**, which is a **Salesforce Experience Cloud** site: its home page, the public building-address search page, its sitemap (9 routes) and the three Aura bootstrap bundles. Logged-in pages I followed only as far as the SAML redirect to NYC.ID on **SAP Gigya**. I parsed all three Excel files, verified the Open Data agency label `Mayor's Office of Special Enforcement (OSE)` via the Socrata Discovery API (3 assets), and measured the complaint path in 311 data (`erm2-nwe9`). Nothing was submitted and no account was created.

Companion artifacts: [tech-stack.md](tech-stack.md), [apis-observed.md](apis-observed.md), [crosswalk.md](crosswalk.md), [opendata-ose.md](opendata-ose.md).

## Headline findings

1. **The registry is open; the check is not.** OSE's enforcement page says it "worked collaboratively with booking services to build and deploy the verification software" that platforms call before processing any short-term rental booking. That service is the city's real short-term-rental API. It is not public. The public gets a monthly, hand-updated dataset: `abkk-hidd`, **4,644** listing-level rows covering **3,861** registrations (**3,459** `Registered`).
2. **Three datasets, current but manual.** All three OSE assets were updated **2026-11-17** (42 days before this assessment) and none is automated: "monthly until work to automate updates is complete in early 2027". The Prohibited Buildings List (`mg6v-5sva`) has **76,425** address rows over **21,531** BINs, and the Class B list (`69ex-gps3`) has **6,361** addresses. The nyc.gov pages still link older **Excel** copies dated 2026-09-24, 2026-10-13 and 2026-11-02.
3. **The data does not match its documentation.** The data-dictionary page names three statuses; the data has a fourth, **`Revoked`** (22 registrations). **17** registrations still marked `Registered` have an expiration date before today. `booking_platform` holds **19** free-text values (VRBO appears as `VRBO`, `vrbo` and `Vrbo.com`). Airbnb accounts for **3,518 of 3,714** listing rows (94.7%).
4. **OSE has no complaint intake of its own.** "Submit a complaint" on the OSE home page goes to 311 article KA-02317, which files the report **with DOB**, "handled by the Office of Special Enforcement". In 311 data these show up as DOB `Special Projects Inspection Team (SPIT)` / `Illegal Hotel Rooms In Residential Building`: **14,672** since 2020, **1,984** in 2026. On 2026-12-29 the 311 online forms displayed "currently unavailable".

> **Reframe:** HPD = *expose* a private owned API; MOME = *greenlight* the intake; NYC Service = *reclaim* rented data. **OSE = expose the verification.** The city already answers "is this listing legal?" for Airbnb and Booking.com on every booking. The same answer, available to residents, guests, landlords and agents, is the low-hanging fruit. The data behind it is already open and keyed on BIN.

## The fruit

| # | Name | Entity | Where the data lives | Open Data twin |
|---|---|---|---|---|
| 1 | STR Registration dataset (XLSX, 2026-11-02; 3,842 registrations) | `ShortTermRentalRegistration` | nyc.gov Excel | ✅ `abkk-hidd` (newer, 2026-11-17) |
| 2 | Registration & listing data dictionary | `ShortTermRentalRegistration` | nyc.gov HTML | ✅ `abkk-hidd` (but omits `Revoked`) |
| 3 | Prohibited Buildings List (XLSX, 2026-10-13; 76,385 rows) | `ProhibitedBuilding` | nyc.gov Excel | ✅ `mg6v-5sva` |
| 4 | Class B Multiple Dwelling List (XLSX, 2026-09-24; 2 sheets) | `ClassBMultipleDwelling` | nyc.gov Excel | ✅ `69ex-gps3` |
| 5 | Request to Review Class B form | `ClassBMultipleDwelling` | PDF | ❌ gap (paper) |
| 6 | Building address search | `ProhibitedBuilding` / `ClassBMultipleDwelling` | Salesforce portal (public page) | 🟡 same lists, no API |
| 7 | Booking-service listing verification | `ListingVerification` | OSE ↔ platforms (private) | 🟡 derivable from `abkk-hidd` |
| 8 | Prohibited Buildings List application | `ProhibitedBuildingApplication` | Salesforce portal (NYC.ID) | ❌ gap |
| 9 | Illegal short-term rental complaint | `IllegalRentalComplaint` | 311 → DOB | 🟡 `erm2-nwe9` (DOB SPIT descriptor) |
| 10 | Hosting FAQ / tips / before-you-apply (+9 MP4 videos) | (eligibility rules) | nyc.gov HTML | — |
| 11 | Reporting Law (quarterly platform transaction reports) | — | private to OSE | ❌ correctly private; no aggregates |
| 12 | **Apply to register as a host ($145)** | `ShortTermRentalRegistrationApplication` | Salesforce portal (NYC.ID) | ❌ **net-new** |
| 13 | **Report an illegal short-term rental** | `IllegalRentalComplaint` | 311 phone/text/form | ❌ **net-new** |

## APIs & vendors observed (see [apis-observed.md](apis-observed.md), [tech-stack.md](tech-stack.md))

- **Salesforce Experience Cloud** (org `strr`, tenant `00D8y0000008ar0`): the registration and Prohibited Buildings List portal. It uses Aura framework calls only, with no documented API.
- **NYC.ID on SAP Customer Data Cloud (Gigya)**: SAML identity provider for the portal (`fidm.us1.gigya.com`).
- **Booking-service verification system**: described by OSE, never observed.
- **NYC311** (Dynamics portal) → **DOB** for complaints.
- **Socrata SODA**: 3 OSE datasets, plus `erm2-nwe9` for the complaint trail.
- nyc.gov **Livesite** behind **Akamai**, with **Dynatrace** RUM and **AWS ALB**.

## Reverse-engineered entities

`ShortTermRentalRegistration` (with `RegisteredListing`) · `ListingVerification` (derived) · `ProhibitedBuilding` · `ClassBMultipleDwelling` · `IllegalRentalComplaint` · `ShortTermRentalRegistrationApplication` (net-new write). Join keys: **BIN** (on every OSE dataset, the same key DOB and HPD use), **BBL**, the registration number (`OSE-STRREG-0000001`), and the geography spine (borough, community board, council district, census tract 2020, NTA 2020).

## Next

1. **JSON Schema** per entity, reconciling the Excel columns with the Open Data columns ([schemas/](schemas/)). Done.
2. **OpenAPI** with registrations, listings, verification, Prohibited Buildings, Class B and complaints as resources, plus the net-new `POST /registration-applications` and `POST /complaints` ([openapi/ose.yaml](openapi/ose.yaml)). Done.
3. **MCP** artifact: `find_str_registrations`, `get_str_registration`, `find_registered_listings`, `verify_str_listing`, `find_class_b_dwellings`, `find_prohibited_buildings`, `get_prohibited_building`, `find_illegal_rental_complaints`, `list_my_registration_applications`, `create_registration_application`, `report_illegal_rental` ([mcp/ose-mcp.json](mcp/ose-mcp.json)). Done.
