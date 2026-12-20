#!/usr/bin/env python3
"""Compile data/bindings.json + each domain's OpenAPI into infra/api/routes.json.

Only GET operations with status bound or partial become routes. Each route gets:
  domain, operationId, path (the designed path), kind (list | item), params
  (the OpenAPI's query/path parameter names), and sources (one per dataset:
  dataset, id, fields, filters, where). The query Lambda serves them at
  /<domain><path>.
"""
import glob, json, os, re, sys
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "infra", "api", "routes.json")
SHAPES = os.path.join(ROOT, "infra", "api", "shapes.json")


def normalize_where(src, siblings):
    """Bindings sometimes put a constant in `where` ("'X' AS col", "flag = true (constant per
    source)"). Those are values for a field, not conditions: move them to `constants`."""
    w = (src.get("where") or "").strip()
    m = re.fullmatch(r"'(.*)'\s+AS\s+(\w+)", w, re.I)
    if m:
        val, col = m.groups()
        field = next((f for sib in siblings for f, c in (sib.get("fields") or {}).items() if c == col), col)
        src["constants"] = {field: val}
        src["where"] = None
        return
    m = re.fullmatch(r"(\w+)\s*=\s*(true|false)\s*\(constant per source\)", w, re.I)
    if m:
        src["constants"] = {m.group(1): m.group(2).lower() == "true"}
        src["where"] = None


def load_openapi(domain):
    specs = {}
    for f in sorted(glob.glob(os.path.join(ROOT, domain, "openapi", "*.y*ml"))):
        d = yaml.safe_load(open(f))
        comps = (d.get("components") or {}).get("parameters") or {}
        for path, item in (d.get("paths") or {}).items():
            shared = item.get("parameters") or []
            for method, op in item.items():
                if method not in ("get", "post", "put", "patch", "delete") or not isinstance(op, dict):
                    continue
                names = []
                for p in shared + (op.get("parameters") or []):
                    if "$ref" in p:
                        p = comps.get(p["$ref"].split("/")[-1], {})
                    if p.get("name"):
                        names.append(p["name"])
                specs[(method.upper(), path)] = {"params": names, "kind": kind_of(op)}
    return specs


def kind_of(op):
    """list when the 200 response is an array or carries a `data` array; else item."""
    r = ((op.get("responses") or {}).get("200") or (op.get("responses") or {}).get("201") or {})
    schema = (((r.get("content") or {}).get("application/json") or {}).get("schema")) or {}
    text = json.dumps(schema)
    if schema.get("type") == "array" or '"data": {"type": "array"' in text:
        return "list"
    return "item"


def main():
    ops = json.load(open(os.path.join(ROOT, "data", "bindings.json")))["operations"]
    routes, skipped = [], {}
    shapes = {k: v for k, v in json.load(open(SHAPES)).items() if not k.startswith("_")} if os.path.exists(SHAPES) else {}
    used = set()
    cache = {}
    for o in ops:
        if o["method"] != "GET" or o["status"] not in ("bound", "partial"):
            skipped[o["status"] if o["method"] == "GET" else "write"] = skipped.get(o["status"] if o["method"] == "GET" else "write", 0) + 1
            continue
        dom = o["domain"]
        if dom not in cache:
            cache[dom] = load_openapi(dom)
        spec = cache[dom].get(("GET", o["path"]), {"params": [], "kind": "list"})
        srcs = o.get("datasets") or [o]
        sources = [{k: s.get(k) for k in ("dataset", "datasetName", "owner", "id", "fields", "filters", "where")}
                   for s in srcs if s.get("dataset")]
        for src in sources:
            normalize_where(src, sources)
        shape = shapes.get(f"{dom} {o['path']}") or {}
        for src in sources:
            extra = (shape.get("sources") or {}).get(src["dataset"]) or {}
            src.update(extra)
        if not sources:
            skipped["no-dataset"] = skipped.get("no-dataset", 0) + 1
            continue
        routes.append({
            "domain": dom, "operationId": o["operationId"], "path": o["path"],
            "pattern": "^/" + re.escape(dom) + re.sub(r"\\\{(\w+)\\\}", r"(?P<\1>[^/]+)", re.escape(o["path"])) + "$",
            "kind": spec["kind"], "params": spec["params"], "status": o["status"],
            "note": o.get("note") or "", "sources": sources,
            **({"join": shape["join"]} if shape.get("join") else {}),
        })
        used.add(f"{dom} {o['path']}")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump({"routes": routes}, open(OUT, "w"), indent=1)
    ds = {s["dataset"] for r in routes for s in r["sources"]}
    print(f"{len(routes)} routes over {len(ds)} datasets in {len({r['domain'] for r in routes})} domains -> {os.path.relpath(OUT, ROOT)}")
    print("skipped:", skipped)
    unknown = set(shapes) - used
    if unknown:
        sys.exit(f"shapes.json names routes that do not exist: {sorted(unknown)}")
    print(f"{len(used & set(shapes))} routes shaped by shapes.json")


if __name__ == "__main__":
    sys.exit(main())
