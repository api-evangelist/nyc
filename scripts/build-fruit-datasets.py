#!/usr/bin/env python3
"""data/fruit-datasets.json: every low-hanging-fruit table an agency publishes outside NYC Open
Data with more than 10 rows, one dataset per sheet/table, id fruit.<domain>.<slug>. Fetches
each source now; the weekly sync (infra/sync/sync.py) re-fetches and re-parses them.
Fetch failures are kept in the file as findings (status failed), never dropped.
A failed source keeps its datasets from the previous run (carried). Hand-added datasets (sources
no fruit.json names, e.g. the CUNY snapshots this project hosts) go in data/fruit-pinned.json,
never straight into data/fruit-datasets.json: this script rewrites that file.
Run: uv run -q --with pandas --with openpyxl --with xlrd --with lxml --with html5lib --with beautifulsoup4 --with python-calamine python scripts/build-fruit-datasets.py"""
import concurrent.futures as cf, datetime as dt, glob, json, os, sys, warnings
warnings.filterwarnings("ignore")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT); sys.path.insert(0, os.path.join(ROOT, "infra", "sync"))
import fruit as F

items = []
for p in sorted(glob.glob("*/fruit.json")):
    dom = p.split("/")[0]
    for it in json.load(open(p)).get("fruit", []):
        t = str(it.get("type") or "").lower(); mr = str(it.get("machine_readable") or "").lower()
        tabular = any(k in t for k in ("table", "spreadsheet", "excel", "listing", "directory", "csv", "archive"))
        in_od = bool(it.get("opendata_match")) or "soda" in mr or "open data" in mr
        if tabular and not in_od and it.get("url"):
            items.append({"domain": dom, "name": it["name"], "type": it.get("type"), "url": it["url"], "entity": it.get("entity"),
                          **({"finding": it["finding"]} if it.get("finding") else {})})

# Open Data's own fruit: spreadsheets uploaded or linked as files, not datasets
# (data/opendata-files.json, from scripts/build-opendata-files.py). An agency's fruit.json wins.
if os.path.exists("data/opendata-files.json"):
    _seen = {it["url"] for it in items}
    for it in json.load(open("data/opendata-files.json"))["fruit"]:
        if it["url"] not in _seen:
            items.append({k: it[k] for k in ("domain", "name", "type", "url", "entity")} | {"opendataId": it["opendataId"]})

def probe(it):
    try:
        blob, ct = F.fetch(it["url"])
        kind = F.kind_of(it["url"], ct, blob)
        if not kind: return it, "unsupported", ct.split(";")[0] or "unknown type", []
        if kind == "zip":  # Phase 9: every member / layer of an archive (infra/sync/fruit.py)
            import shutil, tempfile
            tmp = tempfile.mkdtemp(prefix="fruitzip-")
            try:
                out = [{"sheet": n, "rows": r, "columns": c} for n, r, c, g in F.zip_tables(F.unzip(blob, tmp)) if F.keeps(r, g)]
            finally:
                shutil.rmtree(tmp, ignore_errors=True)
            return it, ("ok" if out else "small"), kind, out
        out = []
        for sheet, grid in F.tables(blob, kind):
            fields, labels, rows, h = F.tidy(grid)
            if len(rows) > F.MIN_ROWS: out.append({"sheet": sheet, "rows": len(rows), "columns": len(fields)})
        return it, ("ok" if out else "small"), kind, out
    except Exception as e:
        return it, "failed", f"{type(e).__name__}: {e}"[:200], []

# FRUIT_ONLY=substr,substr: re-probe only sources whose url contains one of them; every other
# source keeps its datasets and status from the previous run (a targeted fix, no full re-fetch).
_only = [x for x in os.environ.get("FRUIT_ONLY", "").split(",") if x]
_prev0 = json.load(open("data/fruit-datasets.json")) if _only and os.path.exists("data/fruit-datasets.json") else {}
_listed = {it["url"] for it in items}  # every url some agency's fruit.json still names
if _only:
    items = [it for it in items if any(o in it["url"] for o in _only)]
    print(f"FRUIT_ONLY: re-probing {len(items)} sources")
