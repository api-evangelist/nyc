# Technology & Vendor Inventory — NYC Service

This file lists what NYC Service's public surfaces are built on and which third parties they depend on. It was fingerprinted from response headers, page markup and the site's JavaScript bundle during the crawl on 2026-12-29. NYC Service is a **vendor-hosted domain**. Its nyc.gov site is retired, and the whole public presence, from listings to sign-up, runs on **HandsOn Connect**, a packaged volunteer-management product built on **Salesforce**.

## Front doors

| Surface | URL | What it does |
|---|---|---|
| Retired nyc.gov site | `www.nyc.gov/site/nycservice/index.page` | **404** |
| Legacy nyc.gov stub | `www.nyc.gov/nycservice` → `/html/mvc/html/nycservice/nycservice.shtml` → `/html/nycservice/home.html` | 3.4 KB pages whose only job is a `meta refresh` to `www.nycservice.org` |
| **Volunteer platform** | **`www.nycservice.org`** (`nycservice.org` 301s here) | Everything: opportunity search, events, organization profiles, volunteer and organization registration, sign-up, reports |

## Volunteer platform (www.nycservice.org)

| Layer | Technology / Vendor | Evidence |
|---|---|---|
| Product | **HandsOn Connect** | `<meta name="generator" content="HandsOn Connect">`; CSS/JS/images on `cdn0.handsonconnect.org` (`psstyles/prod/0303/site_1190/…`, `jsfiles/prodhoc4/0303/psll-01282/…`); links to sibling `ps0303.handsonconnect.org` and `psll-01282.handsonconnect.org` hosts |
| Tenant identifiers | site **1190**, affiliate **0303** | `SiteId:1190` in the `Languages` cookie; `"AffiliateOrganizationID":"0303"` on every listing |
| Application framework | **ASP.NET MVC** (inferred) | `__RequestVerificationToken` antiforgery cookie; `/bundles/<name>?v=<hash>` script bundling; `/BlockAdminCMS/`, `/PageAdminCMS/`, `/MenuAdminCMS/` controller paths in the markup |
| System of record | **Salesforce** | record IDs `a1qQq…` (occurrences) and `001…` (Accounts, i.e. organizations); registration forms carry hidden `sf_object` = `Contact` / `Account` and `sf_field` values, including the **`LLSHOC__`** managed-package namespace (`LLSHOC__Interests__c`, `LLSHOC__Federal_EIN__c`, …); the main JS bundle mentions "salesforce" 1,361 times |
| Document hosting | **Salesforce Content Distribution** | 24 report links to `df2000001ms2meag.my.salesforce.com/sfc/p/…`, which return a Salesforce viewer page (`noindex, nofollow`) |
| Web server | **nginx** | `Server: nginx`; `X-Cache-Status: Desktop:1:BYPASS` (a page cache, vendor-side) |
| CDN | none observed on the HTML | no Akamai/Cloudflare/CloudFront headers on `www.nycservice.org`; static assets come from `cdn0.handsonconnect.org` and `cdn0.llamasite.com` |
| Analytics | **Google Analytics** | `gtag` config for `UA-3334112-3`, `UA-23258225-5`, `G-12KCT3MLXK`, `G-VE4B3J7SSN` |
| Bot protection | **Google reCAPTCHA v3** | `recaptcha/api.js?render=6LcITKEU…` |
| Other scripts | **ShareThis**, **Google Translate**, **CKEditor**, jQuery, Moment | script srcs |
| Newsletter | **SendGrid (Twilio) hosted forms** | two `cdn.forms-content-1.sg-form.com/<uuid>` links in the footer |

## Retired nyc.gov stub

| Layer | Technology / Vendor | Evidence |
|---|---|---|
| CDN / edge | **Akamai** | `server-timing: cdn-cache; desc=HIT`, `ak_p` timing |
| RUM | **Akamai mPulse** | `s.go-mpulse.net/boomerang/` snippet in the stub |
| Load balancer | **AWS ALB** | `AWSALB` / `AWSALBCORS` cookies on the `/site/nycservice/` 404 |
| Web server | **nginx** | `server: nginx` |

## The inversion: data of record rented, city copy frozen

The volunteer-matching data NYC Service actually operates on has three parts: occurrences, the organizations offering them, and the volunteers who sign up. All three live in a Salesforce org reached through HandsOn Connect. The live search returned **204** occurrences from **84** organizations. The city's published copy on NYC Open Data is a set of exports that stopped in **2018 and 2019**. Those exports use keys the live system does not use (`opportunity_id` integers, or no key at all), and in one case the labels are shifted onto the wrong columns.

## Modernization implications

1. **The gap is ownership, not existence.** The data is structured and current, but it lives in a rented system, and the only programmatic way in is an undocumented vendor AJAX endpoint.
2. **Reclaim the matching data behind an owned contract.** A NYC Service API ([OpenAPI](openapi/nycservice.yaml)) should publish live opportunities and partner organizations, with the historical counts and survey as clean resources. It should also expose the net-new write, a **VolunteerSignup**, so that sign-up is not reachable only through a HandsOn Connect login.
3. **Re-establish the Open Data pipeline.** A scheduled export from the system of record would replace the frozen `shpd-5q9m` / `i4kb-6ab6` snapshots, with stable keys and correct column labels. An agent-native contract on top ([MCP artifact](mcp/nycservice-mcp.json)) is the low-hanging fruit.
