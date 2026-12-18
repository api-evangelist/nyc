# Technology & Vendor Inventory — NYC Opportunity

What the NYC Mayor's Office for Economic Opportunity's public surfaces are built on and which third parties they depend on — fingerprinted from response headers and page markup during the crawl (2026-12-18). NYC Opportunity runs **more distinct surfaces than most agencies**, and owns nearly all of them.

## Front doors

| Surface | URL | What it does |
|---|---|---|
| Informational site | `www.nyc.gov/site/opportunity/` | About, What We Do, Portfolio, Data Tools, Reports — content only |
| **ACCESS NYC** | `access.nyc.gov` | Benefit program pages + the eligibility screener (`/eligibility/`), 11 languages |
| **NYC Benefits Screening API** | `screeningapi.cityofnewyork.us` (+ `sandbox.`) | Household screening against the ACCESS NYC rules — token-gated |
| **Screening API docs** | `screeningapidocs.cityofnewyork.us` | Guide, request builder, bulk form, OpenAPI-driven reference |
| Data tools | `povertyatlas.nyc.gov`, `equity.nyc.gov`, `workforcedata.nyc.gov` | NYC Poverty Atlas, EquityNYC, Workforce Data Portal |

## Informational site (nyc.gov/site/opportunity)

| Layer | Technology / Vendor | Evidence |
|---|---|---|
| CDN / edge | **Akamai** | `server-timing: ak_p;…` |
| Web server | **nginx** | `server: nginx` |
| CMS platform | **NYC.gov shared publishing platform** ("Livesite") | `livesite-version: 22` |
| Real-user monitoring | **Dynatrace** | `x-oneagent-js-injection: true`, `server-timing: dtRpid/dtSInfo` |

Same NYC.gov chassis as every citywide agency site; no content API.

## ACCESS NYC (access.nyc.gov)

| Layer | Technology / Vendor | Evidence |
|---|---|---|
| Edge | **Cloudflare** | `server: cloudflare`, `cf-ray`, `cf-cache-status` |
| Hosting | **WP Engine** | `x-powered-by: WP Engine`; `wpe/cache-plugin/v1` REST namespace |
| CMS | **WordPress**, theme `access` | `/wp-content/themes/access/`; `/wp-json` |
| Localization | **WPML** | `wpml/v1`, `wpml/st/v1`, `wpml/tm/v1` namespaces; `/es/ /zh-hant/ /ru/ /bn/ /ht/ /ko/ /ar/ /fr/ /pl/ /ur/` |
| Other plugins | Relevanssi (search), Wordfence, Redirection, WP All Import, Air WP Sync | REST namespaces |
| Screener | bundled JS posting Drools JSON to `admin-ajax.php` (`action: "drools"`) | `assets/js/screener.*.js` |
| Rules engine | **Drools** (open source rules) | `github.com/NYCOpportunity/ACCESS-NYC-Rules`; Python replatform `benefits-screening-rules` |
| Bot defense | **Google reCAPTCHA Enterprise** | `grecaptcha.enterprise.execute` in screener |
| Error tracking / analytics | **Rollbar**; **Google Tag Manager** (`GTM-KL3B7LK`, `GTM-KRC5PCG`) + legacy UA tag | page markup |
| Uploads | AWS S3 (`access-nyc-s3-uploads.s3.amazonaws.com`) | page markup |

## NYC Benefits Screening API (screeningapi.cityofnewyork.us)

| Layer | Technology / Vendor | Evidence |
|---|---|---|
| Edge | **Amazon CloudFront** | `via: … cloudfront.net (CloudFront)`, `x-amz-cf-pop` |
| Gateway | **Amazon API Gateway** | `x-amz-apigw-id`, `x-amzn-errortype: MissingAuthenticationTokenException` |
| Compute | **AWS Lambda** (stated, not observed) | nyc.gov portfolio page: "hosted on Amazon Web Services through the NYC Office of Technology and Innovation … AWS Lambda" |
| Auth | Token in `Authorization` header from `POST /authToken` after a requested account | published OpenAPI `securitySchemes.ApiKeyAuth`; `401 Unauthorized` on `/eligibilityPrograms` (live and sandbox) |

## Screening API docs (screeningapidocs.cityofnewyork.us)

| Layer | Technology / Vendor | Evidence |
|---|---|---|
| Hosting | **GitHub Pages** | `server: GitHub.com`, `x-github-request-id` |
| Source | `github.com/CityOfNewYork/screeningapi-docs` (pushed 2026-12-03) | `js/main.js` loads raw.githubusercontent.com |
| Rendering | jQuery 3.5.1, Showdown 1.9.1, **swagger-ui-dist@3** (unpkg) | script tags |
| ⚠️ Third-party script | **`polyfill.io/v3/polyfill.min.js`** | script tag on every page — a domain taken over in the June 2024 supply-chain incident |
| Analytics | Google Analytics 4 (`G-7KL2D84LPQ`) | script tag |

## Data tools

| Site | Evidence |
|---|---|
| `povertyatlas.nyc.gov` ("NYC Poverty Measure") | Next.js (`/_next/` assets), React |
| `equity.nyc.gov` | `server: nginx`, React |
| `workforcedata.nyc.gov` | `server: nginx`, React; redirects to `/en/` |

None exposes a documented API.

## GitHub

`github.com/NYCOpportunity` — 24 public repos, most recently pushed: `ACCESS-NYC-Rules` (2026-12-03), `nyco-component-library` (2026-10), `benefits-screening-rules` (2026-10). The Screening API's docs live under the **CityOfNewYork** org instead. No public repo for the Screening API implementation was found.

## Modernization implications

1. **Open the API you already have.** Replace request-an-account + `/authToken` with self-serve keys; the spec, sandbox and rules are ready.
2. **Make the screen stateful.** Store results with ids and a rules version so a screen can be retrieved, audited and handed off.
3. **Fix the docs supply chain.** Remove the `polyfill.io` script tag.
4. **The net-new write is a handoff** — `createScreeningReferral`, carrying a screen into HRA's application ([../hra/](../hra/)).
