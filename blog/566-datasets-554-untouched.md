# 566 Datasets, 554 Untouched for a Year

*By Kin Lane ([API Evangelist](https://apievangelist.com)) · DRAFT · December 22, 2026*

The Department of Education is the biggest publisher on NYC Open Data. It has 638 assets in the catalog, 566 of them datasets. Of those 566, the data in 554 hasn't been updated in more than a year. That's 98 percent. The largest single body of public data about New York City's schools is, almost entirely, a shelf.

Some of that is the nature of school data. A lot of DOE's catalog is annual snapshots: a demographic snapshot for one school year, test results for another, a class size report for a third. Each one is published once and isn't supposed to change. But that's exactly the problem from the outside. The catalog doesn't distinguish between a dataset that is finished and a dataset that was abandoned. A parent, a reporter, or an agent looking for current school data sees 566 entries and no way to tell which one is the live one, or whether there is a live one.

DOE isn't alone. Across the whole catalog, I count 2,427 datasets, and 1,448 of them, about 60 percent, haven't had their data updated in the past twelve months. Take DOE out and it's still 894 of 1,861, about 48 percent. The Office of Technology and Innovation, the agency that runs the open data program, has 77 of its 116 datasets untouched for a year. Finance has 73 of 125. The Taxi and Limousine Commission has 52 of 85. The Independent Budget Office has 18 datasets and all 18 are stale. So are all 21 of the Manhattan Borough President's and all 21 of Brooklyn's.

There are agencies doing it the other way. Transportation has 185 datasets and only 42 are more than a year old, and DOT is one of the few agencies still adding new ones. NYPD has 4 stale out of 33. Environmental Protection has 9 of 36. The Office of Management and Budget has 17 of 79. Those are the feeds people build on, because they keep showing up.

A living catalog wouldn't mean every dataset updates every day. It would mean every dataset says what it is. Is it a recurring feed, and how often should it update? Is it a one-time snapshot that's complete? Has it been replaced, and by what? Was it retired? That's a handful of fields, and with them a stale feed becomes a visible problem and a finished snapshot stops looking like one. Right now the only signal is a "last updated" date, and it can't tell those cases apart.

In this project, every dataset I mirror carries an expected cadence and a status, so a feed that misses its window shows up as late rather than just old, and a series of annual snapshots reads as one series with years, not hundreds of separate tables. The city has the inventory. It needs the lifecycle.

---
*Part of the [NYC — Digital Exploration](https://nyc.apievangelist.com) project. Numbers from the Socrata Discovery API catalog for data.cityofnewyork.us, measured December 22, 2026: 3,046 assets, 2,427 of type dataset, grouped by the dataset's Agency metadata. "Untouched" means the dataset's `data_updated_at` is before December 22, 2025, or missing.*
