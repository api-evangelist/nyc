# NYC aggregate API: plan

A single, readable REST API across all 79 assessed agencies at **https://api.nyc.apievangelist.com**. It serves a weekly mirror of NYC Open Data through the operations each domain's OpenAPI already designs. The API runs behind an API Commons Line and is billed on a free tier plus a pay-as-you-go tier.

## Decisions (Kin, 2026-12-18)

| Question | Decision |
| --- | --- |
| Data | **Mirror into our own store.** Not a live proxy. |
| Sync | **Weekly.** Not nightly. |
| Foundation (Kin, 2026-12-21) | **The data comes first.** The mirror reflects all of NYC Open Data, synced weekly, as a cache any kind of application can use; the designed operations are one view over it. **The low-hanging fruit counts too:** every table an agency publishes outside Open Data (spreadsheets, HTML tables) with more than 10 rows becomes its own dataset, synced weekly from its source. |
| Scope | **All 79 agencies' designed APIs**: the 852 operations in `*/openapi/*.yaml`. |
| Pricing | Free: ~1,000 calls/day, 1 req/s, key required. **Pay as you go: $1 per 1,000 calls.** |
| Hosting | `api.nyc.apievangelist.com`, its own stack in the API Evangelist AWS account. Every resource is tagged `project=nyc-api`, and that tag is activated as a cost-allocation tag. The API is tenant `nyc` on hub.apievangelist.com. |

## What was measured first

- Only **52 of 852** designed operations name a source dataset (a Socrata `xxxx-xxxx` id).
- The fruit indexes name **881** distinct datasets. The agencies publish **2,959** assets.
- So **binding comes before building.** Every operation needs a recorded source (dataset id, field map, filters), or an honest "no public source" that returns `501` with a problem-details body naming the gap. The gap is itself one of this project's findings.

## Architecture

```
client ─▶ CloudFront (api.nyc.apievangelist.com)
          └▶ Line (Fargate ARM, line-go): keys, plans, rate limits, metering ──▶ hub tenant "nyc"
             └▶ Query Lambda (DuckDB) ─▶ S3 Parquet mirror  ◀── weekly sync (Fargate task, Sunday)
```

- **Mirror:** `s3://nyc-api-mirror/<dataset>/<snapshot-date>/*.parquet`, zstd compressed. Large datasets (311, parking violations, HPD/DOB violations) are partitioned by year. A full refresh runs weekly from the SODA export. A `current` pointer flips only after the row count is checked against the source, so a failed sync never replaces good data. Two snapshots are kept.
- **Sync log (Kin, 2026-12-18):** every weekly run writes one entry per dataset: dataset id, agency, started and finished times, rows in the source, rows written, bytes, the snapshot date, status (`ok`, `unchanged`, `failed`, or `held` when the count check fails) and the error if any. Entries are appended to `s3://nyc-api-mirror/_log/sync-log.jsonl` and to a DynamoDB table queried by date. They are published three ways: at `GET /sync-log` on the API (free, no key), on a **Sync log** page at nyc.apievangelist.com/sync/, and as each dataset's "last synced" line in every response's `meta`. A run that fails or holds any dataset sends a CloudWatch alarm.
- **Query:** one Lambda reads `data/bindings.json`. It turns each operation into a DuckDB query over Parquet and returns normalized JSON: `{data, meta: {source, snapshot, total}, links: {next}}`, with cursor paging, snake_case fields, and the shared `borough` / `bbl` / `bin` keys from `nyc-commons`. Errors are RFC 9457 problem details.
- **Gateway:** its own Line (Fargate, not the AE tasks), so costs separate cleanly. Plans `free` and `payg` live in the hub's tenant `nyc`.
- **Billing:** Stripe metered price at $0.001 per call. The hub sends usage per key to Stripe Meter Events daily. This is hub roadmap item 6 (billing), built here first.
- **Keys:** GitHub sign-in issues a free key, and Stripe checkout moves it to `payg`. This reuses the AE AuthFn pattern.
- **Site:** `/api/` on nyc.apievangelist.com covers the reference (the merged OpenAPI), pricing, a sign-up link and status. Each domain page gets a "Live API" tab listing its bound operations.

