# Residential Noise Didn't Fall 27%. One Building Went Quiet.

*By Kin Lane ([API Evangelist](https://apievangelist.com)) · DRAFT · December 24, 2026*

When I set the last five months of 311 next to the same five months a year earlier, residential noise looked like one of the biggest changes in the city. From July 18 to December 17, New Yorkers filed 159,737 "Noise - Residential" complaints, against 219,210 the year before. That's a 27% drop. I wrote it in my notes as a question: is the city actually quieter, are people tired of calling, or did the complaints get routed somewhere else? Before answering, I wanted to see where the drop happened.

Almost all of it happened in the Bronx, which went from 106,663 complaints to 40,176. Brooklyn, Queens, Manhattan and Staten Island were flat or up. Within the Bronx, the drop traces back to a single address. One residential building on East 230th Street was the location on 67,072 noise complaints in the 2025 window. That's 31% of every residential noise complaint in the city over those five months, coming from one place. This year the same address shows 27.

The monthly series makes the pattern hard to miss. The address went from a handful of complaints a month to 14,131 in September 2024, peaked at 39,989 in January 2025, went quiet over the spring, then climbed again to 18,676 in October and 28,156 in December 2025. Since May 2026 it has barely registered. This isn't new, either. It had smaller bursts in 2020 and in February 2022. The citywide residential noise line has a fall-and-winter hump in 2024 and 2025 that isn't there in 2026. That hump was mostly this one building.

Take that building out and the story turns around. Residential noise everywhere else rose from 152,127 to 159,710, up 5%. Brooklyn rose 14%. Bronx complaints outside that address were up about 1%. "Loud Music/Party" fell 3%, while "Banging/Pounding" rose 21%, from 53,086 to 64,007. So the city didn't get quieter. One very loud stream of calls stopped, and the rest of the city kept calling a little more.

Every one of those calls went to the NYPD, and the dataset records each one being closed. Officers mostly reported "no evidence of a violation," and sometimes "took action to fix the condition." Tens of thousands of dispatches to one door show up in the public record as tens of thousands of separate, independent service requests. 311 doesn't publish anything that groups them. There's no field for repeat location, no caller count, no link between a request and the one before it. Anyone measuring the city's noise from this dataset, whether that's a reporter, a council member or an agent, will get a citywide trend that's really one building's dispute.

This is the kind of thing a good API would surface rather than bury. A service request resource that exposes duplicates and repeat locations, with counts of distinct reporters rather than raw rows, would let a 67,000-call outlier show up as what it is. It would also let the city tell residents something more useful than "please contact 311 to create another complaint." Until then, my rule for 311 stays the same: look at the monthly series and the top addresses before you call anything a trend.

---
*Part of the [NYC — Digital Exploration](https://nyc.apievangelist.com) project. Numbers from NYC 311 Service Requests (`erm2-nwe9`), complaint type "Noise - Residential" (case-insensitive), July 18–December 17, 2026 vs. 2025; the outlier address is matched across its two spellings in the data.*
