# I Designed an API for New York City. Now 487 of Its Operations Answer.

![street line drawing of New York City](blog/images/the-nyc-api-is-live.svg)

*By Kin Lane ([API Evangelist](https://apievangelist.com)) · December 21, 2026*

For most of this year I have been designing the APIs New York City would publish if each agency designed one around the things people actually ask it about. Every domain on this site has one: an OpenAPI, a set of JSON Schemas, and an MCP server design. Across 79 domains that adds up to 853 operations. Until this week they were artifacts. You could read them, argue with them, and lint them, but you couldn't call them.

Now you can call 487 of them. [The NYC API](https://nyc.apievangelist.com/api/) serves the read operations from 73 agencies, from a weekly mirror of NYC Open Data. Sign in with GitHub and you get a free key good for 1,000 calls a day.

The part I care about isn't that the data is reachable. It already was, through Socrata, one dataset at a time. The part I care about is that it answers in the designed shape. A tax bill comes back as a tax bill, with the property's `bbl` in the same place a DOB permit or an HPD registration puts it. Field names are words, not column codes. A borough is "Brooklyn," not "3," not "K," not "BK." Each operation was bound by hand to the datasets that hold its data, and 332 of them have been called and had their responses validated against the schema they were designed to return.

I also want to be honest about the gaps, because they are the point of the exercise. 284 operations are fully bound. Every designed field has a public source. The other 203 are partial: some field the agency should obviously be able to tell you has no public dataset behind it. Those come back `null`, not invented. Each domain page now has a Live API tab that shows which is which, the datasets behind each route, and a tested example call. Another 275 read operations have nothing public to bind to at all, and they don't answer. That list is its own story about what the city doesn't publish. The 91 write operations, like filing a complaint or applying for a permit, stay designs.

Two datasets were too big to mirror as they are, and how I handled them says something about what an API is for. The high-volume for-hire trip records (Uber, Lyft, Via and Juno) run to 232.5 million rows for a single year. Nobody needs those one at a time through an API. What a reporter, a council staffer or an agent actually asks is how many trips happened, where, by whom, and for how much. So that dataset is served as 188,335 daily totals by company and pickup zone. Ask it how many Lyft pickups there were at JFK on the first days of 2023, and it answers between 2,400 and 3,200 a day in under a second. The Department of Finance's property tax bills keep only the latest quarterly extract, 6.8 million rows, rather than every extract back through the years.

This isn't the City's API, and it isn't trying to be. It's a working argument. The designs were the claim that New York could be operated through a coherent set of APIs, and that agents could use them safely. Serving them is the test of that claim against the data the city actually publishes. Where the designs hold, there is now an API anyone can call. Where they don't, the nulls show exactly what's missing.

[Get a key](https://api.nyc.apievangelist.com/keys) and tell me what breaks.

---
*Part of the [NYC — Digital Modernization](https://nyc.apievangelist.com) project. Counts from the API's route table and contract test on December 21, 2026; the mirror is the weekly NYC Open Data snapshot of that date (high-volume FHV trips `u253-aew4`, 2023; DOF property tax bills `scjx-j6np`, 2026-11-15 extract). See [the API page](https://nyc.apievangelist.com/api/).*
