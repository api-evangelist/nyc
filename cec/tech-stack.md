# Technology & Vendor Inventory — NYC Civic Engagement Commission (CEC)

This file lists what CEC's public surfaces are built on and which third parties they depend on. It was fingerprinted from response headers, DNS, page markup, linked scripts, client bundles and file metadata during the crawl on 2026-12-29. CEC has **one site on the standard nyc.gov platform** and **one open-source participation platform** (Decidim) for The People's Money. Around them, the vote itself, the results pages, the voting-site map and several intake forms are separate vendor or SaaS surfaces, and some changed from one cycle to the next.

## Front doors

| Surface | URL | What it does |
|---|---|---|
| CEC site | `www.nyc.gov/site/civicengagement/` | 170 pages returned 200: about, commissioners and staff bios, VLA program, The People's Money, TRIE, community boards, 50 meeting-notice pages, 3 hearing pages, resolutions, annual reports, newsletters, contact. Links 181 PDFs and 73 DOC/DOCX/RTF/TXT/PPTX files. |
| Broken links | `…/voting/how-to-vote.page`, `…/about/artist-in-residence.page` | **404** on 2026-12-29, both linked from CEC pages |
| The People's Money | `www.participate.nyc.gov` | Ideas, borough assemblies, ballots, winners, projects for 5 cycles |
| Detailed results | `cec.blueberrypop.com/2026/results`, `cec2025.blueberrypop.com/results` | Per-borough result pages "powered by Blueberry Pop" |
| Online ballot (earlier cycles) | `cecpb.decision21.org/the-peoples-money-2023`, `…-2024` | Linked from CEC pages for the 2023 and 2024 cycles |
| Voting locations map | `black-bay-0df4d080f.4.azurestaticapps.net` (iframe on participate.nyc.gov) | Ballot boxes and voting events for 2026 |
| Contact; Identifying Information complaint | `…/about/contact.page`, `…/about/identifying-information-complaint-form.page` | nyc-mailform |

## CEC site on nyc.gov

| Layer | Technology / Vendor | Evidence |
|---|---|---|
| CMS | **NYC.gov "Livesite"** (OpenText TeamSite) | `livesite-version: 22` |
| CDN / edge | **Akamai** | `x-akamai-transformed`, `server-timing: cdn-cache; desc=REVALIDATE`, `ak_p` |
| RUM / APM | **Dynatrace** | `x-oneagent-js-injection: true`, `dtCookie` |
| Load balancer | **AWS ALB** | `AWSALB` / `AWSALBCORS` cookies |
| App server | Java servlet container (inferred) | `JSESSIONID`, `server: nginx` |
| Forms | **nyc-mailform** + Google reCAPTCHA | contact form "Civic Engagement Questions and Comments" and `email-identifying-information` both post to `apps.nyc.gov/nyc-mailform/validation`. The complaint form says complaint information may be shared by "BOC", another agency's acronym. |
| Newsletter | **Mailchimp** sign-up; archive of 58 HTML issues under `/assets/civicengagement/newsletters/` | `mailchi.mp/cec/…`; one archive link has no extension, one contains `%20` |
| Meetings & trainings | **WebEx** (`civicengagement.webex.com`) for Commission meetings; **Zoom** registration links for community board trainings | 18 WebEx links, 8 Zoom registration links |
| Other forms | **Airtable** (Request for Engagement), **Microsoft Forms** (CEC Volunteer Interest), **Google Forms** | `airtable.com/appzqc9WPykyZ3tSG/…/form`; `forms.cloud.microsoft/…`; `docs.google.com/forms/…` |
| Files | **Google Drive** and **Dropbox** shared folders linked from pages | press/media folders |
| Link hygiene | **Outlook SafeLinks** wrappers in published links | 4 `gcc02.safelinks.protection.outlook.com` links, each embedding a mailbox address and tenant ID |
| Video | YouTube | channel and embeds |

## Documents

