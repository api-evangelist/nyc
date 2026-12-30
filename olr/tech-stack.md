# Technology & Vendor Inventory — NYC Office of Labor Relations (OLR)

This file lists what OLR's public surfaces run on and which third parties they depend on, fingerprinted from response headers and page links on 2026-12-30, without logging in. **OLR runs one brochure site; its benefit services sit with vendors.**

## Front doors

| Surface | URL | What it does |
|---|---|---|
| OLR site | `www.nyc.gov/site/olr/` | About, Labor, EAP/FSA/MBF, Health Benefits, DCP/NYCE IRA, WorkWell; home plus 20 subpages fetched, all 200 |
| Downloads | `www.nyc.gov/assets/olr/downloads/pdf/` | Agreements, health plan summaries, personnel orders, forms; 173 links, all 200 |
| DCP accounts | `NYCDCP.VOYA.COM` | Linked from `deferred/dcp-interimlogin.page` |
| DCP appointments | `nycdcpappointments.timetap.com` | Appointment booking |
| Retiree health documents | `nycemployeebenefits.leapfile.net` | File upload |
| VDC program | `www.tiaa.org/public/ms/nyvdc/employee` | Voluntary Defined Contribution |
| WorkWell newsletter | `nyc.us18.list-manage.com` | Mailchimp signup on the WorkWell page |

## nyc.gov site

| Layer | Technology / Vendor | Evidence |
|---|---|---|
| CDN | Akamai | `server-timing: ak_p`, `x-akamai-transformed` |
| Origin | nginx | `server: nginx` |
| CMS | nyc.gov Livesite | `livesite-version: 22`, `/site/olr/….page` URLs |
| RUM | Dynatrace | `x-oneagent-js-injection`, `dtRpid` server-timing |
| Translation | Google Translate widget | `googleTranslateElementInit` in page script |

The site footer reads "© City of New York. 2025".

## Back-office systems and vendors named

| System / vendor | Where |
|---|---|
| Voya | DCP login page link (recordkeeper) |
| Health carriers (EmblemHealth, Anthem, Aetna, UnitedHealthcare, MetroPlus, Humana, Cigna, Elderplan, AvMed, Florida Blue) | Health pages link out to each |
| NYCE PPO | `nyceppo.com` |
| nyceplans.org | DCP net pay calculator links |

## Data

| Store | Owner | Notes |
|---|---|---|
| NYC Open Data (Socrata) | OLR label | 1 dataset: `w65z-zif5` (DCP finances) |
| NYC Open Data (Socrata) | DCAS | `nzjr-3966` carries union and bargaining unit per title |
