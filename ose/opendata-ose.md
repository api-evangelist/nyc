# NYC Open Data — Mayor's Office of Special Enforcement (OSE) Datasets

This file covers every NYC Open Data asset whose **Dataset-Information_Agency = "Mayor's Office of Special Enforcement (OSE)"**. The label was verified via the Socrata Discovery API on 2026-12-29: the agency query returns exactly **3** assets, all of type `dataset`. Free-text searches for "special enforcement" and "short-term rental" return the same three and nothing else under the label, with no file or link (`href`) assets. Rows are sorted by lifetime page views; staleness is measured against 2026-12-29. Machine-readable: [opendata-ose.json](opendata-ose.json).

The pattern is a **young, current, manual** corpus. All three assets were created on 2026-03-06, have data updated **2026-11-17** (**42** days stale), and are marked **`Automation: No`**, with the same note on each: "currently being updated on a monthly basis until work to automate updates is complete in early 2027." Every asset carries **BIN**, **BBL** and the geography spine, so OSE's data joins directly to DOB and HPD. See [crosswalk.md](crosswalk.md).

| Views | ID | Name | Rows | Cols | Data updated | Days stale | Stated frequency | Automated |
|--:|---|---|--:|--:|---|--:|---|---|
| 723 | `abkk-hidd` | Short-Term Rental Registrations and Associated Listings | 4,644 | 17 | 2026-11-17 | 42 | Monthly | No |
| 390 | `69ex-gps3` | Mayor's Office of Special Enforcement's Class B Multiple Dwelling List | 6,361 | 12 | 2026-11-17 | 42 | Monthly | No |
| 382 | `mg6v-5sva` | Short-Term Rental Registration Prohibited Building List | 76,425 | 14 | 2026-11-17 | 42 | Monthly | No |

The nyc.gov pages link **older Excel copies** of all three: registrations 2026-11-02 (3,842 registrations against 3,861 in Open Data), Prohibited Buildings 2026-10-13 (76,385 rows against 76,425), and Class B 2026-09-24 (5,441 + 917 rows against 5,447 + 914).

## Registrations: `abkk-hidd`

One row per **listing**, with the registration fields repeated on each. The Excel copy instead leaves continuation rows blank except for the listing. There are **3,861** distinct `certificate_id`s (`OSE-STRREG-0000001` …) over **3,574** BINs.

- `registration_status` by registration: **Registered 3,459**, Expired 246, Terminated 134, **Revoked 22**. The data dictionary on nyc.gov lists only the first three.
- **17** registrations marked `Registered` have a `registration_expiration_date` before 2026-12-29. The expiration range is 2023-11-30 → 2031-03-23.
- `booking_platform` is null on 930 rows (a registration with no listing) and holds **19** free-text values: Airbnb 3,518, Booking.com 121, Expedia 46, then `VRBO` / `vrbo` / `Vrbo.com`, `Hometogo.com` / `HomeToGo`, `Furnished Finder` / `FURNISHED FINDER`, and single "proprietary website" entries. `listing_url` is a bare platform listing number or a URL; no listing key exists.
- `unit` = `NA` on 775 rows. Boroughs are upper-case here (`BROOKLYN`), and title-case in the other two datasets.
- By row: Brooklyn 2,210, Queens 1,454, Manhattan 568, Bronx 273, Staten Island 139.

## Prohibited Buildings List: `mg6v-5sva`

**76,425** address rows over **21,531** BINs. One BIN has many address rows, so BIN is not a row key. There are three Yes/No flags:

| `nycha` | `rent_regulated` | `prohibited_building` | Rows |
|---|---|---|--:|
| No | No | Yes | 48,293 |
| Yes | No | No | 13,558 |
| No | Yes | No | 12,044 |
| No | Yes | Yes | 2,175 |
| Yes | Yes | No | 276 |
| Yes | No | Yes | 65 |
| Yes | Yes | Yes | 14 |

`prohibited_building` means an **owner certified** that leases prohibit STRs. NYCHA and entire rent-regulated buildings are on the list **by law**. 535 rows lack coordinates and geography. Manhattan 32,187 rows, Brooklyn 24,065, Bronx 11,426, Queens 7,956, Staten Island 791.

## Class B Multiple Dwelling List: `69ex-gps3`

**6,361** addresses: `class_b_flag` **Y** (entire building) 5,447 rows / 1,635 BINs, and **P** (partial) 914 rows / 170 BINs. Street-number ranges are expanded to one row per number. Listings in these buildings are exempt from registration and from the Reporting Law. Manhattan has 3,772 of the rows. 21 rows lack geography.

## What is not published

- **Booking-service transaction reports** (Reporting Law, quarterly since 2021). These hold host identity and payout data, so they are correctly private, but no aggregate statistics are published either.
- **Applications**: registration applications, denials and denial reasons, and Prohibited Buildings List applications.
- **Enforcement outcomes**: inspections, violations or penalties under Local Law 18. Complaints appear only as DOB records in 311 (`erm2-nwe9`).
