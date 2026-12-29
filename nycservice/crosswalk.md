# Crosswalk — Website/Portal Fruit ↔ APIs ↔ NYC Open Data (NYC Service)

This crosswalk maps the low-hanging fruit on **www.nycservice.org** (HandsOn Connect over Salesforce) to two things: (a) the **existing APIs**, meaning the vendor's internal search endpoints and Socrata SODA, and (b) the **6 NYC Service datasets** on NYC Open Data. Built 2026-12-29 from [fruit.json](fruit.json) × [opendata-nycservice.json](opendata-nycservice.json).

## The reframe: data of record rented, city copy frozen

- **Parks:** data-rich HTML on a legacy platform → *replatform + unify.*
- **DOE:** search rented to a vendor, backend hidden → *reclaim + unify.*
- **NYCHA:** reference data open, resident transactions locked in a vendor CRM → *unlock.*
- **MOME:** output is the busiest dataset in the city, intake locked in a portal → *greenlight.*
- **NYC Service:** the **whole domain**, including listings, organizations, volunteers and sign-up, runs in a rented Salesforce package, and the city's Open Data copy stopped in 2018/2019 → **reclaim the matching data.**

Most of this domain's fruit is **disconnected rather than missing**. Opportunities and organizations *are* published, just as frozen exports with keys the live system does not use. The real gaps are the reports library (only the 2019 count has data), the live events and campaign listings, and the sign-up transaction.

Coverage: ✅ strong open twin · 🟡 stale/partial (disconnect) · ❌ gap (no API, no data).

## Entity crosswalk

| Entity | Website / Portal | API today | Open Data | Cov. |
|---|---|---|---|---|
| `VolunteerOpportunity` (live) | `/search`, `/opportunity/{SID}`, `/events`, campaign pages | HandsOn Connect internal JSON (204 live) | `shpd-5q9m` (460, 2019), `bquu-z2ht` (665, 2018; all 2011 records) | 🟡 **disconnect**: no shared key, 7 years stale |
| `PartnerOrganization` | `/organization-detail/p/{001…}`, `/organization-registration` | vendor facets (84 names) | `i4kb-6ab6` (162, 2019) | 🟡 **disconnect**: name is the only join |
| `VolunteerCount` | reports library (2014–2019 PDFs) | — | `yunp-vs8g` + `72r6-mtgs` (2019 only, 544 rows each) | 🟡 2019 only; 2014–2018 are documents |
| `VolunteerismSurveyResult` | — | SODA | `irna-apch` (94,800 rows, 31 questions) | ✅ |
| `ServiceReport` | `/nyc_service_reports` (24 links) | Salesforce Content Distribution viewer | — | ❌ gap (no index, no direct files) |
| `Volunteer` (registrant) | `/Registration` (43 Contact fields) | form post only | — | ❌ gap (correctly private) |
| **`VolunteerSignup`** | opportunity page → login → sign up | **HandsOn Connect UI only** | — | ❌ **net-new** |

## Gaps vs disconnects

| Kind | Fruit | What fixes it |
|---|---|---|
| **Disconnect** | live opportunities ↔ `shpd-5q9m` / `bquu-z2ht` | A scheduled export from Salesforce that publishes the occurrence SID as the key, with correct column labels |
| **Disconnect** | live organizations ↔ `i4kb-6ab6` | The same export for Accounts, keyed on the Account ID |
| **Disconnect** | Volunteers Count PDFs 2014–2018 ↔ 2019 data | Publish the earlier editions in the `yunp-vs8g` shape |
| **Gap** | reports library | A `/reports` resource with titles, years and direct file URLs |
| **Gap** | sign-up | The net-new `POST /volunteer-signups` |

## The two sources, side by side

| Source | Strength | Weakness |
|---|---|---|
| **HandsOn Connect search (`/search/RetrieveFirstLoadForListingInSearch`)** | Live, structured, faceted; lat/long, schedule type, spots and volunteers still needed | Vendor-internal and undocumented, served as `text/html`; Salesforce IDs; no contract, no versioning; city does not own it |
| **Socrata SODA (6 datasets)** | Open, documented, city-run; geography spine (borough, CB, council district, NTA, BBL/BIN) | Frozen 2018–2021 except a one-off 2024 survey; shifted labels in `shpd-5q9m`; no stable keys; text-typed counts |

## Implications for the API-first + MCP proposal

1. **Publish live opportunities and organizations as owned resources** ([OpenAPI](openapi/nycservice.yaml)), keyed on the system-of-record IDs so that Open Data, the API and the site can be joined.
2. **Bind what can be bound today** to Open Data (organizations, historical opportunities, the 2019 counts, the 2024 survey) and mark the live listings as needing a source the city does not yet publish ([bindings.json](bindings.json)).
3. **Add the one net-new write**, `sign_up_to_volunteer` (VolunteerSignup), so a resident or agent can commit to an occurrence without a HandsOn Connect login screen.
4. **Keep the volunteer private.** Model `Volunteer` only as the identity on a signup, never as a published resource.
5. **MCP server**, so an agent can answer "what can I volunteer for in the Bronx this weekend?", "which organizations work on food insecurity near me?", and, the point, "sign me up for Saturday's shift."
