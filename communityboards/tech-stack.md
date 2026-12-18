# Technology & Vendor Inventory — NYC Community Boards

What the 59 community boards' public web presence runs on. The starting point was every `CB Website` value in the CAU directory (`ruf7-3wgc`, 59 rows). On top of that, a **representative sample of 14 boards** was fingerprinted from response headers and page markup on 2026-12-18, two or three per borough. Unlike a single agency, this domain has **no common platform**.

## Platform census (all 59, from the CAU directory's `CB Website` field)

| Platform | Boards | Which (from directory) |
|---|--:|---|
| **NYC.gov Livesite** (`www1.nyc.gov/site/<boro>cbN`) | 33 | BX 1,3,4,7,8,10,11,12 · BK 1,2,3,4,6,7,13,15,16,18 · QN 1,2,4–14 (excluding 3) · MN 1 · SI 2 |
| **`cb<borough>.cityofnewyork.us`** (WordPress multisite) | 9 | MN 2,4,10,12 · BX 6 · BK 9,10,17 · QN 3 (`queenscb3.cityofnewyork.us`, a separate host) |
| **Independent site** | 10 | MN 5,6,8,9,11 · BK 5,8,11,12,14 |
| **Legacy nyc.gov URL** (`/html/…` or short URL; meta-refresh to Livesite) | 6 | MN 3,7 · BX 5,9 · SI 1,3 |
| **None listed** | 1 | BX 2 |

The directory itself is out of date: the six legacy URLs only work because they redirect. MN3, BX9 and SI1 were verified as 3 KB `meta refresh` stubs that point to `www1.nyc.gov/site/…`.

## Sample fingerprints (14 boards)

| Board | Final URL | Evidence | Platform |
|---|---|---|---|
| MN3 | nyc.gov/html/mancb3 → /site/manhattancb3 | AkamaiGHost, nginx, meta refresh | Legacy → Livesite |
| MN2 | cbmanhattan.cityofnewyork.us/cb2/ | `server: cloudflare`, `x-powered-by: WP Engine`, `/wp-json/` link, GTranslate | WP multisite |
| MN6 | cbsix.org | Cloudflare, `generator: WordPress 7.2`; REST namespaces contact-form-7, mc4wp (Mailchimp), pods, yoast; Airtable embeds; YouTube | Independent WordPress |
| MN9 | cb9m.org | `server: Apache`, `x-powered-by: PHP/8.1.34`, WordPress 7.2 | Independent WordPress |
| BX1 | nyc.gov/site/bronxcb1 | awselb/2.0, nginx; YouTube channel | Livesite |
| BX6 | cbbronx.cityofnewyork.us/cb6/ | Cloudflare, WP Engine, `/wp-json/` | WP multisite |
| BX9 | nyc.gov/html/bxcb9 → /site/bronxcb9 | Akamai, meta refresh | Legacy → Livesite |
| BK6 | nyc.gov/site/brooklyncb6 | AkamaiGHost, awselb/2.0, nginx, `livesite-version: 22` | Livesite |
| BK8 | brooklyncb8.org | `Server: Apache`, wp-content, `/wp-json/`, GTranslate, YouTube | Independent WordPress |
| BK10 | cbbrooklyn.cityofnewyork.us/cb10/ | Cloudflare, WP Engine; The Events Calendar (`tribe/events/v1`), Wordfence, Zapier/Power Automate namespaces; Constant Contact signup | WP multisite |
| QN3 | queenscb3.cityofnewyork.us | `202` + `/.well-known/sgcaptcha/` meta refresh (SiteGround anti-bot) | SiteGround-hosted (content not reachable) |
| QN7 | nyc.gov/site/queenscb7 | awselb/2.0, nginx | Livesite |
| SI1 | nyc.gov/sicb1 → /site/statenislandcb1 | Akamai, meta refresh | Legacy → Livesite |
| SI2 | nyc.gov/site/statenislandcb2 | awselb/2.0, nginx | Livesite |

`cbbrooklyn.cityofnewyork.us/robots.txt` sets `Crawl-delay: 10` and publishes a `wp-sitemap.xml`; that delay was honored. `www.nyc.gov/robots.txt` disallows only `/html/misc/`.

## Shared / adjacent platforms

| Surface | Technology | Evidence |
|---|---|---|
| DCP Community District Profiles (`communityprofiles.planning.nyc.gov`) | Ember app (`labs-community-portal`) on **Netlify**; Mapbox GL; CARTO SQL (`planninglabs.carto.com`); TrackJS; DCP geosearch and layers APIs | `X-Nf-Request-Id` header; JS bundle |
| Needs statements | **GitHub** repo `NYCPlanning/labs-cd-needs-statements` (PDFs) | GitHub API tree: 103 entries |
| Profile indicator CSVs | **DigitalOcean Spaces** `edm-publishing.nyc3…/db-community-profiles/latest/output/*.csv` | **403 AccessDenied** on 2026-12-18 |
| Membership application (Brooklyn BP) | **JotForm** + PDF; Microsoft Forms for the info-session sign-up | brooklynbp.nyc.gov/community-boards/ |
| Open data | **Socrata (Tyler)** | Discovery API |

## Third-party services seen on board sites (sample)

YouTube (meeting video: BX1, MN2, MN6, BK8, BK10), GTranslate (MN2, BX6, BK8, BK10), Constant Contact (BK10), Mailchimp for WP (MN6), Airtable (MN6), Wordfence (multisite + MN6), Google Docs viewer (MN6, for DCP basemaps). **Every board picks its own tools.**
