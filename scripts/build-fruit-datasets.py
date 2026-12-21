#!/usr/bin/env python3
"""data/fruit-datasets.json: every low-hanging-fruit table an agency publishes outside NYC Open
Data with more than 10 rows, one dataset per sheet/table, id fruit.<domain>.<slug>. Fetches
each source now; the weekly sync (infra/sync/sync.py) re-fetches and re-parses them.
Fetch failures are kept in the file as findings (status failed), never dropped.
Run: uv run -q --with pandas --with openpyxl --with xlrd --with lxml --with html5lib --with beautifulsoup4 python scripts/build-fruit-datasets.py"""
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
        tabular = any(k in t for k in ("table", "spreadsheet", "excel", "listing", "directory", "csv"))
        in_od = bool(it.get("opendata_match")) or "soda" in mr or "open data" in mr
        if tabular and not in_od and it.get("url"):
            items.append({"domain": dom, "name": it["name"], "type": it.get("type"), "url": it["url"], "entity": it.get("entity")})

def probe(it):
    try:
        blob, ct = F.fetch(it["url"])
        kind = F.kind_of(it["url"], ct)
        if not kind: return it, "unsupported", ct.split(";")[0] or "unknown type", []
        out = []
        for sheet, grid in F.tables(blob, kind):
            fields, labels, rows, h = F.tidy(grid)
            if len(rows) > F.MIN_ROWS: out.append({"sheet": sheet, "rows": len(rows), "columns": len(fields)})
        return it, ("ok" if out else "small"), kind, out
    except Exception as e:
        return it, "failed", f"{type(e).__name__}: {e}"[:200], []

with cf.ThreadPoolExecutor(12) as ex: res = list(ex.map(probe, items))
datasets, sources, used = [], [], set()
for it, status, info, sheets in res:
    sources.append({**it, "status": status, ("kind" if status in ("ok", "small") else "detail"): info,
                    "datasets": len(sheets)})
    for s in sheets:
        base = f"fruit.{it['domain']}.{F.slug(it['name'], 50)}" + ("" if len(sheets) == 1 else "." + F.slug(s["sheet"], 30))
        i, sid = 1, base
        while sid in used: i += 1; sid = f"{base}-{i}"
        used.add(sid)
        datasets.append({"id": sid, "name": it["name"] + ("" if len(sheets) == 1 else f" — {s['sheet']}"),
                         "domain": it["domain"], "entity": it.get("entity"), "url": it["url"], "kind": info,
                         "sheet": s["sheet"], "rows": s["rows"], "columns": s["columns"]})
tally = {}
for s in sources: tally[s["status"]] = tally.get(s["status"], 0) + 1
json.dump({"generated": dt.date.today().isoformat(), "rule": f"tables with more than {F.MIN_ROWS} rows",
           "count": len(datasets), "sources": tally, "datasets": datasets, "sourceList": sources},
          open("data/fruit-datasets.json", "w"), indent=1)
print(f"{len(items)} fruit tables outside Open Data: {tally}; {len(datasets)} datasets")
