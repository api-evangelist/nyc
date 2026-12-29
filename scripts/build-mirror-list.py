#!/usr/bin/env python3
"""data/mirror-datasets.json: every dataset data/bindings.json needs, with the domains and
operations that use it. The weekly sync (infra/sync/sync.py) mirrors exactly this list."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
def load_bindings():
    """data/bindings.json plus any data/bindings-*.json a sister site exports (CUNY: data/bindings-cuny.json)."""
    import glob as _g
    b = json.load(open("data/bindings.json"))
    for f in sorted(_g.glob("data/bindings-*.json")):
        b["operations"] += json.load(open(f))["operations"]
    return b


b = load_bindings()
ds = {}
for op in b["operations"]:
    for s in op.get("datasets") or ([op] if op.get("dataset") else []):
        if s["dataset"].startswith("fruit."):
            continue  # synced from data/fruit-datasets.json, not from a Socrata portal
        d = ds.setdefault(s["dataset"], {"id": s["dataset"], "name": s.get("datasetName"),
                                         "owner": s.get("owner"), "domains": set(), "operations": []})
        if s.get("host"):
            d["host"] = s["host"]  # a dataset on another Socrata portal (CUNY: data.ny.gov)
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
# data/sort-keys.json: chosen lookup columns for datasets no operation binds (the large ones
# the query guard limits to their sorted column). A bound operation's key wins.
SORT_KEYS = json.load(open("data/sort-keys.json"))["datasets"]
# Phase 7 (Kin, 2026-12-21): the data first. Mirror the whole Open Data catalog, not only the
# bound datasets: every dataset under MAX_ROWS (the largest load in staged runs later).
MAX_ROWS = None  # Phase 7b (Kin, 2026-12-22): mirror everything whole; the API's query guard
# (infra/api/handler.py LARGE_ROWS) keeps filters on files over 10M rows to their sorted column
for c in json.load(open("data/opendata-catalog.json"))["datasets"]:
    d = ds.get(c["id"])
    if d:
        d.update(agency=c["agency"], rows=c["rows"]); continue
    if c["rows"] is not None and (MAX_ROWS is None or c["rows"] < MAX_ROWS):
        ds[c["id"]] = {"id": c["id"], "name": c["name"], "owner": None, "agency": c["agency"], "rows": c["rows"],
                       "domains": set(), "operations": [], "scope": "catalog"}
for i, k in SORT_KEYS.items():
    if i in ds and not ds[i].get("sortBy"):
        ds[i]["sortBy"] = k["sortBy"]
        if k.get("derive"):
            ds[i]["derive"] = k["derive"]  # a column the sync builds before sorting on it
for i, k in json.load(open("data/sort-keys.json")).get("geoSort", {}).items():
    if i in ds:
        ds[i]["geoSort"] = k["columns"]
out = [{**d, "domains": sorted(d["domains"])} for d in sorted(ds.values(), key=lambda d: d["id"])]
json.dump({"generated": b.get("generated"), "count": len(out), "datasets": out},
          open("data/mirror-datasets.json", "w"), indent=1)
print(f"{len(out)} datasets to mirror")

# Which agency domains publish each Open Data dataset: the assessment's */opendata-<id>.json
# indexes. /datasets?domain= and the domain pages use it; "domains" stays the bound ones.
import glob
_pub = {}
for _p in glob.glob("*/opendata-*.json"):
    _L = json.load(open(_p))
    for _a in _L if isinstance(_L, list) else []:
        if isinstance(_a, dict) and _a.get("id") and _a.get("type", "dataset") == "dataset":
            _pub.setdefault(_a["id"], set()).add(_p.split("/")[0])
# Datasets newer than the assessment: assign by the catalog's agency name, using the agency ->
# domain mapping the indexed datasets show (only when one domain holds most of that agency's).
import collections as _co
_by_agency = _co.defaultdict(_co.Counter)
for d in out:
    for dom in _pub.get(d["id"], ()):
        if d.get("agency"):
            _by_agency[d["agency"]][dom] += 1
_guess = {}
for ag, c in _by_agency.items():
    dom, n = c.most_common(1)[0]
    if n >= 3 and n >= 0.6 * sum(c.values()):
        _guess[ag] = dom
# offices that sit inside an agency the assessment covers (checked by hand, Dec 22 2026)
_guess.update({"Office of Film, Theatre, and Broadcasting (FILM)": "mome",
               "Latin Media & Entertainment Commission (LMEC)": "mome",
               "Mayor's Office of Environmental Coordination (MOEC)": "mocej",
               # the Civil Service Commission is housed in DCAS (checked Dec 23 2026)
               "Civil Service Commission": "dcas"})
# The rest stay unassigned on purpose (Dec 23 2026; NYC Service got its own assessed page Dec 29): mayoral offices with no page of their own
# (OSE, MOECM, MOFP, MOIA, CECM, CEC, CWI, HRO, Office of the Mayor), stand-alone
# agencies the assessment didn't cover (OPA, OLR), state/bi-state agencies (MTA; its PATH and
# AirTrain layers), and "Other" (the 2018 Squirrel Census, a volunteer project).
_assigned = 0
for d in out:
    if _pub.get(d["id"]):
        d["agencyDomains"] = sorted(_pub[d["id"]])
    elif d.get("agency") in _guess:
        d["agencyDomains"] = [_guess[d["agency"]]]; d["agencyDomainsBy"] = "agency name"; _assigned += 1
print(f"{_assigned} datasets newer than the assessment assigned to a domain by agency name")
json.dump({"generated": b.get("generated"), "count": len(out), "datasets": out},
          open("data/mirror-datasets.json", "w"), indent=1)
# infra/api/datasets.json: the /datasets index the query Lambda serves (Open Data + fruit).
idx = [{"id": d["id"], "name": d.get("name"), "kind": "opendata", "agency": d.get("agency"),
        "domains": sorted(set(d["domains"]) | set(d.get("agencyDomains", []))),
        "rows": d.get("rows"), "source": f"{d.get('host') or 'https://data.cityofnewyork.us'}/d/{d['id']}"} for d in out]
fp = "data/fruit-datasets.json"
if os.path.exists(fp):
    idx += [{"id": d["id"], "name": d["name"], "kind": "fruit", "agency": None, "domains": [d["domain"]],
             "rows": d["rows"], "source": d["url"], "sheet": d["sheet"]} for d in json.load(open(fp))["datasets"]]
json.dump({"generated": b.get("generated"), "count": len(idx), "datasets": idx},
          open("infra/api/datasets.json", "w"), separators=(",", ":"))
print(f"{len(idx)} datasets in the /datasets index")
