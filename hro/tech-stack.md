# Technology & Vendor Inventory — NYC Mayor's Office of Housing Recovery Operations (HRO) / CDBG-DR

This file lists what HRO's and the CDBG-DR program's public surfaces run on and which third parties they depend on. I fingerprinted them from response headers, page markup, linked scripts and PDF metadata on 2026-12-30. **HRO runs one brochure site and two service portals. OMB runs the CDBG-DR site.**

## Front doors

| Surface | URL | What it does |
|---|---|---|
| HRO site | `www.nyc.gov/site/housingrecovery/` | About, Back Home Unit, Disaster Recovery (Sandy, Ida, Report Damage), Preparedness (Resilient Acquisitions, Resources); 14 pages, all 200 |
| Build It Back (former) | `www.nyc.gov/site/builditback/index.page` | **404** on 2026-12-30 |
| CDBG-DR site | `www.nyc.gov/site/cdbgdr/` | OMB: Sandy, Ida, NDR, Action Plans, QPRs, environmental records, procurements, CPF; 18 pages, all 200. The home page displays "There was an error - check the logs for details" above its announcements |
| Back Home Portal | `backhome.nyc.gov` | Intake for tenants displaced by fire or vacate order |
| Report Damage Portal | `reportdamage.nyc.gov` | Activated after disasters, with NYC Emergency Management |
| Downloads | `www.nyc.gov/assets/housingrecovery/downloads/pdf/`, `www.nyc.gov/assets/cdbgdr/documents/` | PDFs |

## nyc.gov sites (HRO and CDBG-DR)

| Layer | Technology / Vendor | Evidence |
|---|---|---|
| CDN | Akamai | `server-timing: ak_p`, `x-akamai-transformed` |
| Origin | nginx; AWS ALB on assets | `server: nginx`; `AWSALB` cookies on PDF responses |
| CMS | nyc.gov Livesite (TeamSite) | `/site/<agency>/….page` URLs, `/iwov-resources/` stylesheet |
| Rendering | Server HTML; jQuery 1.9.1, jQuery UI 1.10.1, colorbox, modernizr | script tags |
| Document filter | `/assets/cdbgdr/js/agencies/documents.js` + `/assets/cdbgdr/js/quarterly-filter.js` | Sandy Action Plan amendment and QPR lists render in the browser from a JavaScript array |
| RUM / analytics | Dynatrace (ruxitagent, `x-oneagent-js-injection`), Webtrends v10 | headers, script tags |
| Translation | Google Translate element | `translate.google.com/translate_a/element.js` |
| Maps | Google Maps JS API | script tag on the QPR page |

## Service portals

| Portal | Platform | Evidence |
|---|---|---|
| `backhome.nyc.gov` | Microsoft Dynamics 365 portal / Power Pages on Azure App Service | `Dynamics365PortalAnalytics`, `ASP.NET_SessionId`, `ARRAffinity` cookies; `x-ms-request-id`; `/_portal/<guid>/Resources/ResourceManager`; `crm-lang` attributes |
| `reportdamage.nyc.gov` | Same | Same cookie set and markup; title "Home · Report Damage Portal" |

Neither portal was logged into and nothing was submitted.

## Documents

| Kind | Tooling | Evidence |
|---|---|---|
| Quarterly Performance Reports | HUD Disaster Recovery Grant Reporting (DRGR) export: JasperReports 6.16.0, iText 2.1.7 | Sandy QPR Q3 2026 (47 pp, created 2026-10-28) |
| HRO reports | Microsoft Word for Microsoft 365 | Build It Back 10-Year Report (4 pp, created 2026-02-12) |

## Contact and intake

| Channel | Notes |
|---|---|
| HRO general | Phone and a recovery.nyc.gov mailbox (published on the Contact page) |
| Back Home Unit | Phone, mailbox, and the portal intake form |
| FOIL | HRO FOIL mailbox and the City's Open Records site |
| CDBG-DR comments | OMB mailbox, post, voicemail, public hearings (Citizen Participation Plan) |
| Procurement | PASSPort, City Record, Checkbook NYC; a "Doing Business with HRO" form |

## Data

| Store | Owner | Notes |
|---|---|---|
| NYC Open Data (Socrata) | HRO label | 1 dataset (`ru7m-mpyz`), 2022 |
| NYC Open Data | OMB | `js7p-g9f6`, `38pn-tyf4` (quarterly, 2026), `h5f7-3btz` (2021) |
| NYC Open Data | SBS | `5xsi-dfpx` Sandy Inundation Zone (2015) |
| HUD DRGR | HUD | Source of QPRs and, since September 2025, of `38pn-tyf4` |
| ArcGIS Online | MOCEJ | Resilient Acquisitions maps linked from HRO's page |