## Expected monthly cost (baseline, before traffic)

| Item | ~$/mo |
| --- | --- |
| Line on Fargate ARM (2 × 0.25 vCPU) | 18 |
| Load balancer for the line | 17 |
| Weekly sync (Fargate, ~2 h/week) | 2 |
| S3 mirror (~40–60 GB Parquet, 2 snapshots) | 2–3 |
| Lambda, CloudFront, DynamoDB, logs | 2–5 |
| **Total** | **~$40–45** |

At $1 per 1,000 calls, about 45k paid calls a month covers the baseline. A paid call's own AWS cost is under $0.00001.

## Phases

1. **Bindings.** Link all 852 operations to sources (`data/bindings.json`), then report the count bound, partly bound, and with no public source. *No AWS spend.*
2. **Mirror.** Sync script and stack. The first full sync runs on the bound datasets only, not all 2,959.
3. **Query Lambda** over the mirror, with a contract test of every bound operation against its OpenAPI.
4. **Line + hub tenant + keys.** Free tier live. **Live 2026-12-21 on Kin's word.**
   - `api.nyc.apievangelist.com` → CloudFront (WAF: 3,000 requests per 5 minutes per address) → ALB (answers CloudFront only) → the line (`infra/line`, Fargate ARM, one task) → the query Lambda's Function URL, which answers only requests the line signed (403 otherwise). Stacks `NycApiLineRepos` and `NycApiLineStack`, deployed with `infra/line-deploy.sh`.
   - Hub tenant `nyc` on hub.apievangelist.com: kinlane admin, `nyc-keys` (reviewer: issues and revokes keys), `nyc-deploy` (author). Plans: `free` 1/s and 1,000/day; `anonymous` 2/s and 200/day per address.
   - Keys: `/keys` → sign in with GitHub through the API Evangelist authorization server (this page is a Client ID Metadata Document client, `/keys/client.json`, nothing registered) → the hub issues a free key, shown once. One key per person: signing in again revokes the old one.
   - With no key, only `/`, `/<domain>`, `/sync-log`, `/healthz` and `/keys` answer; every data call returns 401 with the sign-up link.
   - The routes module is not used yet: the merged OpenAPI spells `nycgovparks-org` where the API serves `nycgovparks.org`, so the hub names calls by path for now.
5. **Stripe metered billing.** Pay-as-you-go live.
6. **Site `/api/`**, domain "Live API" tabs, changelog, and a launch story.

Phases 4 and 5 publish prices and take money. Each goes live on Kin's word.

## Phases 7–8: the data first (Kin, 2026-12-21)

Measured 2026-12-21:

- **Open Data:** data.cityofnewyork.us lists **2,427** datasets; 2,411 answered a row count. Together they hold **5.23 billion rows**: 111 have 10 rows or fewer, 1,581 under 10k, 544 under 1M, 97 under 10M and 78 over 10M (TLC trip records and PlowNYC dominate). The mirror holds **418** today, only the ones the bindings use. 1,584 have not changed since June 2026, so after the first load most weeks skip them.
- **Low-hanging fruit:** the fruit indexes list 933 items. 578 are tables, spreadsheets, listings or directories; 294 of those are already Open Data, leaving **284** published only on agency sites. A first fetch parsed **179** with more than 10 rows (176 Excel workbooks, 2 HTML tables, 1 CSV). 95 failed to fetch and need triage (moved links, or nyc.gov refusing the client); the rest are PDFs or have 10 rows or fewer.

