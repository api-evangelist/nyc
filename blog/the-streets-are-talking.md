# The Streets Are Talking: Pothole Complaints Doubled, the Work-Order Feed Grew by Half

*By Kin Lane ([API Evangelist](https://apievangelist.com)) · DRAFT · December 23, 2026*

The streets got louder this year. From January 1 through December 22, New Yorkers filed 124,618 street condition requests with DOT through 311, against 69,166 over the same days last year, about 80 percent more. Street light complaints rose from 33,163 to 41,389, about 25 percent, and traffic signal complaints from 46,760 to 57,692, about 23 percent. Every one of those is a person who stopped to report a piece of the city that wasn't working.

Most of the street condition growth is potholes, and most of the pothole growth is one spring. I looked at the monthly series before calling it a trend, and it isn't a smooth one. Pothole complaints ran between about 1,900 and 4,300 a month through 2025. In March 2026 there were 22,790, more than five times March of last year, then 11,421 in April and 7,150 in May. That's what a hard winter's freeze and thaw does to asphalt. But it didn't fully come back down. Every month from June through November still ran above the same month a year earlier, and cave-in reports roughly doubled too, from 9,520 to 19,780.

So the question is whether the repair side kept pace, and DOT publishes something that gets close: Street Pothole Work Orders, Closed. Counting work orders by the date they closed, January through November, DOT closed 14,827 in 2025 and 21,654 in 2026, about 46 percent more. March 2026 closed 4,050, April 3,144, May 2,877, against 1,906, 1,590, and 1,390 the year before. The crews clearly moved. Over the same January–November window, pothole complaints went from 35,528 to 73,865, about 108 percent more.

That gap needs care. A work order isn't a complaint. One defect gets reported by many people, DOT finds and fixes potholes on its own inspections, and one work order can cover a stretch of street. The work-order feed is also only current through November 28, so it says nothing yet about December. Complaints more than doubling while closed work orders grew by about half isn't proof that the backlog grew. It's the shape of the question, and the public data can't finish answering it.

What's missing is the same thing I keep running into across this project: the key between the two. The 311 record says a request was closed. The work-order record says a defect was repaired. Nothing published says which complaints a given work order answered, or how long a reported pothole stayed open before someone filled it. DOT already has both halves, and it's one of the agencies that publishes its operational data on a regular schedule. It's well placed to publish the join.

In this project's model, a pothole request carries its outcome: the work order it rolled into, the date that work order closed, and whether a crew found anything when they got there. That's what turns 124,618 complaints from a measure of frustration into a measure of service. The streets are talking. The data should say what happened next.

---
*Part of the [NYC — Digital Exploration](https://nyc.apievangelist.com) project. Numbers from NYC 311 Service Requests (`erm2-nwe9`), complaint types Street Condition, Street Light Condition and Traffic Signal Condition merged case-insensitively, January 1–December 22, 2026 vs. the same days of 2025, with Pothole and Cave-in descriptors and the monthly series from January 2025; and DOT Street Pothole Work Orders – Closed (`x9wy-ing4`) by close date, January–November of each year (feed current through November 28, 2026).*
