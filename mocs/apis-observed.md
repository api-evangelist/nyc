# APIs Observed — MOCS

There is **no MOCS API**. What exists:

| Endpoint | Kind | Owner | Public | Note |
|---|---|---|---|---|
| `a0333-passportpublic.nyc.gov/dataJs/rfxData.js` | static JS array `public_rfx_data` | MOCS (S3) | ✅ | 12,772 rows, 3,647,421 bytes, `Last-Modified: Fri, 18 Dec 2026 05:37:19 GMT`. Columns from `rfx.js`: RFP-ID, BPM-ID, Program, Industry, EPIN, Procurement Name, Agency, RFx Status, Release Date, Due Date, Main Commodity, Procurement Method |
| `…/dataJs/vendorData.js` | static JS array `public_vend_data` | MOCS (S3) | ✅ | 37,813 rows, 4,980,275 bytes. Columns: PASSPort Supplier-ID, Vendor Name, PASSPort Vendor Status, FMS Vendor Code, DUNS Number, OLD Certification Type, Ethnicity, Certification Type, Business Category, Corporate Structure, Worker Coop check |
| `…/dataJs/contractData.js` | static JS array `public_ctr_data` | MOCS (S3) | ✅ | 64,369 rows, 25,709,313 bytes. Column titles not exposed in `contract.js`; rows carry ids, purpose, agency, vendor, program, transaction type, status, amounts, dates |
| `passport.cityofnewyork.us` | Ivalua application | MOCS / Ivalua | login | No API. `/page.aspx/en/rfp/request_browse_public` returns 200 (content not inspected) |
| `data.cityofnewyork.us` (SODA) | Open Data API | Socrata/Tyler | ✅ | 47 MOCS assets, 45 stale; live: `72mk-a8z7`, `2sps-j9st` |
| `a856-cityrecord.nyc.gov` | HTML site | City Record | ✅ | Twin dataset `dg92-zbpx` is DCAS-labeled, Daily |
| `www.checkbooknyc.com` | spend transparency | Comptroller | ✅ | Reachable (200). Spend and payments: out of MOCS scope |

**Read:** the PASSPort Public bundles are an unacknowledged daily export. Wrapping them in a paginated, filterable API (or loading them into Socrata) is the lowest-hanging fruit in this domain.
