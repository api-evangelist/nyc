# NYC aggregate API: plan

A single, readable REST API across all 79 assessed agencies at **https://api.nyc.apievangelist.com**. It serves a weekly mirror of NYC Open Data through the operations each domain's OpenAPI already designs. The API runs behind an API Commons Line and is billed on a free tier plus a pay-as-you-go tier.

## Decisions (Kin, 2026-12-18)

| Question | Decision |
| --- | --- |
| Data | **Mirror into our own store.** Not a live proxy. |
| Sync | **Weekly.** Not nightly. |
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
