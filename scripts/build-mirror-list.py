#!/usr/bin/env python3
"""data/mirror-datasets.json: every dataset data/bindings.json needs, with the domains and
operations that use it. The weekly sync (infra/sync/sync.py) mirrors exactly this list."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
b = json.load(open("data/bindings.json"))
ds = {}
for op in b["operations"]:
    for s in op.get("datasets") or ([op] if op.get("dataset") else []):
        d = ds.setdefault(s["dataset"], {"id": s["dataset"], "name": s.get("datasetName"),
                                         "owner": s.get("owner"), "domains": set(), "operations": []})
        if s.get("mirror") and not d.get("mirror"):
            d["mirror"] = s["mirror"]  # narrowing the sync applies (see infra/sync/sync.py)
        d["domains"].add(op["domain"])
        d["operations"].append(f'{op["domain"]}:{op.get("operationId")}')
# sortBy: the column path-keyed operations look records up by. The sync writes the Parquet
# file sorted on it, so an exact match reads one or two row groups instead of the whole file.
import collections, re
keys = collections.defaultdict(collections.Counter)
for op in b["operations"]:
    params = re.findall(r"\{(\w+)\}", op.get("path", ""))
    for s in op.get("datasets") or ([op] if op.get("dataset") else []):
        for p in params:
            c = (s.get("filters") or {}).get(p)
            if isinstance(c, str) and c and "+" not in c:
                keys[s["dataset"]][c] += 1
        if params:
            break  # only the primary source answers for the path parameter
for d in ds.values():
    if keys[d["id"]]:
        d["sortBy"] = keys[d["id"]].most_common(1)[0][0]
out = [{**d, "domains": sorted(d["domains"])} for d in sorted(ds.values(), key=lambda d: d["id"])]
json.dump({"generated": b.get("generated"), "count": len(out), "datasets": out},
          open("data/mirror-datasets.json", "w"), indent=1)
print(f"{len(out)} datasets to mirror")
