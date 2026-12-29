# APIs Observed While Crawling — Mayor's Office of Special Enforcement (OSE)

This file lists the backend and service APIs that OSE's surfaces call or expose, as surfaced during the crawl on 2026-12-29. **The API that matters most is the one I could not see.** OSE describes a verification system that booking services use to check every listing before taking a booking. No public endpoint, documentation or host name for it was found. The portal is a Salesforce Experience Cloud app that talks only Aura. The open surface is Socrata, with three current but hand-updated datasets. Machine-readable index: [fruit.json](fruit.json) `apis_observed`.

| API / endpoint | Type | Owner | Public? | Notes |
|---|---|---|---|---|
| **Booking-service verification system** | Partner verification (described, **not observed**) | OSE | **No** | `enforcement.page`: booking services verify "that a listing is either legally exempt or validly registered before processing a transaction"; OSE "worked collaboratively with booking services to build and deploy the verification software". The interface, protocol and host are unknown. |
| `strr-portal.ose.nyc.gov/s/sfsites/aura` | Salesforce Aura framework endpoint | OSE Salesforce org `strr` | Framework-internal | Every portal interaction goes through Aura actions. I fetched the bootstrap bundles (~8.8 MB) but **did not call** the endpoint. The bundles hold no custom component or Apex controller names, so the backend of the address search is unidentified. |
| `strr-portal.ose.nyc.gov/s/searchbuildingsaddress` | Public lookup page | OSE | Yes, no login | A client-rendered building-address search, linked from the FAQ. **Not run**; its response shape is unknown. |
| `strr-portal.ose.nyc.gov/saml/authn-request.jsp` → `fidm.us1.gigya.com/saml/v2.0/…/idp/sso` | SAML SSO (NYC.ID) | NYC.ID on SAP Gigya | Login wall | Guards registration, renewal, payment and the Prohibited Buildings List application. |
| `portal.311.nyc.gov/article/?kanumber=KA-02317` | 311 service request (Dynamics portal) | NYC311 → **DOB** | Form (offline on 2026-12-29) | "Report an illegal short-term rental." The form takes the address, unit, and listing URLs as free text. The page displayed "NYC311 Online Service Request forms are currently unavailable". |
| **`data.cityofnewyork.us` (SODA): `abkk-hidd`, `mg6v-5sva`, `69ex-gps3`** | Open Data API | NYC (Socrata / Tyler) | **Yes, open** | The only documented OSE API. All three were updated 2026-11-17, with `Automation: No`. |
| `data.cityofnewyork.us/resource/erm2-nwe9.json` | Open Data API (311) | NYC311 | Yes | The complaint trail: `descriptor = 'Illegal Hotel Rooms In Residential Building'`, agency **DOB**, 14,672 rows (2020-01-01 → 2026-12-27). Rows with agency `OSE` exist only for COVID-era complaint types (2020–2022). |
| `nyc.gov/assets/specialenforcement/downloads/excel/*.xlsx` | Static files | OSE | Yes | Excel copies of all three lists, older than Open Data. |

## Takeaways

- **There is a verification API, and it is partner-only.** The rule is simple: a listing is legal if it has a valid registration for the unit, or the building is Class B. The data behind it is already public. Exposing the check is a contract problem, not a data problem.
- **No API for the transactions.** Registering ($145, NYC.ID, Salesforce) and filing a Prohibited Buildings List application happen only in the portal. Reporting an illegal rental happens only through 311, and lands with DOB, not OSE.
- **Open data is the strongest surface here.** Unlike most Mayor's-office domains, OSE's three datasets are current, keyed on BIN and carry BBL and the geography spine. They are monthly and manual, though, and the registration file is listing-level with no listing key.
- **No agent-native surface.** The [OpenAPI](openapi/ose.yaml) and [MCP artifact](mcp/ose-mcp.json) here propose one owned contract with a public `verify_str_listing`, plus the net-new `create_registration_application` and `report_illegal_rental` writes.
