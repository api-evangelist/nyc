# Technology & Vendor Inventory — DOP

What the NYC Department of Probation's public surfaces are built on, fingerprinted from response headers and markup on 2026-12-18. DOP runs **no agency-specific application** that we could observe — two sites on the shared NYC.gov platform, a shared mail-form relay, and Socrata.

## Front doors

| Surface | URL | What it does |
|---|---|---|
| Informational site | `www.nyc.gov/site/probation/` | About, Services (Adult Court, Family Court, For Families, Programs), Community, Data, News, CRC, Careers |
| NeON site | `www.nyc.gov/site/neon/` | Neighborhood Opportunity Network: Nutrition Kitchen, Clothing Closet, Arts, Sports, Works, Photography |
| Contact / complaint forms | `apps.nyc.gov/nyc-mailform/validation` | Shared NYC.gov mail-form relay with Google reCAPTCHA |
| Open Data | `data.cityofnewyork.us` | 18 DOP datasets (Socrata) |
| FOIL | `a860-openrecords.nyc.gov` | Citywide OpenRecords (linked; returned 403 to our crawler) |

## Informational site

| Layer | Technology / Vendor | Evidence |
|---|---|---|
| CDN / edge | **Akamai** | `x-akamai-transformed`, `server-timing: ak_p`, `alt-svc: h3` |
| Web server | **nginx** | `server: nginx` |
| CMS platform | **NYC.gov shared "Livesite"** | `livesite-version: 22`; `/site/probation/` scheme |
| Real-user monitoring | **Dynatrace** | `x-oneagent-js-injection: true`, `server-timing: dtRpid/dtSInfo`, `ruxitagentjs_*.js` |
| Web analytics | **Webtrends** | `webtrends_v10.js`, `/assets/probation/js/agencies/agency-wt.js` |
| Front-end | jQuery 1.9.1 / jQuery UI 1.10.1, Modernizr 2.6.2, Google Translate widget | script tags |
| Maps | Google Maps JS API (Program Locator) | `maps.googleapis.com/maps/api/js?v=3.exp` |
| Forms | NYC mailform + **Google reCAPTCHA** | form action, reCAPTCHA notice |
| Security headers | CSP `frame-ancestors 'self' https://*.nyc.gov https://*.csc.nycnet`, `nosniff` | response headers |

Not observed on this crawl (unlike some peers): AWS ALB cookies. `robots.txt` disallows only `/html/misc/`.

## Content-quality signals

- FAQ page "Obtain information from the county court clerk?" answers with **lorem ipsum** placeholder text.
- Conditional Release Commission page: **"Page is under construction."**
- Footer reads © 2025.

## Modernization implications

1. **Refresh the place layer** — offices, NeON sites, programs, hours — as data, not prose.
2. **Consolidate** the 16 parallel metric tables behind three resources.
3. **Add one citizen write** (`NeonVolunteerOffer`) where the site already invites action.
4. Keep casework (PSI, supervision, violations) off the public surface.
