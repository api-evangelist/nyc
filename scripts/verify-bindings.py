#!/usr/bin/env python3
"""Check every <domain>/bindings.json against the OpenAPI and against Socrata itself.

For each domain: every OpenAPI operation must appear exactly once. For each bound or
partial operation: the dataset must exist on data.cityofnewyork.us, be tabular (so it can be
mirrored), and every column named in id / fields / filters must be a real fieldName.
Metadata is cached in data/_views-cache/ so reruns don't hit Socrata again.

Writes data/bindings.json (the merged registry the query Lambda reads) and prints a
report. Exits 1 if any binding names a dataset or column that does not exist.
"""
import json, os, sys, time, urllib.request, glob
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
CACHE = "data/_views-cache"
os.makedirs(CACHE, exist_ok=True)
METHODS = {"get", "post", "put", "patch", "delete"}


def view(ds):
    p = f"{CACHE}/{ds}.json"
    if os.path.exists(p):
        return json.load(open(p))
    url = f"https://data.cityofnewyork.us/api/views/{ds}.json"
    for attempt in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "nyc-bindings-check"}), timeout=30) as r:
                v = json.load(r)
            break
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(2 ** attempt); continue
            v = {"_error": e.code}; break
        except Exception as e:
            v = {"_error": str(e)}; time.sleep(1)
    keep = {"_error": v.get("_error"), "name": v.get("name"), "viewType": v.get("viewType"),
            "assetType": v.get("assetType"), "displayType": v.get("displayType"),
            "rowsUpdatedAt": v.get("rowsUpdatedAt"),
            "columns": [c.get("fieldName") for c in v.get("columns", []) if c.get("fieldName")]}
    json.dump(keep, open(p, "w"))
    return keep


def cols_named(b):
    out = []
    if b.get("id"):
        out.append(b["id"])
    out += [c for c in (b.get("fields") or {}).values() if isinstance(c, str)]
    for c in (b.get("filters") or {}).values():
        out += c if isinstance(c, list) else [c] if isinstance(c, str) else []
    return [p.strip() for c in out for p in c.split("+") if p.strip()]


def main():
    m = json.load(open("data/manifest.json"))
    merged, errors, missing = [], [], []
    tally = {}
    for d in m["domains"]:
        did = d["id"]
        bp = f"{did}/bindings.json"
        oa = yaml.safe_load(open(f"{did}/{d['files']['openapi']}"))
        ops = {(meth.upper(), p) for p, o in oa.get("paths", {}).items() for meth in o if meth in METHODS}
        if not os.path.exists(bp):
            missing.append(did); continue
        b = json.load(open(bp))
        seen = {(x.get("method", "").upper(), x.get("path")) for x in b["operations"]}
        if seen != ops:
            errors.append(f"{did}: ops mismatch, missing {sorted(ops - seen)[:3]} extra {sorted(seen - ops)[:3]}")
        for x in b["operations"]:
            st = x.get("status")
            tally[st] = tally.get(st, 0) + 1
            sources = x.get("datasets") or ([x] if x.get("dataset") else [])
            if st in ("bound", "partial") and not sources:
                errors.append(f"{did} {x.get('operationId')}: {st} but no dataset")
            for s in sources:
                v = view(s["dataset"])
                tag = f"{did} {x.get('operationId')} {s['dataset']}"
                if v.get("_error"):
                    errors.append(f"{tag}: dataset fetch {v['_error']}"); continue
                if v.get("viewType") != "tabular" or v.get("displayType") in ("map", "chart"):
                    errors.append(f"{tag}: not mirrorable ({v.get('viewType')}/{v.get('displayType')})")
                bad = [c for c in cols_named(s) if c not in v["columns"]]
                if bad:
                    errors.append(f"{tag}: unknown columns {bad[:5]}")
            x["domain"] = did
            merged.append(x)
    json.dump({"generated": time.strftime("%Y-%m-%d"), "operations": merged}, open("data/bindings.json", "w"), indent=1)
    datasets = {s["dataset"] for x in merged for s in (x.get("datasets") or ([x] if x.get("dataset") else []))}
    print(f"operations {len(merged)}  {tally}  datasets to mirror {len(datasets)}")
    if missing:
        print("no bindings yet:", " ".join(missing))
    for e in errors:
        print("ERROR", e)
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
