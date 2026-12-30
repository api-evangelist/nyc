# Roadmap

Where the NYC — API & Agent Exploration project is headed. Derived from the [cross-domain synthesis](SYNTHESIS.md) and its NYC API playbook. Status: 🟢 done · 🟡 in progress · ⚪ planned.

## Now / next

### 🟡 Public Interest Technology (PIT) Crew engagement (strategic)
NYC launched the [PIT Crew](https://www.nyc.gov/content/pitcrew/pages/) (2026-07-13) to [rapidly build digital solutions to public problems](https://www.nyc.gov/mayors-office/news/2026/07/mayor-mamdani-launches--public-interest-technology--pit--crew--t). This project is the substrate. See the [strategy](https://nyc.apievangelist.com/strategy.html) and [references](https://nyc.apievangelist.com/references.html). Concrete next work:
- ⚪ **DCWP “Click to Cancel” worked example** — build crew #1's complaint write API + the *report-a-problem* skill end-to-end on top of DCWP's live read operations, as a fork-ready starting point (DCWP is already assessed).
- ⚪ **Civic API kit (city-in-a-box)** — package the seven-step method + generators + nyc-commons + skills so any city forks the repo and runs its own assessment (make the repo a GitHub template).
- ⚪ **OSS-alternative migration playbooks** — turn the [technology](https://nyc.apievangelist.com/technology.html) commercial→open-source pairings into per-agency migration guides (Socrata→CKAN, Esri→QGIS/PostGIS, …).
- ⚪ **“Standards NYC publishes” positioning** — package nyc-commons + APIs.json catalog + the ten government-process skills as the standards other cities adopt.
- ⚪ **Reference library** — keep [references.html](https://nyc.apievangelist.com/references.html) growing as the argument is built out.
- 🟢 **Excel / spreadsheet backfill sweep — done.** The initial assessments under-captured downloadable `.xlsx`/`.xls` files (only 3 items / 2 domains). A full 67-agency re-scan (parallel subagents, every URL re-verified) added **214 verified spreadsheet fruit items across 34 agencies** — DOB covered-buildings lists, NYPD CompStat, DCP ACS tables, DOF assessment rolls, DOHMH vital statistics, DSNY tonnage, IBO/Comptroller budgets, OTI website inventories, MOCJ jail data, and more. Socrata-native/PDF-only agencies correctly yielded none. `source:excel-sweep`; regenerated via `scripts/integrate-excel-sweep.py`. **Next:** fold the highest-value recurring series (DOB LL155 watchlist, MOCJ system data, DHS LL34) into per-domain schemas/OpenAPI as real resources.


### 🟡 The NYC API — the data first
The live API at [api.nyc.apievangelist.com](https://nyc.apievangelist.com/api/). Plan and measurements: [API-PLAN.md](API-PLAN.md). Every change: [CHANGELOG](CHANGELOG.md).
- 🟢 **Live read API** — 487 designed operations across 73 agencies, free keys, per-operation metering, CORS, contract test 475 pass (Dec 21).
- 🟢 **Agent Skills on the API** — the ten government-process skills call the API; MCP stays a design artifact (Dec 21).
- 🟢 **CUNY on the API** — 234 routes over data.ny.gov and three fruit snapshots (Dec 21–22).
- 🟢 **Phase 7a — all Open Data under 10M rows** — 2,354 datasets mirrored weekly at `/datasets`, none failing after the retry (Dec 22).
- 🟢 **Phase 8 — low-hanging fruit tables as datasets** — all 1,141 mirrored weekly (1,130 from 203 agency files, 7 recovered, 4 pinned CUNY snapshots); fetches spaced 3 s, no 403s on the retry (Dec 22). Unreadable sources are findings on each agency page: 10 left (9 dead links).
- 🟢 **Fruit list safe to regenerate** — hand-added entries in `data/fruit-pinned.json`; failed sources carry their datasets forward (Dec 22).
- 🟢 **`/datasets` contract** — [api/datasets.yaml](https://nyc.apievangelist.com/api/datasets.yaml), OpenAPI 3.1 (Dec 22).
- 🟡 **Phase 7b — the datasets over 10M rows** — mirroring whole (Kin, Dec 22). First load of 75 done Dec 23 (uacg-pexx whole on Dec 27 after the paging fix); 5 more found missing on Dec 29 (row count timed out in the Dec 21 catalog, ~722M rows) and loading as one-off tasks; query guard live: large datasets filter only on their sorted column. Sort columns chosen for 39 of them (Dec 22; re-sorted on the Dec 27 run); Dec 29: 42 more sorted by time (trips by pickup, EMS, water quality, EZ Pass 2026, LinkNYC), so 89 of 92 have a sort column; date-prefix and from..to range filters on date columns.
- 🟡 **Phase 9 — the map data** (scoped Dec 22, see API-PLAN.md). Step 1 done Dec 22: `bbox`/`near` live. Step 2 Dec 22: 62 zips read into 1,590 datasets (PAD, LION, tax map), loading. Step 3 Dec 22: `near`/`bbox` on 311 through a latitude-ordered copy (0.76 s warm). Left: LION differences and the roadbed pointer list (fixed-width, no layout). Scope: spatial `bbox`/`near` filters via DuckDB spatial; mirror the 63 vector/tabular zips on Open Data (PAD, LION, tax map, flood maps; ~1.3 GB, ~$0.25 once); rasters (~414 GB of imagery) out of scope.
- 🟢 **Open Data datasets on agency pages** — every Live API tab lists the agency's Open Data, mirrored / staged / gone; `/datasets?domain=` covers 2,311 of 2,354 (Dec 22).
- 🟢 **Skills use the cache** — every skill knows how to find, read and cite its agencies' raw datasets; 15 to 3,510 datasets per skill (Dec 22).
- ⚪ **Stripe pay-as-you-go** (Phase 5) — on Kin's word.
- 🟢 **Expose the RateLimit headers to browsers** — done Dec 22 (Line `cors.expose`, new in line-spec + line-go).

### 🟢 The Programmable City — the live API and Agent Skills — **shipped**
The designed read operations are live at [api.nyc.apievangelist.com](https://nyc.apievangelist.com/api/) — 487 operations across 73 agencies, served from a weekly S3 Parquet mirror of NYC Open Data, with free keys, per-operation metering and a contract test (475 passing). The ten government-process [Agent Skills](https://nyc.apievangelist.com/experience.html) call the API directly; the MCP definitions remain design artifacts, since a skill plus a REST API proved the better fit.

### 🟢 `nyc-commons` — the shared schema set (HIGH priority) — **shipped v0.1.0**
The synthesis's clearest structural finding: writing one `_common.json` per domain surfaced the **same fields in every domain** — `Borough` (all 70), `Coordinates` (all 70), a geography spine (59), `Address` (16), `Money` (15). Parks facilities, DOE schools, Council funding, and BOE poll sites all carry them.

**Shipped:** a single, versioned, referenceable **[`nyc-commons/`](nyc-commons/README.md)** schema set — 21 canonical definitions across six files, factored from [DCP](dcp/) as the authoritative source, browsable at [commons.html](https://nyc.apievangelist.com/commons.html):
- `nyc-commons/geography.json` — `Borough`, `BoroCode`, `Coordinates`, `CommunityDistrict`, `CouncilDistrict`, `CensusTract`, `NTA`, `AdminBoundaries`, `GeographySpine`. ✅
- `nyc-commons/identifiers.json` — `BBL`, `BIN`, `GISPropNum`, `DBN`, `BoroBlockLot`, `CrossAgencyKey`. ✅
- `nyc-commons/place.json`, `nyc-commons/address.json`, `nyc-commons/party.json`, `nyc-commons/money.json` — the join objects + recurring party/money shapes. ✅
- **All 69 consumer domains migrated** to `$ref` the canonical set (every domain except DCP, the source), back-compatible — unchanged `$defs` names, so every object schema still resolves. Each keeps its agency-specific definitions local. ✅

**Next:** publish the `$id` base at a stable host (versioned), and add the party/contact/organization shapes to the shared set as their per-domain variants converge.

### 🟢 Cross-domain identity — `Address` / `Place` / `Person` — **shipped with nyc-commons**
Synthesis finding: every domain has its own join key (`gisPropNum`, `DBN`, `matterId`, election-district) and nothing links them. **Shipped** as [`nyc-commons/place.json`](nyc-commons/place.json) (`Place`, keyed on BBL/BIN + coordinates + the geography spine, carrying a list of other agencies' `CrossAgencyKey`s), [`address.json`](nyc-commons/address.json) (`Address`), and [`party.json`](nyc-commons/party.json) (`PersonName`/`PartyReference`) so cross-domain questions — "what's near me?", "who represents this block?" — become answerable.

### 🟡 More domains
Continue the per-domain method to broaden coverage and stress-test the modernization-verb taxonomy.
- 🟢 Parks · DOE · Council · Elections · NYC311 (done)
- 🟡 **Batch of 10 in progress:** Buildings (DOB) · Housing (HPD) · Transportation (DOT) · Health (DOHMH) · Sanitation (DSNY) · Police (NYPD) · Taxi & Limousine (TLC) · City Planning (DCP) · Comptroller · Housing Authority (NYCHA). DOB tests "the real legacy surface is the `aNNN-*` app layer"; DCP is the source of the shared geography; Comptroller/Checkbook is another "partial API exists"; TLC/NYPD carry some of the largest open datasets.
- ⚪ Later candidates: DEP, DCWP, HRA/benefits (ACCESS NYC), DCAS, DOF, FDNY, DOE-adjacent (SCA), EDC.
- 🟡 **Mayor's offices without a page (Kin, Dec 29): full assessments, one at a time.** ✅ NYC Service (Dec 29, the 80th domain: off nyc.gov onto HandsOn Connect/Salesforce; Open Data frozen since 2019). ✅ Special Enforcement (Dec 29, the 81st domain: booking-platform verification exists but isn't public; STR portal on Salesforce). ✅ Immigrant Affairs (Dec 29, the 82nd domain: live data in two CSV files only its own widgets read; Open Data frozen since 2020/2021). ✅ Food Policy (Dec 29, the 83rd domain: both Open Data sets current, but the procurement copy drops the spend its own workbook holds; the food-help list is an ArcGIS layer no dataset mirrors). ✅ Ethnic and Community Media (Dec 29, the 84th domain: every City ad placement on Open Data, but not which ones counted toward Local Law 83's 50% goal). ✅ Citywide Event Coordination (Dec 29, the 85th domain: approved events reach Open Data daily from CEMS, nothing before approval does, and the historical feed stalled in late July). ✅ Civic Engagement Commission (Dec 29, the 86th domain: counts ballots, interpreters and trainees but publishes almost none of it as data; The People's Money runs on Decidim with an undocumented GraphQL API). ✅ Women's Issues (Dec 30, the 87th domain: CWI is defunct, succeeded by CGE; its only dataset is an orphaned 2018 directory, and everything CGE produces is a PDF). ✅ Housing Recovery (Dec 30, the 88th domain: HRO's own dataset froze in 2022 while OMB's CDBG-DR money tables stay current; the Ida grant has no dataset). ✅ OPA (Dec 30, the 89th domain: 7.3M payroll rows, FY2026 with no agency names; name-free rows only, summaries await a GROUP BY or summary view). ✅ OLR (Dec 30, the 90th domain: 98 labor agreements as PDFs with no index; one stale Deferred Comp dataset). All Mayor's offices on this list are done. ⚪ Fix: dcas `getCivilServiceTitle` key isn't unique.

## Soon

### ⚪ Prioritize the write workflows
The universal gap — four-for-four, the citizen action has no API (`PermitApplication`, `EnrollmentApplication`, `TestimonyRegistration`, `BallotRequest`). Build these out first as real read/write contracts; they're the highest citizen value.

### ⚪ Open-standards conformance
Where an open standard exists, measure against it and align the schema/OpenAPI — starting with **Open311 (GeoReport v2)** for NYC311. Add a "standards" dimension to the assessment.

### ⚪ APIs.json registry
Catalog every domain's schemas, OpenAPI, and MCP in a discoverable [APIs.json](https://apisjson.org) index so the citywide surface is navigable by humans and agents — the connective tissue open data never had.

### 🟢 Reference implementation — **shipped Dec 21, 2026** (487 live read operations)
Stand up one read endpoint backed by the existing SODA/Open Data source (e.g. `GET /parks/{gisPropNum}` → Parks Properties) to prove the design-first contracts are buildable, not just aspirational.

## Later

- ⚪ **Agent-native by default** — ensure every live domain ships a consistent Agent Skill over the API; add a shared auth/consent pattern for the write tools.
- ⚪ **Connect data to the front door** — demonstrate a public page consuming its own API instead of parallel HTML.
- ⚪ **Enumerate the `aNNN-*.nyc.gov` app layer** — the un-catalogued legacy application surface (open item from [domains.md](domains.md)).
- ⚪ **Own vendor-held records** — pattern for fronting vendor APIs (e.g. Legistar) with a city-owned contract.

## Done

- 🟢 Project activated in `api-evangelist/nyc`; thesis framed (not another data-liberation project).
- 🟢 `domains.md` inventory (~85 domains).
- 🟢 Four domain assessments through the full 7-step method.
- 🟢 Design-first artifact chain (JSON Schema → OpenAPI → MCP) per domain.
- 🟢 Live API: 487 read operations, free keys, CORS, per-operation usage, weekly sync (Dec 21, 2026).
- 🟢 Agent Skills rewritten to call the live API instead of MCP (Dec 21, 2026).
- 🟢 Explorable GitHub Pages site (nyc.apievangelist.com) + `CHANGELOG.md`.
- 🟢 Cross-domain [SYNTHESIS.md](SYNTHESIS.md) + maturity scorecard.
