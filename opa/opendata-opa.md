# NYC Open Data — Office of Payroll Administration (OPA) Datasets

This file covers every NYC Open Data asset whose **Dataset-Information_Agency = "Office of Payroll Administration (OPA)"**. I verified the label through the Socrata Discovery API domain facets on 2026-12-30: it holds exactly **2** assets. A free-text search for "payroll" also returned DCAS's Civil List, the Comptroller's Checkbook NYC link and a 2018 Parks payroll report; none is OPA's. Staleness is measured against 2026-12-30. All figures come from aggregate SoQL; no name-level rows were pulled. Machine-readable: [opendata-opa.json](opendata-opa.json).

The pattern is **person-level only**. Both tables are current enough, but each row is one named employee and nothing is summarized.

| Views | Downloads | ID | Name | Rows | Data updated | Days stale | Stated frequency | Automated |
|--:|--:|---|---|--:|---|--:|---|---|
| 1,095,378 | 82,164 | `k397-673e` | Citywide Payroll Data (Fiscal Year) | 7,337,410 | 2026-10-29 | 62 | Annually | No |
| 2,797 | 26,823 | `8k4x-9mp5` | Citywide Auto Fringe Benefits | 29,573 | 2026-04-17 | 257 | Historical data | No |

## Citywide Payroll Data (Fiscal Year): `k397-673e`

- Made public 2015-10-31 (metadata); data dictionary attached (`Citywide Payroll_Data_Dictionary_2026.xlsx`).
- Columns: fiscal_year, payroll_number, agency_name, last_name, first_name, mid_init, agency_start_date, work_location_borough, title_description, leave_status_as_of_june_30, base_salary, pay_basis, regular_hours, regular_gross_paid, ot_hours, total_ot_paid, total_other_pay.

| FY | Rows | Regular gross | Overtime paid | Other pay | Distinct agency names |
|--:|--:|--:|--:|--:|--:|
| 2014 | 509,525 | $20,179,297,982.46 | $1,534,108,556.52 | $1,149,076,637.61 | 153 |
| 2015 | 577,880 | $21,489,226,230.01 | $1,700,475,563.10 | $1,144,388,079.33 | 152 |
| 2016 | 544,817 | $22,518,163,243.83 | $1,881,359,570.40 | $1,118,600,334.43 | 153 |
| 2017 | 562,266 | $24,009,971,084.57 | $1,961,935,755.01 | $1,174,035,611.00 | 154 |
| 2018 | 546,161 | $24,438,455,327.14 | $1,898,494,166.68 | $1,212,369,893.07 | 155 |
| 2019 | 592,431 | $26,459,862,032.83 | $1,874,009,990.70 | $1,183,095,415.80 | 155 |
| 2020 | 590,210 | $25,591,888,871.33 | $1,961,703,941.75 | $2,864,981,582.77 | 156 |
| 2021 | 573,477 | $25,721,335,420.36 | $1,796,557,247.73 | $2,313,230,195.23 | 156 |
| 2022 | 613,008 | $26,558,726,202.34 | $2,440,510,366.44 | $2,740,086,013.70 | 156 |
| 2023 | 552,938 | $26,177,390,745.24 | $2,530,124,947.09 | $2,406,777,858.15 | 156 |
| 2024 | 562,898 | $29,238,520,496.40 | $3,059,251,067.52 | $3,383,895,994.16 | 159 |
| 2025 | 550,219 | $29,236,361,674.09 | $2,922,389,822.93 | $2,437,182,945.27 | 158 |
| 2026 | 561,580 | $30,943,372,944.89 | $3,023,144,099.69 | $2,498,011,634.64 | **0** |


- Nulls: `agency_name` 561,580 (all FY2026); `payroll_number` 1,745,440 (all FY2015-FY2017, 60,477 FY2014); `work_location_borough` 506,236; `title_description` 260; `agency_start_date` 141. No nulls in fiscal_year, leave status, pay basis, salary, hours or pay columns.
- `leave_status_as_of_june_30`: ACTIVE 6,238,163; CEASED 940,456; ON LEAVE 84,654; SEASONAL 60,902; ON SEPARATION LEAVE 13,235.
- `pay_basis`: per Annum 4,393,964; per Day 1,683,122; per Hour 1,229,156; Prorated Annual 31,168.
- `base_salary` ranges $0.01 to $485,000. `regular_gross_paid` is negative on 16,629 rows. `agency_start_date` ranges 1901-01-01 to 9999-12-31 (525 rows after 2026-12-30).
- Distinct `title_description`: 2,062 overall, 1,566 in FY2026.
- **Bound** name-free (`listPayrollRecords`); no item route.

## Citywide Auto Fringe Benefits: `8k4x-9mp5`

- Description: "Auto Fringe Benefits for all city employees." Columns: calendar_year, cypayroll_num, pyrl_desc, last_name, first_name, parking_fringe, automobile_fringe, total.
- Rows a year: 2,348 (2014) to 2,903 (2019); 2025: 1,939 rows, $1,937,207.23. 76 distinct `pyrl_desc`.
- `first_name` is populated on every row and, per the column description, holds the full name from 2016; `last_name` is null on all 29,573 rows although described as populated for 2014-15. `cypayroll_num` null on 22,043 rows (present only for 2014, 2015, 2020). `total` minimum -6, maximum 37,430.83.
- **Bound** name-free (`listAutoFringeBenefits`); no item route.

## Related datasets other owners publish

| ID | Name | Owner | Rows | Data updated | Notes |
|---|---|---|--:|---|---|
| `nzjr-3966` | NYC Civil Service Titles | DCAS | 3,399 | 2026-12-02 | Title code, description, salary range, union. Bound in [`../dcas/`](../dcas/). |
| `ye3c-m4ga` | Civil List | DCAS | 3,529,631 | 2026-10-01 | Name, agency, title, salary rate by calendar year. Named; not bound. |
| `mxwn-eh3b` | Checkbook NYC 2.0 | Comptroller | — | 2013-04-12 | External link, not tabular. |
| — | Payroll aggregates by agency or title | — | — | — | **None found.** |
