#!/usr/bin/env python3
"""Build the home page's search index and data-wealth summary.

data/search-index.json  compact rows for client-side search across every resource:
  domains, live + designed API operations, mirrored Open Data datasets, agency-file
  tables (fruit), JSON Schemas and blog posts.
data/wealth.json        totals and a by-category breakdown for the home page treemap.

Reads only generated data files; run after build-manifest / verify-bindings /
build-mirror-list / build-schemas.
"""
import json, re
from collections import defaultdict

J = lambda p: json.load(open(p))
man = J("data/manifest.json")
cat = {d["id"]: d for d in J("data/opendata-catalog.json")["datasets"]}
mirror = J("data/mirror-datasets.json")["datasets"]
fruit = J("data/fruit-datasets.json")["datasets"]
schemas = J("data/schemas.json")["schemas"]
posts = J("data/blog.json")["posts"]
live = J("infra/line/openapi.json")["paths"]
binds = J("data/bindings.json")["operations"]

doms = {d["id"]: d for d in man["domains"]}
def dom_for(prefix):
    if prefix in doms: return prefix
    for k in doms:
        if k.split(".")[0] == prefix: return k
    return None

def clip(s, n=160):
    s = re.sub(r"\s+", " ", s or "").strip()
    return s if len(s) <= n else s[:n - 1].rsplit(" ", 1)[0] + "…"

# Row schema: [type, title, subtitle, url, weight]. type: d=domain o=operation
# (live) p=designed operation s=dataset t=agency table c=schema b=post
rows = []
for d in man["domains"]:
    rows.append(["d", d["short"], clip(d["tagline"]), f"/{d['id']}/", 0])

summ = {}
for d in man["domains"]:
    for o in d.get("openapiOps", []):
        summ[(d["id"], o["op"])] = o
live_keys = set()
for path, item in live.items():
    for m, op in item.items():
        oid = op.get("operationId", "")
        pre, _, name = oid.partition(".")
        did = dom_for(pre) or dom_for(path.split("/")[1])
        o = summ.get((did, name), {})
        live_keys.add((did, name))
        short = doms[did]["short"] if did else pre
        rows.append(["o", f"{m.upper()} {path}", clip(f"{o.get('summary') or name} · {short}"),
                     f"/{did}/" if did else "/api/", 0])
for d in man["domains"]:
    for o in d.get("openapiOps", []):
        if (d["id"], o["op"]) in live_keys: continue
        rows.append(["p", f"{o['method']} {o['path']}",
                     clip(f"{o.get('summary') or o['op']} · {d['short']} · designed"), f"/{d['id']}/", 0])

for s in mirror:
    c = cat.get(s["id"], {})
    rows.append(["s", s["name"], clip(f"{s.get('agency') or ''} · {c.get('category') or 'Uncategorized'}"),
                 f"https://data.cityofnewyork.us/d/{s['id']}", s.get("rows") or 0])
for f in fruit:
    did = f.get("domain")
    short = doms[did]["short"] if did in doms else did
    rows.append(["t", f["name"], clip(f"{short} · {f.get('kind','').upper()} table"),
                 f"/{did}/" if did in doms else f.get("url", ""), f.get("rows") or 0])
for s in schemas:
    i = s["instances"][0]
    rows.append(["c", s["title"], clip(i.get("description")), f"schema.html?e={s['title']}", 0])
for p in posts:
    rows.append(["b", p["title"], clip(p["summary"]), p["file"].replace(".md", ".html"), 0])

json.dump({"generated": man.get("generated"), "fields": ["type", "title", "sub", "url", "rows"],
           "rows": rows}, open("data/search-index.json", "w"), separators=(",", ":"), ensure_ascii=False)

# wealth: rows and datasets by category across the mirror, plus the agency-file layer
bycat = defaultdict(lambda: [0, 0])
for s in mirror:
    k = cat.get(s["id"], {}).get("category") or "Uncategorized"
    bycat[k][0] += 1; bycat[k][1] += s.get("rows") or 0
fr = [0, 0]
for f in fruit: fr[0] += 1; fr[1] += f.get("rows") or 0
top = sorted(mirror, key=lambda s: -(s.get("rows") or 0))[:8]
count = lambda t: sum(1 for r in rows if r[0] == t)
wealth = {
    "totals": {
        "domains": len(man["domains"]),
        "datasets": len(mirror), "datasetRows": sum(v[1] for v in bycat.values()),
        "tables": fr[0], "tableRows": fr[1],
        "liveOps": count("o"), "designedOps": count("p"),
        "schemas": len(schemas), "posts": len(posts),
        "boundOps": sum(1 for b in binds if b["status"] == "bound"),
    },
    "categories": sorted([{"name": k, "datasets": v[0], "rows": v[1]} for k, v in bycat.items()],
                         key=lambda c: -c["rows"]),
    "agencyFiles": {"tables": fr[0], "rows": fr[1]},
    "largest": [{"id": s["id"], "name": s["name"], "rows": s["rows"]} for s in top],
}
json.dump(wealth, open("data/wealth.json", "w"), indent=1)
print(f"search index: {len(rows)} rows "
      + str({t: count(t) for t in 'dopstcb'}) + f" · wealth: {len(bycat)} categories")
