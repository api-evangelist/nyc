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
        d["domains"].add(op["domain"])
        d["operations"].append(f'{op["domain"]}:{op.get("operationId")}')
out = [{**d, "domains": sorted(d["domains"])} for d in sorted(ds.values(), key=lambda d: d["id"])]
json.dump({"generated": b.get("generated"), "count": len(out), "datasets": out},
          open("data/mirror-datasets.json", "w"), indent=1)
print(f"{len(out)} datasets to mirror")
