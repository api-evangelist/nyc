# Low-Hanging Fruit Index — MOCS

**Agency:** New York City Mayor's Office of Contract Services (MOCS)
**Assessed:** 2026-12-18
**Method:** Outside-in crawl (browser UA). Fingerprinted `nyc.gov/site/mocs`, PASSPort (`passport.cityofnewyork.us`), PASSPort Public (`a0333-passportpublic.nyc.gov`) and The City Record Online (`a856-cityrecord.nyc.gov`). Pulled all 47 MOCS Open Data assets via the Socrata Discovery API.

Companion artifacts: [tech-stack.md](tech-stack.md), [apis-observed.md](apis-observed.md), [crosswalk.md](crosswalk.md), [opendata-mocs.md](opendata-mocs.md).

## Headline findings

1. **The live procurement data is published every day, as JavaScript.** PASSPort Public ships 12,772 solicitations, 37,813 vendors and 64,369 contracts as three JS arrays (`dataJs/rfxData.js`, `vendorData.js`, `contractData.js`).
2. **None of it is on Open Data, and the Open Data that exists is stale.** 45 of the 47 MOCS assets have not been updated in over a year. Only the Doing Business tables are live.
3. **PASSPort is an Ivalua product with no public API.** Vendor enrollment and bid/proposal submission are UI-only.
4. **Adjacent publishers:** City Record Online data is DCAS's (`dg92-zbpx`); spend is in the Comptroller's Checkbook NYC.

> **Reframe:** DDC = thin data on systems it doesn't own → *surface.* **MOCS = complete, daily data in the wrong shape → *unbundle.***

## The fruit

| # | Name | Entity | Where the data lives | Open Data twin |
|---|---|---|---|---|
| 1 | Solicitations (RFx) | `Solicitation` | PASSPort Public `rfxData.js` | ❌ only historical `9k82-ys7w` |
| 2 | PASSPort Vendors | `Vendor` | PASSPort Public `vendorData.js` | 🟡 `irs3-wn2g` (2020) |
| 3 | Contracts | `Contract` | PASSPort Public `contractData.js` | 🟡 snapshots (`5w2t-dbac`, `7pza-ynkh`, `rqvv-d722`) |
| 4 | Doing Business Database | `DoingBusinessEntity` | SODA | ✅ `72mk-a8z7`, `2sps-j9st` (Monthly) |
| 5 | Discretionary Award Tracker | `DiscretionaryAward` | SODA | 🟡 `ujre-m2tj` (2021) |
| 6 | City Record procurement notices | `CityRecordNotice` | CROL | 🟡 `dg92-zbpx` (DCAS) |
| 7 | **Submit a bid / proposal** | `ProposalSubmission` | PASSPort UI | ❌ **net-new (B2G)** |

Supporting: about 35 annual Procurement Indicators exhibits (cycle times, change orders, P-Card, M/WBE waivers, FCRC concessions).

## APIs & vendors observed

- **PASSPort Public JS bundles**: the real live surface (S3, DataTables, Highcharts).
- **PASSPort**: Ivalua, ASP.NET, login-walled.
- **Socrata SODA**: 47 assets, mostly stale.
- **CROL**: IIS/ASP.NET MVC; dataset published by DCAS.
- **Checkbook NYC** (Comptroller): spend; out of MOCS's control.

## Reverse-engineered entities

`Solicitation` · `Vendor` · `Contract` · `DoingBusinessEntity` · `DiscretionaryAward` · `CityRecordNotice` · `ProposalSubmission`. Join keys: **EPIN**, **PASSPort Supplier-ID**, **FMS vendor code**, **contract id**.