7. **Mirror the whole catalog.** *Started 2026-12-21 (under 10M rows: 2,348 datasets; first load as 4 parallel shards).* `data/mirror-datasets.json` becomes every Open Data dataset, not just the bound ones. The sync keeps its unchanged check (`data_updated_at`), so the weekly run touches only what moved. The first load is spread over several runs, largest last. Every dataset is served generically: `GET /datasets` (the catalog: id, name, agency, rows, columns, last synced), `GET /datasets/{id}` (rows, column filters, paging) and `GET /datasets/{id}/schema` (a JSON Schema generated from the columns). The designed operations stay as they are, a view over the same store.
8. **Fruit tables as datasets.** *Built 2026-12-21: 268 fruit tables outside Open Data → 203 parsed, 1,130 datasets (one per sheet), 3.77M rows; 14 failed, 50 at 10 rows or fewer.* `data/fruit-datasets.json` lists every fruit table with more than 10 rows: one dataset per sheet, with id `fruit.<domain>.<slug>`, source URL and sheet. The sync fetches each source weekly, skips it when the content hash has not changed, and writes Parquet beside the Open Data mirror with provenance (source URL, fetched at, sheet, header row). The same `/datasets` routes serve them, and each one gets a generated JSON Schema. Domain pages list them next to their Open Data. Fetch failures are reported, not dropped: they are findings.

## Phase 7b estimate: the datasets over 10M rows (2026-12-22)

Measured, not projected: the first load's logs give real numbers for the 96 datasets over 500k rows it mirrored. CSV runs about **10 bytes a cell** (p25 8, p75 14), Parquet comes to about **11% of the CSV** (p25 7%, p75 18%), and one task downloads about **1.5 MB/s** on datasets over 5M rows. Fargate (2 vCPU ARM, 8 GB, 200 GB disk) costs $0.113 a task-hour. The list is `data/phase7b-datasets.json`.

**75 datasets, 5.92 billion rows** (not 78: three over 10M are already mirrored as bound datasets, 311 whole, DOF bills and 2023 HVFHV narrowed).

| Family | Datasets | Rows | CSV | Parquet | Task-hours |
| --- | --- | --- | --- | --- | --- |
| Other (EZ Pass readers, DOT traffic speeds, 311 call center, weigh-in-motion, …) | 29 | 1.92B | 264 GB | 30 GB | 49 |
| TLC yellow taxi trips | 15 | 1.64B | 320 GB | 36 GB | 59 |
| TLC high-volume FHV trips | 4 | 0.86B | 144 GB | 16 GB | 27 |
| TLC FHV trips | 10 | 0.79B | 42 GB | 5 GB | 8 |
| DSNY PlowNYC | 1 | 0.48B | 14 GB | 2 GB | 3 |
| DOF parking violations | 12 | 0.17B | 73 GB | 8 GB | 13 |
| TLC green taxi trips | 4 | 0.06B | 13 GB | 1 GB | 2 |
| **Total** | **75** | **5.92B** | **871 GB** (699–1,220) | **99 GB** (58–153) | **161** (130–226) |

- **One-time load:** about 161 task-hours, **about $18** (range $15–26). Run as 8 parallel shards it takes about 20–28 hours. It cannot ride the weekly run: one serial task would need about a week.
- **Storage:** about 99 GB more Parquet, **about $2.30 a month** (range $1.30–3.50). The mirror would grow from 40.5 GB to about 140 GB, about $3.20 a month in all.
- **Weekly refresh, the real running cost.** The sync re-downloads a whole dataset whenever it changes. 52 of the 75 (4.1B rows) have not changed since June and would be skipped. 9 changed in the last 30 days (0.40B rows, 12 task-hours a full pull; Weigh in Motion alone is 4.8 h): about **$6 a month**, and it adds up to about 12 hours to the Sunday run. The 2025 HVFHV file (244M rows, 11 h) changes about monthly: about $1.30 a month more.
- **Disk:** the largest single CSV (2025 HVFHV) is about 85 GB at the p75 estimate, inside the task's 200 GB.
- **Querying them is the open problem.** A filter on an unsorted 10 GB Parquet scan will not answer inside the Lambda's time limit. `/datasets/<id>` with no filter (paging) works at any size. Filtered reads on these need either a sort key per dataset (as parking violations has) or a 400 that says the dataset is too large to filter, with the column it can filter on.
- **The choice for the trip data (3.3B of the 5.9B rows):** mirror the trips whole, which keeps the "as stored" rule, or serve daily totals by company and zone, as 2023 HVFHV already does, which is far smaller and answers what most callers ask. Whole is about $13 of the load and $1.60 a month of the storage.

