# Story queue

Stories for nyc.apievangelist.com, worked **two a day** (morning + afternoon), oldest first. Each ships to the blog, Kin's LinkedIn (`social/linkedin/li-post.mjs --card`) and Kin Lane Bluesky (`social/bluesky/bsky-post.mjs --account kinlane --card`). Re-check every number against live data on the day it publishes — the queue holds the angle, not the final figures.

Status: ✅ published · 📝 drafted · ⚪ queued

| # | Slot | Status | Story | Angle + evidence |
|---|---|---|---|---|
| 1 | Dec 18 | ✅ | [The Month 311 Stopped Sending Encampments to the Police](blog/the-month-311-stopped-sending-encampments-to-the-police.md) | NYPD 3,300–4,200/mo → 0 in Oct; DHS ~4,000/mo. Routing table is policy. |
| 2 | Dec 21 AM | 📝 | [Closed in Minutes: Where NYC Demand Rose and the Data Didn't Follow](blog/closed-in-minutes.md) | 311 demand up 11–30% at HPD/DOB/DHS/DOHMH/DOT; ~25 new datasets citywide. HPD publishes the response (violations, daily); DHS closes encampment requests in minutes on hand-off, outcomes unpublished. |
| 3 | Dec 21 PM | 📝 | [311 Renamed Its Own Categories and Didn't Tell Anyone](blog/311-renamed-its-own-categories.md) | HEAT/HOT WATER → Heat/Hot Water (Sep–Dec), Water System → Water Maintenance, Sewer → Sewer Maintenance (Jul–Aug). Naive YoY shows fake +∞ / −90%. Case for a versioned Open311 service list. Re-measured Dec 21: Heat/Hot Water ran alongside HEAT/HOT WATER Sep 15–Nov 30 (split, not a clean switch); Water System/Sewer ended Jul 29, folded into pre-existing Maintenance types; merged Aug–Nov YoY water +17%, sewer +34%, Nov heat −7%. |
| 4 | Dec 22 AM | 📝 | [Tenants Are Reporting Repairs, Not Just Heat](blog/tenants-are-reporting-repairs-not-heat.md) | Heat −19% merged, but leaks +52%, unsanitary +28%, paint +28%, plumbing +23%. Tie to HPD enforcement push ($31M penalty, AEP 250 buildings, Crown Heights transfer) and the "complaint crisis" critics. Follow complaints → violations by month. Re-measured Dec 22: queued heat −19% was the rename artifact; merged heat +7%, non-heat repairs +27% (leaks +38%, plumbing +27%, unsanitary +24%), higher every full month of 2026; violations +5%. Enforcement news items ($31M, AEP, Crown Heights) left out — unverified. |
| 5 | Dec 22 PM | 📝 | [566 Datasets, 554 Untouched for a Year](blog/566-datasets-554-untouched.md) | DOE Open Data: 638 assets, 566 datasets, 554 not updated in 12+ months. Also OTI 77/116, DOF 73/125, BPs and IBO 100% stale. What a living catalog would look like. Re-measured Dec 22: DOE figures hold exactly; citywide 1,448 of 2,427 datasets stale (60%), 894/1,861 ex-DOE; DCWP 26/37, TLC 52/85; DOT/NYPD/DEP as counterexamples. |
| 6 | Dec 23 AM | ⚪ | The streets are talking (DOT) | Street condition +53%, street lights +35%, traffic signals +20%; DOT is the one agency publishing new data (bus stops, TSP, queue jumps). Does pothole work-order output keep pace with complaints? Measure `x9wy-ing4` vs 311. |
| 7 | Dec 23 PM | ⚪ | Parks started publishing who needs an interpreter | Two new DPR datasets (language-access requests, telephonic interpretation). What languages, where — and Local Law 30 / our Overlays localization work. |
| 8 | Dec 24 AM | ⚪ | Residential noise fell 27% | 159k vs 219k. Real change, reporting fatigue, or routing? Check monthly series and borough split before claiming anything. |
| 9 | Dec 24 PM | ⚪ | Whatever happened to the PIT Crew's first product? | Click to Cancel portal at DCWP promised for fall 2026; no launch found. DCWP 311 +24%. Compare with our modeled complaint write API. Verify status first. |
| 10 | Dec 21 | ✅ | [I Designed an API for New York City. Now 487 of Its Operations Answer.](blog/the-nyc-api-is-live.md) | Phase 6 launch story. 487 of 853 designed operations live across 73 agencies; 284 fully bound, 203 partial (nulls, not invented), 332 contract-tested; free key 1,000/day; 275 reads unbindable, 91 writes stay designs. HVFHV 232.5M trips served as 188,335 daily totals; DOF tax bills latest extract only (6.8M). Re-measure counts on the day. |

## Rules
- Measure outside the filter before reading meaning into an edge (see the permit-feed 31-day horizon lesson).
- Merge 311 complaint types case-insensitively and look at the monthly series for hand-offs.
- Stay neutral on policy; the story is what's visible (or not) in public data.
