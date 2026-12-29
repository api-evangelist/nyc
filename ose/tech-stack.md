# Technology & Vendor Inventory — Mayor's Office of Special Enforcement (OSE)

This file lists what OSE's public surfaces are built on and which third parties they depend on. It was fingerprinted from response headers, page markup, the portal's Content-Security-Policy and its Aura bootstrap bundles during the crawl on 2026-12-29. OSE has a **two-part presence**: a brochure site on the standard nyc.gov platform, and a **Salesforce Experience Cloud** portal where the actual short-term rental transactions happen. Complaints go through neither of them. They go through **NYC311** to **DOB**.

## Front doors

| Surface | URL | What it does |
|---|---|---|
| OSE site | `www.nyc.gov/site/specialenforcement/` | 14 pages: about, Local Law 18, before-you-apply, FAQ, tips, enforcement, Prohibited Buildings List, registration data, rules, Class B list, Reporting Law, resources. Links three Excel files and one PDF. |
| **STR Registration portal** | **`strr-portal.ose.nyc.gov/s/`** | Host registration and renewal, listing disclosure, the $145 fee, OSE requests for more information, the Prohibited Buildings List application, and a public building-address search |
| Complaints | `portal.311.nyc.gov/article/?kanumber=KA-02317` | 311 article; "These reports are submitted to the Department of Buildings. They are handled by the Office of Special Enforcement." |
| Videos | `s-media.nyc.gov/agencies/specialenforcement/0N-*.mp4` | 9 instructional MP4s linked from the tips page (not downloaded) |

## STR Registration portal (strr-portal.ose.nyc.gov)

| Layer | Technology / Vendor | Evidence |
|---|---|---|
| Product | **Salesforce Experience Cloud** (Aura "siteforce:communityApp") | `Link:` header preloads `/s/sfsites/auraFW/javascript/…/aura_prod.js` and `app":"siteforce:communityApp"`; Aura serialization version `1-15.3.16011-b`; `x-sfdc-trace-flags` header; robots.txt is "default robots.txt for sfdc communities sites" |
| Org | My Domain **`strr`**, tenant **`00D8y0000008ar0`**, network `0DM8y00000001Ps` | `Report-To` / CSP report URI `https://strr.lightning.force.com/_/ContentDomainCSPNoAuth?tenantId=00D8y0000008ar0&networkId=0DM8y00000001Ps`; SAML Issuer `https://strr.my.salesforce.com` |
| Identity | **NYC.ID** via SAML to **SAP Customer Data Cloud (Gigya)** | `/s/home-page` → `/saml/authn-request.jsp?…samlSsoConfig=0LE8y00000000Ji` → **302** to `fidm.us1.gigya.com/saml/v2.0/3_vmpCA4…/idp/sso`; sitemap route `/s/osenycidsupportpage`. Followed no further. |
| Public routes | 9 in `/s/sitemap-view-1.xml` | `/s/`, `contactsupport`, `test`, `introduction`, `detailspage`, `additional-info-submission`, `str-paymentfailure`, `searchbuildingsaddress`, `osenycidsupportpage` |
| Payments | **Unverified.** CSP allows Salesforce Payments, Adyen, Stripe, PayPal and Google Pay | CSP `connect-src`/`frame-src` list `payments.salesforce.com`, `checkoutshopper-live.adyen.com`, `js.stripe.com`, `www.paypal.com`, `pay.google.com`. The `str-paymentfailure` route and the "$145, plus a small payment processing fee" text confirm online payment, not the processor. |
| Support chat | **Unverified.** CSP allows Salesforce Embedded Service / Messaging | `service.force.com/embeddedservice/`, `strr.my.salesforce-scrt.com` |
| Bot protection | **Google reCAPTCHA** (allowed and flagged) | CSP entries plus a `recaptchaEnabled` flag in the page bootstrap |
| Hosting | Salesforce (Hyperforce suggested, unverified) | CSP names `usa9014.sfdc-pu91w7.salesforce.com` and `cdn.content.aws-prod1-useast1.aws.sfdc.cl` |
| Custom code | not visible | the three bootstrap bundles (994 KB, 1.8 KB, 6.05 MB) hold no custom `c:` component or `apex://` controller names; custom components load per route at runtime |

## OSE site on nyc.gov

| Layer | Technology / Vendor | Evidence |
|---|---|---|
| CMS | **NYC.gov "Livesite"** (OpenText TeamSite) | `livesite-version: 22` header; `/iwov-resources/fixed-layout/` stylesheet |
| CDN / edge | **Akamai** | `x-akamai-transformed`, `server-timing: cdn-cache; desc=REVALIDATE`, `ak_p` |
| RUM / APM | **Dynatrace** + **Akamai mPulse** | `x-oneagent-js-injection: true`, `dtCookie`; `go-mpulse.net/boomerang/` |
| Load balancer | **AWS ALB** | `AWSALB` / `AWSALBCORS` cookies |
| App server | Java servlet container (inferred) | `JSESSIONID` cookie, `server: nginx` in front |
| Other | Google Translate widget | `translate.google.com/translate_a/element.js` |
| Data files | Excel on `nyc.gov/assets/specialenforcement/downloads/excel/` | 3 XLSX (294 KB, 3.07 MB, 365 KB) |

## The pattern: an owned check, shared privately

OSE's data model is simple and city-owned. A registration is keyed on a certificate number and pinned to a **BIN** and a unit. Two building lists (prohibited, and Class B / exempt) are keyed on **BIN**. Every booking service must check a listing against this model before taking a booking, and OSE built that verification together with the platforms. Everyone else gets the same data as monthly spreadsheets and a Socrata export, a portal page that answers one address at a time, and a complaint route that leaves OSE entirely and lands in DOB's 311 queue.

## Modernization implications

1. **Expose the verification.** A public, read-only `GET /verifications` (registration number + listing or address → registered / exempt / prohibited / unregistered) would let guests, neighbors, landlords and agents ask the question the platforms already ask. The [OpenAPI](openapi/ose.yaml) sketches it over today's Open Data.
2. **Automate the three datasets** (already promised for early 2027), keep one copy instead of Excel plus Socrata, and document the `Revoked` status.
3. **Give the transactions a contract.** Registration and complaint are the net-new writes. The portal's Salesforce org and DOB's SPIT queue remain the systems of record behind an owned API. An agent-native layer on top ([MCP artifact](mcp/ose-mcp.json)) is the low-hanging fruit.
