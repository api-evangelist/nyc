# Technology & Vendor Inventory — MOCS

Fingerprinted from response headers and page markup on 2026-12-18. The project-wide roll-up is in [TECHNOLOGY.md](../TECHNOLOGY.md) / [technology.html](../technology.html). PASSPort/Ivalua is not yet listed there.

## Four front doors

| Surface | URL | What it does |
|---|---|---|
| Informational site | `www.nyc.gov/site/mocs/` | About, PASSPort guides, opportunities, regulations (PPB rules), reporting |
| **PASSPort** | `passport.cityofnewyork.us` | The City's end-to-end procurement application: vendor enrollment, RFx, responses, awards, contracts, invoices. MOCS says it launched in 2017. |
| **PASSPort Public** | `a0333-passportpublic.nyc.gov` | Transparency dashboard (launched 2022): vendors, solicitations, contracts |
| The City Record Online | `a856-cityrecord.nyc.gov` | Official notices, including procurement; Open Data twin labeled DCAS |

## Evidence

| Surface | Layer | Technology / Vendor | Evidence |
|---|---|---|---|
| nyc.gov/site/mocs | Web server / edge | nginx, **Akamai** | `server: nginx`, `server-timing: ak_p` |
| | RUM | **Dynatrace** | `x-oneagent-js-injection: true`, `dtRpid`/`dtSInfo` |
| | Analytics | **Webtrends** | markup references |
| | Email | **GovDelivery** | `public.govdelivery.com/accounts/NYCMOCS` link |
| | Scheduling | **Microsoft 365 Bookings** | PASSPort office-hours link on `outlook.office365.com/book/` |
| PASSPort | Application | **Ivalua** | `/dist/css/ivalua.min.css` on the login page; Semantic UI |
| | Runtime | **ASP.NET** | `ASP.NET_SessionId` cookie, `page.aspx/en/...` routes; `Server:` header blanked |
| PASSPort Public | Hosting | **AWS S3** | `server: AmazonS3` |
| | UI | **DataTables**, **Highcharts**, Font Awesome 6.1.1 | script and style paths |
| | Analytics / i18n | **Google Analytics / GTM**, Google Translate | `gtag/js?id=G-…`, `GTM-…` |
| | Data | static JS arrays | `dataJs/rfxData.js`, `vendorData.js`, `contractData.js`, `chartData.js` |
| CROL | Server | **Microsoft-IIS/10.0**, **ASP.NET** MVC | `server`, `x-powered-by`, `/bundles/...` |
| | Analytics | Google Analytics; Google Translate | markup |

## Ownership read

MOCS owns PASSPort and PASSPort Public. PASSPort, however, is a commercial Ivalua product, so a public API would have to come from Ivalua's platform or from a layer in front of it. PASSPort Public's bundles can be wrapped today without touching PASSPort.