**Decision (Kin, 2026-12-22):** mirror everything whole, trips included, with the query guard. Load started the same day as 8 balanced tasks.

## Phase 9 scope: the map data (2026-12-22, estimate, not started)

Measured against the live Open Data catalog (3,046 assets) on Dec 22. The inventory of zip files is `data/phase9-zips.json`.

**What is already covered.** The 296 "map" assets are saved map views of datasets, not data: 276 name a parent dataset, and 269 of those parents are already mirrored. The 473 datasets with geometry columns (221 points, the rest polygons and lines) are mirrored whole, and `/datasets/<id>` already returns their geometry as GeoJSON (`the_geom`, `x-source-type: multiline`). So geometry is not the gap.

**Gap 1: spatial questions.** Nothing can ask "what is near this point" or "what falls inside this box". The handler refuses `near`/`lat`/`lon` filters (`infra/api/handler.py`: "spatial lookups need the spatial extension (not yet)"). The fix is DuckDB's spatial extension in the query Lambda and two filters on any dataset with a geometry or lat/lon column:
- `?bbox=minLon,minLat,maxLon,maxLat` and `?near=lat,lon&radius=<meters>` (radius capped, say 2 km), ordered by distance for `near`.
- These scan the file, so under 10M rows they work as filters do today; over 10M rows the query guard refuses them unless the file is sorted spatially. 311 (23.5M rows, lat/lon) is the obvious large case: sorting it by a Hilbert/Z-order key of its point would make `near` on 311 answer in about a second. That is a follow-on.
- Cost: the extension is about 30–40 MB; bundled in the Lambda package (55 MB today, limit 250 MB unzipped). No new running cost; a `near` query is one more Lambda read.

**Gap 2: the zip files.** 141 zips on Open Data (91 uploaded, 50 linked), sized by HTTP range request:

| Kind | Zips | Compressed | Plan |
| --- | --- | --- | --- |
| Rasters: orthoimagery 1996–2006, 1-ft elevation model, land cover, impervious surface, canopy, georeferenced zoning map scans | 76 + 1 | about 414 GB | **Out of scope.** Images, not tables. Listed in `/datasets` as links to the source, not mirrored. |
| Vector and tabular: LION streets, PAD addresses, DOF Digital Tax Map, Digital City Map, flood and sea-level-rise maps, shoreline, MS4 storm sewers, WalkNYC base map, DOF assessment rolls (AVROLL, TC1, TC234), annualized sales, school surveys, adopt-a-tree | 63 | about 1.3 GB | **Mirror.** Each layer or file inside becomes its own dataset (GeoParquet with WKB geometry; served as GeoJSON like today), the low-hanging fruit rule applied to zips. |
| Missing (404) | 1 | — | A finding (2010 School Survey). |

- Reading: DuckDB spatial's `ST_Read` (GDAL) reads shapefiles and file geodatabases inside a zip; CSV, TXT and XLSX inside zips go through the existing fruit parser. PAD and LION are the two most useful: PAD turns any address into a BBL/BIN, and LION is the street network every geocoder in the city uses.
- **One-time load:** about 1.3 GB down plus conversion, about 2 task-hours, **about $0.25**.
- **Storage:** GeoParquet of the vector layers, likely 1–2 GB, **about $0.05 a month**.
- **Weekly refresh:** only when the file changes (Open Data `blobId` or `Last-Modified`); most of these change yearly or never, so **close to $0**.
- New code: a `zip` kind in `infra/sync/fruit.py` (list members, route each to `ST_Read` or the table parser) and a source list from `scripts/build-opendata-files.py`, which already finds these assets.

**Gap 3, noted, not scoped:** 128 more Open Data links point at JSON or XML endpoints (ArcGIS feature services and feeds among them). They need their own probe.

**Proposed order:** (1) the spatial extension and `bbox`/`near` on datasets under 10M rows; (2) the 63 vector and tabular zips, PAD and LION first; (3) a spatial sort for 311. Total new cost: about $0.25 once and under $0.10 a month, plus engineering time. Nothing here changes the weekly schedule materially.

