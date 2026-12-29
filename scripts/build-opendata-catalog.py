#!/usr/bin/env python3
"""data/opendata-catalog.json: every dataset NYC Open Data (data.cityofnewyork.us) lists, with
agency, category, columns, last update and a live row count. build-mirror-list.py reads it to
mirror the whole catalog (Phase 7: every dataset under MAX_ROWS, plus every bound one)."""
import concurrent.futures as cf, datetime as dt, json, os, urllib.parse, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
UA = {"User-Agent": "nyc.apievangelist.com catalog"}
def get(u, timeout=90): return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=timeout))
res, off = [], 0
while True:
    r = get(f"https://api.us.socrata.com/api/catalog/v1?domains=data.cityofnewyork.us&only=dataset&limit=1000&offset={off}")["results"]
    res += r; off += 1000
    if len(r) < 1000: break
def md(x, k): return next((m["value"] for m in x["classification"].get("domain_metadata", []) if m["key"] == k), None)
cat = [{"id": x["resource"]["id"], "name": x["resource"]["name"], "agency": md(x, "Dataset-Information_Agency"),
        "category": x["classification"].get("domain_category"), "updated": x["resource"].get("data_updated_at"),
        "columns": len(x["resource"].get("columns_field_name", [])),
        "description": (x["resource"].get("description") or "")[:500]} for x in res]
def count(d):
    # the biggest tables (100M+ rows) can take minutes to count: a second, longer try, so a slow
    # count doesn't leave rows null and drop the dataset from the mirror (5 did, Dec 21)
    for t in (90, 600):
        try: return d["id"], int(get(f"https://data.cityofnewyork.us/resource/{d['id']}.json?" + urllib.parse.urlencode({"$select": "count(*) as n"}), t)[0]["n"])
        except Exception: pass
    return d["id"], None
with cf.ThreadPoolExecutor(24) as ex: n = dict(ex.map(count, cat))
for d in cat: d["rows"] = n[d["id"]]
json.dump({"generated": dt.date.today().isoformat(), "count": len(cat), "rows": sum(d["rows"] or 0 for d in cat),
           "datasets": sorted(cat, key=lambda d: d["id"])}, open("data/opendata-catalog.json", "w"), indent=1)
print(f"{len(cat)} Open Data datasets, {sum(d['rows'] or 0 for d in cat):,} rows, {sum(d['rows'] is None for d in cat)} without a count")
