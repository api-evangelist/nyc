# Technology & Vendor Inventory — OCS

What the Mayor's Office of Community Safety and its four component offices are built on — fingerprinted from response headers and markup on 2026-12-18. The finding: **five front doors on four stacks**, none sharing a data layer.

## Five front doors

| Surface | URL | Owner |
|---|---|---|
| OCS umbrella site | `www.nyc.gov/communitysafety` (also `/main/office-of-community-safety`, which redirects there) | OCS |
| ONS site | `neighborhoodsafety.cityofnewyork.us` | Office of Neighborhood Safety (MAP, OPGV, Atlas, CMS) |
| OCMH site | `mentalhealth.cityofnewyork.us` (incl. `/b-heard`) | Office of Community Mental Health |
| OPHC site | `www.nyc.gov/site/stophate` | Office for the Prevention of Hate Crimes |
| ENDGBV site | `www.nyc.gov/content/endgbv/pages/` | Office to End Domestic and Gender-Based Violence |

## OCS umbrella (nyc.gov/communitysafety)

| Layer | Technology / Vendor | Evidence |
|---|---|---|
| CMS | **Adobe Experience Manager** | `/content/nycgov/communitysafety/en.html`, `etc.clientlibs`, `/content/dam/nycgov/office-of-community-safety/…`, `cmp-text` core components, `x-vhost: publish` |
| Media | **Adobe Dynamic Media** | `/adobe/dynamicmedia/deliver/…cmr-ayesha-delany-brumsey.jpg` |
| CDN / edge | **Akamai** (+ a Fastly-style cache tier) | `server-timing: ak_p`, `x-akamai-transformed`; `x-served-by: cache-iad-…`, `x-timer` |
| RUM | **Dynatrace** | `x-oneagent-js-injection: true`, `dtRpid` |
| Forms | AEM form + **Google reCAPTCHA** | Contact page text |

## Component-office sites

| Site | Stack | Evidence |
|---|---|---|
| ONS | **WordPress + Elementor (Pro) + Yoast**, **WP Engine**, **Cloudflare**, Wordfence, Google Site Kit, GA4 `G-4Z5D4H8ZSK` | `x-powered-by: WP Engine`, `server: cloudflare`, `/wp-json/` namespaces |
| OCMH | **WordPress + Yoast + WPForms**, **WP Engine**, **Cloudflare**, iThemes Security, Universal Analytics `UA-104074640-2` | headers + `/wp-json/` namespaces |
| OPHC | NYC.gov **Livesite** — nginx, Akamai, Dynatrace, Webtrends | `server: nginx`, `x-oneagent-js-injection`, `webtrends` |
| ENDGBV | `nyc.gov/content/…` path, nginx, Akamai, Webtrends | headers + markup |

Note OCMH still loads a Universal Analytics property, which Google retired in 2024 — that tag no longer collects.

## Contrast

- **OER** owns a real (if legacy) transaction system → *expose*.
- **OCS** owns an umbrella site and no system at all; its offices' sites were never consolidated → **converge**.

## Modernization implications

1. One OCS data contract with an `office` discriminator over partners, locations, crisis responses, indicators, grants.
2. Publish under the OCS label what is currently HTML-only (CMS roster) or unpublished (B-HEARD, CMS aggregates).
3. Retire or fold the WordPress sites; at minimum lock down their incidental REST surfaces.
4. Add the citizen front door, `requestSupport`, explicitly not an emergency channel.
