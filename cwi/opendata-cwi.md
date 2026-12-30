# NYC Open Data — Commission on Women's Issues (CWI) Datasets

This file covers every NYC Open Data asset whose **Dataset-Information_Agency = "Commission on Women's Issues (CWI)"**. I verified the label through the Socrata Discovery API domain facets on 2026-12-30: it holds exactly **1** asset. **No label exists for the Commission on Gender Equity (CGE)**, CWI's successor since 2015. The only facet values that mention gender belong to ENDGBV (29 assets). Free-text searches for women, gender equity, pay equity, pay data, minority and women, MWBE, domestic violence, sexual harassment, street harassment, childcare, menstrual and maternal returned no other CWI or CGE asset. Staleness is measured against 2026-12-30. Machine-readable: [opendata-cwi.json](opendata-cwi.json).

The pattern is **orphaned**. The dataset belongs to an agency that no longer exists. It was last updated in 2018, and neither the defunct agency's site nor its successor's links to it.

| Views | Downloads | ID | Name | Rows | Data updated | Days stale | Stated frequency | Automated |
|--:|--:|---|---|--:|---|--:|---|---|
| 10,598 | 49,524 | `pqg4-dm6b` | NYC Women's Resource Network Database | 1,147 | 2018-11-07 | 2,975 | As needed | No |

## NYC Women's Resource Network Database: `pqg4-dm6b`

"The NYC Women's Resource Network is a free, user-friendly database of over 1,000 nonprofit organizations and governmental agencies that work to advance and benefit women and families in New York City."

- Made public 2011-07-27; last updated 2018-11-07.
- 1,147 rows, all `published = 'Published'`; **1,138** distinct `organizationname` values; **no ID column**.
- Location: `address1` on 1,074 rows, `latitude` on 771, `bbl` on 758; `borough` blank on 376, otherwise MANHATTAN 418, BROOKLYN 150, QUEENS 132, BRONX 59, STATEN IS 12, padded to nine characters.
- Boroughs served (Y flags): Manhattan 698, Queens 404, Brooklyn 372, Bronx 277, Staten Island 193. `outsideloc`: Y 83, N 614, blank 449, and one row reading "Californa".
- Categories (Y flags): education 414, health 302, counseling/support groups 266, youth services 220, immigration 175, arts/culture 171, employment/job training 167, child care/parent information 157, aging 145, housing 129, community service 125, anti-discrimination/human rights 114, victim services 100, business 95, disabilities 95, legal services 89, domestic violence 81, professional association 71, LGBT 67, personal finance 61, homelessness 48, veterans/military families 36. **`women_s_groups` is empty in all 1,147 rows.**
- Organization type: nonprofit 1,094, NYC agency 51, other government 7; `faith_based_organization` and `foundation` are 'N' in every row.
- URLs: 875 rows have one. A random sample of 39 checked on 2026-12-30 returned 200 × 28, 403 × 6, 404 × 1 and no response × 4.

## Related datasets other owners publish

| ID | Name | Owner | Rows | Data updated | Notes |
|---|---|---|--:|---|---|
| `423i-ukqr` | Local Law 18 Pay and Demographics Report - Agency Report Table | OTI | 96,168 | 2026-01-06 | Data years 2018-2022 (17,771 / 19,581 / 19,399 / 19,416 / 20,001). 39 agencies, 36 in 2022. 74,749 rows `<5`. Gender: Male 49,177, Female 45,484, Unknown 1,098, Non-binary 300, Other 109 rows. **Bound.** |
| `ci93-uc8s` | SBS Certified Business List | SBS | 11,703 | 2026-12-22 | 6,433 WBE (WBE 2,956; MBE,WBE 3,471; MBE,WBE,EBE 5; WBE,EBE 1); 2,947 WBEs NON-MINORITY; 2,628 WBE rows with no borough. Publishes owner names and phones (not bound). **Bound, WBE filter.** |
| `27x4-cbi6` | Pregnancy-Associated Mortality | DOHMH | 328 | 2026-12-21 | 2016-2023 cube with 'All' rollups. **Bound.** |
| `dbpt-pbmd` | EEO-4 Reports | DCAS | 1,505 | 2024-05-22 | Wide sex × race columns; one is misspelled `hispanci_latino_female`. Related; not bound. |
| ENDGBV label | 29 assets | ENDGBV | — | — | Domestic and gender-based violence; see [`../endgbv/`](../endgbv/). |