with cf.ThreadPoolExecutor(12) as ex: res = list(ex.map(probe, items))
datasets, sources, used = [], [], set()
if _only:
    # a url no fruit.json names any more (the agency moved the file and fruit.json was updated)
    # drops with its datasets, so a fix does not leave the old url behind as a finding
    _probed = {it["url"] for it in items}
    _keep = lambda u: u not in _probed and u in _listed
    datasets = [d for d in _prev0.get("datasets", []) if _keep(d["url"]) and not d.get("pinned")]
    sources = [x for x in _prev0.get("sourceList", []) if _keep(x["url"]) and not x.get("pinned")]
    used = {d["id"] for d in datasets}
for it, status, info, sheets in res:
    sources.append({**it, "status": status, ("kind" if status in ("ok", "small") else "detail"): info,
                    "datasets": len(sheets)})
    for s in sheets:
        part = s["sheet"].split("/")[-1] if info == "zip" else s["sheet"]  # zip: the member, not its folders
        base = f"fruit.{it['domain']}.{F.slug(it['name'], 50)}" + ("" if len(sheets) == 1 else "." + F.slug(part, 40 if info == "zip" else 30))
        i, sid = 1, base
        while sid in used: i += 1; sid = f"{base}-{i}"
        used.add(sid)
        datasets.append({"id": sid, "name": it["name"] + ("" if len(sheets) == 1 else f" — {s['sheet']}"),
                         "domain": it["domain"], "entity": it.get("entity"), "url": it["url"], "kind": info,
                         "sheet": s["sheet"], "rows": s["rows"], "columns": s["columns"]})
# A source that fails now (nyc.gov answering 403, a timeout) keeps the datasets the previous run
# found for it, marked carried: an unreachable afternoon must not delete hundreds of datasets
# from the weekly mirror. A source that answers but has no table over 10 rows does drop them.
prev = json.load(open("data/fruit-datasets.json")) if os.path.exists("data/fruit-datasets.json") else {}
_pin_file = json.load(open("data/fruit-pinned.json")) if os.path.exists("data/fruit-pinned.json") else {}
_pin = {d["id"] for d in _pin_file.get("datasets", [])}
failed_urls = {x["url"] for x in sources if x["status"] == "failed"}
have = {d["id"] for d in datasets}
carried = [dict(d, carried=True) for d in prev.get("datasets", [])
           if d["url"] in failed_urls and d["id"] not in have and d["id"] not in _pin]
datasets += carried
# Hand-maintained entries (data/fruit-pinned.json: snapshots this project hosts, e.g. CUNY) are
# merged in on every run, so regenerating never drops them. A pinned id wins over a generated one.
pinned = json.load(open("data/fruit-pinned.json")) if os.path.exists("data/fruit-pinned.json") else {}
pin_ids = {d["id"] for d in pinned.get("datasets", [])}
datasets = [d for d in datasets if d["id"] not in pin_ids] + [dict(d, pinned=True) for d in pinned.get("datasets", [])]
# "superseded": a table that is an older copy of another in the same workbook (checked by hand)
# is left out of the mirror; the reason stays in fruit-pinned.json.
_sup = {x["id"] for x in pinned.get("superseded", [])}
datasets = [d for d in datasets if d["id"] not in _sup]
pin_urls = {x["url"] for x in pinned.get("sourceList", [])}
sources = [x for x in sources if x["url"] not in pin_urls] + [dict(x, pinned=True) for x in pinned.get("sourceList", [])]
tally = {}
for s in sources: tally[s["status"]] = tally.get(s["status"], 0) + 1
json.dump({"generated": dt.date.today().isoformat(), "rule": f"tables with more than {F.MIN_ROWS} rows",
           "count": len(datasets), "sources": tally, "datasets": datasets, "sourceList": sources},
          open("data/fruit-datasets.json", "w"), indent=1)
print(f"{len(items)} fruit tables outside Open Data: {tally}; {len(datasets)} datasets ({len(pin_ids)} pinned, {len(carried)} carried from the last run)")
