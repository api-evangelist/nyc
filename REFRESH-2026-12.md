# Refresh — December 2026

Five months after the last pass (2026-07-18). Two measured surfaces: the NYC Open Data catalog (Socrata Discovery API, 3,046 assets, pulled 2026-12-18) and 311 (`erm2-nwe9`, 2026-07-18→12-17 vs the same window of 2025; complaint types merged case-insensitively).

## Supply: what agencies published
- **~25 new datasets citywide in five months.** DOT 11 (bus stop assets + accessibility projects, Transit Signal Priority locations/corridors, queue-jump signals, EZ Pass readers 2021–26), TLC 8 (2024/2025 trip data), DPR 2 (language-access requests, telephonic interpretation), ENDGBV 2 (grant + participant demographics), DOF 1 (FY26 parking violations), SBS 1 (ICAP subcontracting).
- **No new datasets from HPD, DOB, DHS, NYPD, DOHMH, DSNY, DEP** — the agencies whose 311 demand rose most.
- **Stale > 1 year:** DOE 554 of 566 datasets; OTI 77/116; DOF 73/125; TLC 52/85; MOCS 31/33; Economic Opportunity 30/32; Manhattan + Brooklyn BP 21/21 each; IBO 18/18; DVS 7/7.
- Kept current: BIC, COIB, CCRB, PDC, OSE, MOEC, OATH, City Clerk (all datasets updated since July); NYPD 25/33, DOP 14/18, CFB 13/16.

## Demand: what residents asked for (311)
Total 1.66M requests vs 1.60M (+4%). By agency: DOT +30%, DHS +24%, DCWP +24%, DPR +21%, DOHMH +15%, DOB +12%, HPD +11%, DEP +9%; NYPD −4%, DSNY −3%.

| Signal | Now | Year before | Change |
|---|---|---|---|
| HPD unsanitary condition | 69,984 | 54,769 | +28% |
| HPD water leak | 25,410 | 16,663 | +52% |
| HPD plumbing | 35,103 | 28,597 | +23% |
| HPD paint/plaster | 32,880 | 25,737 | +28% |
| HPD heat/hot water (merged) | 104,129 | 128,191 | −19% |
| DOT street condition | 39,013 | 25,474 | +53% |
| DOT street light | 22,020 | 16,304 | +35% |
| DPR damaged tree | 19,010 | 14,741 | +29% |
| NYPD illegal parking | 274,975 | 246,178 | +12% |
| NYPD residential noise | 158,982 | 219,210 | −27% |
| Encampment (NYPD+DHS) | 23,228 | 22,942 | flat — but rerouted |

**Encampments moved from police to Homeless Services.** NYPD received 3,300–4,200 a month through August and none after September; DHS jumped to ~4,000 a month from October. This matches the September 2026 directive pulling NYPD from 311 encampment complaints (building on the February DHS-led seven-day outreach policy).

## Taxonomy drift (a data-quality finding)
311 renamed categories mid-stream with no notice in the dataset: HPD `HEAT/HOT WATER` → `Heat/Hot Water` (and `UNSANITARY CONDITION`, `PLUMBING`, … to title case) starting Sept–Oct 2026; DEP `Water System` → `Water Maintenance` and `Sewer` → `Sewer Maintenance` in July–August. Naive year-over-year comparisons show fake +∞ spikes and −90% drops. A published, versioned `ServiceType` vocabulary (the Open311 `service_code` this project models) would make this visible.
