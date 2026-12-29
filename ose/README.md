# ose — Low-Hanging Fruit Assessment

Domain in the [NYC Exploration](../README.md) project. An outside-in [low-hanging-fruit assessment](https://apievangelist.com/2016/04/13/formalizing-my-approach-to-identifying-the-low-hanging-api-fruit/) of the **Mayor's Office of Special Enforcement (OSE)**, the multi-agency task force behind short-term rental registration (Local Law 18 of 2022) and illegal-rental enforcement, through the full design-first method: assessment → tech/vendor inventory → APIs-observed → Open Data crosswalk → JSON Schemas → OpenAPI → MCP artifact.

## Files

- [low-hanging-fruit.md](low-hanging-fruit.md) / [fruit.json](fruit.json): the fruit index. Registration, Prohibited Buildings and Class B Excel files; the registration portal and its public address search; the private booking-service verification; the 311 complaint route; and the two net-new writes.
- [tech-stack.md](tech-stack.md): technology & vendor inventory. NYC.gov **Livesite** behind Akamai/Dynatrace for the site; **Salesforce Experience Cloud** (org `strr`) behind **NYC.ID on SAP Gigya** for the portal.
- [apis-observed.md](apis-observed.md): a **partner-only verification system**, a portal that speaks only Salesforce **Aura**, and **Socrata SODA** with three current but hand-updated datasets.
- [crosswalk.md](crosswalk.md): fruit ↔ APIs ↔ Open Data (3 OSE datasets + the 311 trail), with joins to DOB and HPD on BIN/BBL.
- [opendata-ose.md](opendata-ose.md) / [opendata-ose.json](opendata-ose.json): all 3 OSE Open Data assets with row counts, staleness, automation flag and column schemas.
- [schemas/](schemas/): individual JSON Schema per object: `str-registration` · `registered-listing` · `listing-verification` · `prohibited-building` · `class-b-dwelling` · `illegal-rental-complaint` · `str-registration-application` (+ shared `_common`).
- [openapi/ose.yaml](openapi/ose.yaml): OpenAPI 3.1 contract `$ref`ing each object (9 paths / 11 operations).
- [mcp/ose-mcp.json](mcp/ose-mcp.json): design-first MCP server definition (11 agent tools; artifact, not a deployment).
- [bindings.json](bindings.json): each read operation bound to its Open Data source (4 bound, 4 partial, 1 no-source, 2 write).

## What was found

OSE's registry is **open**. The **check** run against it is **private**:

1. **The verification exists, for platforms only.** OSE "worked collaboratively with booking services to build and deploy the verification software" that confirms a listing is "legally exempt or validly registered before processing a transaction". This is the city's real short-term-rental API, and no public endpoint or documentation for it was found.
2. **The data is current, manual and BIN-keyed.** There are **3** OSE Open Data assets, all updated **2026-11-17** (42 days stale) and none automated ("monthly until work to automate updates is complete in early 2027"). `abkk-hidd` has **4,644** listing rows covering **3,861** registrations (**3,459** `Registered`). `mg6v-5sva` (Prohibited Buildings) has **76,425** address rows over **21,531** BINs. `69ex-gps3` (Class B) has **6,361** addresses. The nyc.gov pages still link older Excel copies of all three.
3. **The data drifts from its documentation.** The data dictionary names three statuses; the data has a fourth, **`Revoked`** (22). **17** `Registered` registrations are past their expiration date. `booking_platform` holds **19** free-text values; Airbnb is **94.7%** of listing rows (3,518 of 3,714).
4. **Complaints are not OSE's records.** The OSE home page sends complaints to 311, which files them **with DOB**. They appear as DOB `SPIT` / `Illegal Hotel Rooms In Residential Building`: **14,672** since 2020 and **1,984** in 2026. The 311 online forms were "currently unavailable" on 2026-12-29.
5. **Registration is a Salesforce portal.** It runs on `strr-portal.ose.nyc.gov` (Experience Cloud, tenant `00D8y0000008ar0`) behind NYC.ID SAML on `fidm.us1.gigya.com`, with a **$145** fee.

**The gap here is the contract, not the data.** A guest, neighbor or agent asking "is this Airbnb legal?" or "report the unit upstairs" has nothing to call, even though the city answers the first question for every booking platform on every booking.

**Reframe (vs. the earlier domains):**

| | HPD | MOME | NYC Service | **OSE** |
|---|---|---|---|---|
| Platform | Angular SPA over a private owned REST API | Livesite + ASP.NET E-Apply | HandsOn Connect over Salesforce | **Livesite + Salesforce Experience Cloud portal (NYC.ID/Gigya); complaints via 311 → DOB** |
| Core problem | owned API, not published | output open, intake locked | whole domain rented, copy frozen | **registry open, verification partner-only, intake in a portal and in DOB's queue** |
| Modernization verb | **expose** | **greenlight** | **reclaim** | **expose** |

The verb is reused from HPD, DSNY and NYPD on purpose. In each of those, the city already runs an owned interface that only a privileged client can reach. In HPD and NYPD that client is the agency's own front end; in OSE it is the booking platforms. The remedy is the same: publish the contract.

## Reverse-engineered entities

`ShortTermRentalRegistration` · `RegisteredListing` · `ListingVerification` (derived) · `ProhibitedBuilding` · `ClassBMultipleDwelling` · `IllegalRentalComplaint` (read + net-new write) · `ShortTermRentalRegistrationApplication` (net-new write). Join keys: **BIN** (every OSE dataset, shared with DOB and HPD), **BBL**, the registration number `OSE-STRREG-NNNNNNN`, and the geography spine (borough, community board, council district, census tract 2020, NTA 2020).

## Method & caveats

This was an outside-in crawl (browser UA, about 1 request/second), about 30 requests in all. On nyc.gov I fetched 14 OSE pages (`registration-law/str-registration.page` returned 404), the 3 Excel files and the Class B review PDF. On the portal I fetched the home page, `/s/searchbuildingsaddress`, the sitemap (9 routes), robots.txt and the three Aura bootstrap bundles (~8.8 MB). I also fetched the 311 article KA-02317. `/s/home-page` was followed only to its SAML redirect at Gigya; **no login, no form submission, no account.**

Not verified:
- The **verification system's** interface, host or protocol. It is known only from OSE's own description.
- What the **public address search** returns, and which Apex/Aura action backs it. The page is client-rendered, the bundles hold no custom component names, and I did not call the Aura endpoint.
- The **payment processor** and **support chat**. Salesforce Payments, Adyen, Stripe, PayPal and Embedded Service are only *allowed* by the portal's CSP.
- **Hyperforce** hosting, which the CSP host names suggest.
- The portal's real application fields and statuses. The `str-registration-application` schema is built from the published eligibility rules, not from the form.
- The 9 instructional MP4s, which were not downloaded.

Quality-of-life enforcement beyond short-term rentals (OSE's multi-agency inspections with DOB, FDNY, the Sheriff and NYPD) has no public data or web surface beyond the resources page; 311 rows with agency `OSE` exist only for COVID-era complaint types (2020–2022). The Open Data label was verified via the Socrata Discovery API (`Dataset-Information_Agency=Mayor's Office of Special Enforcement (OSE)` → 3 assets, no `href`/file assets). Row counts and distributions come from SODA aggregates, and columns from `/api/views/<id>.json`. Excel counts come from parsing the files.

## Status & next

- **Done (2026-12-29):** assessment ✅ · tech/vendor inventory ✅ · APIs-observed ✅ · Open Data crosswalk (3 datasets + 311) ✅ · JSON Schemas (7 + common) ✅ · OpenAPI 3.1 (9 paths/11 ops) ✅ · MCP artifact (11 tools) ✅ · bindings ✅.
- **Next:** a composite `verifyListing` that joins `abkk-hidd`, `69ex-gps3` and `mg6v-5sva` on BIN, which is beyond the one-dataset binding. Then ask OSE whether the booking-service verification can be published read-only. Then an example implementation of `report_illegal_rental` that hands off to 311 with structured listing fields.
