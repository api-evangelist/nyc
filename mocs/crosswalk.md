# Crosswalk — Fruit ↔ APIs ↔ NYC Open Data (MOCS)

Coverage: ✅ open twin · 🟡 partial/stale/not-MOCS-owned · ❌ gap.

| Entity | Website / System | API today | Open Data | Cov. |
|---|---|---|---|---|
| `Solicitation` | PASSPort Public `rfx.html`; PASSPort | JS bundle only | `9k82-ys7w` (historical), `mfz4-pj9t` (summary) | ❌ live gap |
| `Vendor` | PASSPort Public `vendor.html` | JS bundle only | `irs3-wn2g` (data 2020) | 🟡 stale |
| `Contract` | PASSPort Public `contracts.html` | JS bundle only | `5w2t-dbac`, `7pza-ynkh`, `rqvv-d722` (snapshots) | 🟡 stale; spend → [Checkbook NYC](https://www.checkbooknyc.com/) |
| `DoingBusinessEntity` | — | SODA | `72mk-a8z7`, `2sps-j9st` (Monthly), `73qb-dcc3` | ✅ live |
| `DiscretionaryAward` | `/opportunities/discretionary-award-tracker.page` | SODA | `ujre-m2tj` (2021) | 🟡 stale |
| `CityRecordNotice` | `a856-cityrecord.nyc.gov` | SODA (DCAS) | `dg92-zbpx` (DCAS, Daily) | 🟡 not MOCS-owned |
| **`ProposalSubmission`** | PASSPort UI | none | — | ❌ **net-new** (B2G) |

## Disconnects vs. gaps

- **Disconnect:** solicitations, vendors and contracts exist in full, refreshed daily, but only on PASSPort Public, not on Open Data.
- **Staleness:** 45 of 47 MOCS assets have had no data update in over a year. See [opendata-mocs.md](opendata-mocs.md).
- **Gap:** no machine path to respond to a solicitation.
- **Join keys:** EPIN links Solicitation, CityRecordNotice and Bid Tabulations. Supplier-ID links Vendor, Contract and ProposalSubmission. FMS vendor code and contract id link to Checkbook NYC.