| File | Tool that made it | Evidence |
|---|---|---|
| CEC 2026 Annual Report | **Canva** | 87 pages, created 2026-10-06; poll-site appendices C and D are embedded images |
| CEC 2025 Annual Report | **Canva** | 88 pages, created 2025-10-21 |
| VLA Final Methodology Procedures (amended 2026-04-30) | Word for Microsoft 365 | 5 pages, created 2026-05-18 |
| VLA methodology (2020 original) | Word on macOS (Quartz PDFContext) | 26 pages, created 2020-04-01 |
| Dec 9, 2026 Commission deck | **Google Slides** export | 30 pages |
| TRIE neighborhoods, partner directory, deliverables | **Google Docs** (Skia/PDF) | 3, 3 and 14 pages |
| Language Access Implementation Plan 2024 | **iLovePDF** | 22 pages |
| PB Rules Resolution 2023 | Aspose.Words for .NET | 5 pages |
| Minutes, transcripts | Word (PDF, DOCX), RTF, TXT | five formats across 2019-2026 |

## participate.nyc.gov (The People's Money)

| Layer | Technology / Vendor | Evidence |
|---|---|---|
| Platform | **Decidim** (Ruby on Rails, open source, AGPL) with **decidim_awesome** (custom proposal fields) | `/decidim-packs/…`, `decidim_core`, `DecidimAwesome`, `data-generator="decidim_awesome" data-version="0.14.5"` in proposal bodies; footer links `github.com/decidim/decidim`; GraphQL types `taxonomies` (a Decidim 0.30-era model) |
| Hosting | **AWS** Elastic Load Balancer, us-east-1 | `www.participate.nyc.gov` → `lb-cec-participate-prd-….us-east-1.elb.amazonaws.com`; CSP names `participate-prd.nyc.gov` |
| Storage | **Amazon S3** bucket `decidim-lite-prd` | presigned asset URLs (with temporary session tokens, as presigned URLs carry) on every page |
| API | **Decidim GraphQL** at `/api` | public read queries answered; introspection disabled; `decidim { version }` returns null; `applicationName` is the framework default "My Application Name" |
| Maps / geocoding | **HERE** | CSP `*.hereapi.com` |
| Analytics | **Google Analytics 4** | `googletagmanager.com/gtag/js?id=G-…` |
| Third parties in CSP | Airtable, Mailchimp, YouTube, Vimeo, Jitsi (`meet.jit.si`), Twitch, Intergram chat widget, `argus.osp.cat`, two Azure Static Web Apps | `content-security-policy` header |
| Embeds | **Airtable** views (e.g. cycle 5 IG workshops); the Azure voting-locations map | iframes on component pages |

## Vote, results and voting-site vendors

| Capability | Platform | Evidence / status |
|---|---|---|
| Online ballot, 2023 and 2024 cycles | **Decision21** (`cecpb.decision21.org`): React SPA on **Firebase Hosting** with **Firebase Realtime Database**, Google reCAPTCHA (and Enterprise), SMS/phone verification, **Mapbox**, **Cloudinary**, **Sentry** | `server: Google Frontend`, DNS 199.36.158.100; bundle `main.62791e35.js` (5.4 MB) names `d21p-production-…firebaseio.com`; page `lang="cs"`; the same bundle references `vote.pbnyc.org/pbnyc-vote-2024`, the Council's PBNYC vote. Not voted. |
| Results, 2025 and 2026 | **Blueberry Pop** (`cec.blueberrypop.com`, `cec2025.blueberrypop.com`): **Next.js** (Turbopack) behind Envoy on **Google Cloud**; Firebase client code, reCAPTCHA | `x-powered-by: Next.js`, `via: 1.1 google`, route `vote_participate_nyc_gov`; 13 non-English language versions; script-rendered; served HTML is a placeholder template |
| Voting locations | **Azure Static Web Apps** + **Azure Functions** (`/api/GetAirtableData`, `/api/GeocodeAddress`) over **Airtable**; Leaflet, CARTO basemap, Bootstrap, Google Translate | 292 Airtable records returned as JSON |
| Interpreters | **The Big Word** (named on CEC's page as the interpreter vendor; recruitment by emailed resume) | not contacted |

Client bundles of the vendor sites carry public client configuration (map and backend identifiers, as such apps do). They were not used.

## The pattern: a real platform, and tallies everywhere else

CEC chose an open-source participation platform with an API and runs it on a City-named load balancer. That is a sound foundation. The fragmentation is around it: the ballot moved from Decision21 to another vendor between cycles, the results moved to a third site, the voting-site list lives in an Airtable base, the interpreter tallies end up as images in a Canva report, and the language data on Open Data stopped in 2022.
