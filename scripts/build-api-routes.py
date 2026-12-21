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


# ---- schema compilation: each route's record schema -> compact shape for the handler's conform()

_SCHEMAS = None


def schemas():
    global _SCHEMAS
    if _SCHEMAS is None:
        _SCHEMAS = {}
        for f in glob.glob(os.path.join(ROOT, "*", "schemas", "*.json")) + glob.glob(os.path.join(ROOT, "nyc-commons", "*.json")):
            try:
                d = json.load(open(f))
            except Exception:
                continue
            _SCHEMAS[d.get("$id") or "file://" + f] = d
    return _SCHEMAS


def resolve(ref, base):
    """$ref (relative file, absolute $id, and/or #/pointer) against base $id -> (schema, its $id)."""
    file, _, ptr = ref.partition("#")
    uri = base if not file else (file if "://" in file else base.rsplit("/", 1)[0] + "/" + file)
    node = schemas().get(uri)
    if node is None:
        return None, uri
    for part in [p for p in ptr.split("/") if p]:
        node = node.get(part, {}) if isinstance(node, dict) else {}
    return node, uri


def compile_shape(sch, base, depth=0):
    if not isinstance(sch, dict) or depth > 6:
        return {}
    while "$ref" in sch:
        sch, base = resolve(sch["$ref"], base)
        if sch is None:
            return {}
    for comb in ("allOf", "anyOf", "oneOf"):
        if comb in sch:  # merge the object-ish branches
            merged = {"t": [], "p": {}}
            for b in sch[comb]:
                c = compile_shape(b, base, depth + 1)
                merged["t"] += [t for t in c.get("t", []) if t not in merged["t"]]
                merged["p"].update(c.get("p", {}))
                for k in ("e", "i", "c", "a", "x"):
                    if k in c:
                        merged[k] = c[k]
            own = {k: v for k, v in sch.items() if k != comb}
            if own:
                c = compile_shape(own, base, depth + 1)
                merged["t"] += [t for t in c.get("t", []) if t not in merged["t"]]
                merged["p"].update(c.get("p", {}))
            return {k: v for k, v in merged.items() if v}
    out = {}
    t = sch.get("type")
    if t:
        out["t"] = t if isinstance(t, list) else [t]
    if "enum" in sch:
        out["e"] = [e for e in sch["enum"] if e is not None]
    if "properties" in sch:
        out["p"] = {k: compile_shape(v, base, depth + 1) for k, v in sch["properties"].items()}
        out.setdefault("t", ["object"])
    if "items" in sch:
        out["i"] = compile_shape(sch["items"], base, depth + 1)
    ap = sch.get("additionalProperties")
    if ap is False and "properties" in sch:
        out["c"] = True  # closed: keys the design does not declare are dropped
    elif isinstance(ap, dict):
        out["a"] = compile_shape(ap, base, depth + 1)
    if isinstance(sch.get("pattern"), str):
        out["x"] = sch["pattern"]
    return out


def record_shape(op, openapi_file, doc, kind):
    resp = (op.get("responses") or {}).get("200") or {}
    sch = ((resp.get("content") or {}).get("application/json") or {}).get("schema")
    if not sch:
        return None

    def local(s):
        while isinstance(s, dict) and "$ref" in s and s["$ref"].startswith("#/"):
            node = doc
            for part in s["$ref"][2:].split("/"):
                node = node[part]
            s = node
        return s

    def base_of(s):
        if isinstance(s, dict) and "$ref" in s and not s["$ref"].startswith("#"):
            path = os.path.normpath(os.path.join(os.path.dirname(openapi_file), s["$ref"].split("#")[0]))
            d = json.load(open(path))
            return compile_shape(d, d.get("$id") or "file://" + path)
        return compile_shape(s, "file://" + openapi_file)

    sch = local(sch)
    if kind == "list":
        if sch.get("type") == "array":
            return base_of(local(sch.get("items") or {}))
        for part in sch.get("allOf", []) + [sch]:
            part = local(part)
            data = (part.get("properties") or {}).get("data")
            if data and data.get("type") == "array":
                return base_of(local(data.get("items") or {}))
    return base_of(sch)


# ---- lift: an object field bound to one column (or a+b) -> {subField: column}, by column name

ALIASES = {
    "communityboard": ["communityBoard", "communityDistrict", "borocd"], "commboard": ["communityBoard", "communityDistrict"],
    "cb": ["communityBoard"], "cd": ["communityDistrict", "communityBoard"], "borocd": ["borocd", "communityDistrict"],
    "communitydistrict": ["communityDistrict", "communityBoard"], "communitydistirct": ["communityDistrict"],
    "council": ["councilDistrict"], "coundist": ["councilDistrict"], "councildist": ["councilDistrict"],
    "ccdistrict": ["councilDistrict"], "councildistrict": ["councilDistrict"], "citycouncildistrict": ["councilDistrict"],
    "censustract": ["censusTract", "censusTract2020"], "ct2010": ["censusTract"], "ct2020": ["censusTract2020", "censusTract"],
    "zip": ["zipCode", "zip"], "zipcode": ["zipCode", "zip"], "postcode": ["zipCode", "zip"], "incidentzip": ["zipCode", "zip"],
    "boro": ["borough"], "boroname": ["borough"], "boroughname": ["borough"], "boroid": ["borocode", "borough"],
    "address": ["full", "line1", "address", "streetAddress", "premisesAddress", "street"],
    "premaddr": ["premisesAddress", "street"], "buildingaddress": ["streetAddress", "street"], "streetaddress": ["streetAddress", "street"],
    "streetname": ["street", "streetName"], "housenumber": ["houseNumber"],
    "agency": ["acronym", "code", "name"], "agencyname": ["name", "agencyName"], "officecd": ["code"],
    "assemdist": ["stateAssemblyDistrict", "assemblyDistrict"], "stsendist": ["stateSenateDistrict"],
    "congdist": ["usCongressionalDistrict", "congressionalDistrict"], "nystateassemblydistrict": ["stateAssemblyDistrict"],
    "policeprct": ["policePrecinct"], "firecomp": ["fireCompany"], "schooldist": ["schoolDistrict"],
    "healtharea": ["healthArea"], "sanitboro": ["sanitationBorough"], "latitude": ["latitude"], "longitude": ["longitude"],
    "binnumber": ["bin"], "bct2020": ["censusTract", "censusTract2020"], "nta2020": ["nta"], "ntaname": ["nta", "neighborhood"],
    "communitycouncil": ["councilDistrict"], "lotnumber": ["lot"], "propertyaddress": ["address", "full", "line1"],
    "listtitledesc": ["titleDescription", "name"], "listagencydesc": ["name"], "wkt": ["geometry"],
}


def _n(x):
    return re.sub(r"[^a-z0-9]", "", str(x).lower())


def match_sub(col, subs, used):
    nc = _n(col)
    byn = {_n(k): k for k in subs}
    if nc in byn and byn[nc] not in used:
        return byn[nc]
    for cand in ALIASES.get(nc, []):
        if cand in subs and cand not in used:
            return cand
    best = None
    for k in subs:  # containment, e.g. ny_state_assembly_district ~ stateAssemblyDistrict
        nk = _n(k)
        if k not in used and len(nk) >= 4 and (nk in nc or nc in nk):
            if best is None or abs(len(nk) - len(nc)) < abs(len(_n(best)) - len(nc)):
                best = k
    return best


_cols = {}


def dataset_cols(ds):
    if ds not in _cols:
        try:
            _cols[ds] = json.load(open(os.path.join(ROOT, "data", "_views-cache", f"{ds}.json"))).get("columns") or []
        except Exception:
            _cols[ds] = []
    return _cols[ds]


def lift(sources, shape, stats):
    props = (shape or {}).get("p") or {}
    originals = {id(src): dict(src.get("fields") or {}) for src in sources}
    for src in sources:
        fields = src.get("fields") or {}
        for name, spec in list(fields.items()):
            sh = props.get(name) or {}
            subs = sh.get("p") or {}
            if not isinstance(spec, str) or not subs or "string" in (sh.get("t") or []):
                continue
            used, out, dropped = set(), {}, []
            cols_in = spec.split("+")
            for col in cols_in:
                sub = match_sub(col, subs, used)
                if not sub:
                    dropped.append(col)
                    continue
                used.add(sub)
                out[sub] = col
            # partial lift: a column with no designed home is left out of the object (and logged)
            # rather than the whole object arriving as one space-joined string
            if not out or len(out) * 2 < len(cols_in):
                stats["unlifted"] += 1
                continue
            if dropped:
                stats.setdefault("droppedColumns", []).append(f"{src['dataset']} {name}: {'+'.join(dropped)}")
            cols = dataset_cols(src["dataset"])
            for a, b in (("latitude", "longitude"), ("longitude", "latitude")):
                if out.get(a) and b in subs and b not in out:
                    twin = out[a].replace(a, b)
                    if twin in cols:
                        out[b] = twin
            fields[name] = out
            stats["lifted"] += 1
    # a union needs one type per field: keep a lift only if every source that maps the field lifted it
    if len(sources) > 1:
        names = {n for s in sources for n in (s.get("fields") or {})}
        for n in names:
            specs = [(s, (s.get("fields") or {}).get(n)) for s in sources if (s.get("fields") or {}).get(n) is not None]
            lifted = [sp for _, sp in specs if isinstance(sp, dict)]
            plain = [sp for _, sp in specs if isinstance(sp, str)]
            if lifted and plain:
                for src, sp in specs:
                    if isinstance(sp, dict) and all(isinstance(c, str) for c in sp.values()) and n in originals.get(id(src), {}):
                        src["fields"][n] = originals[id(src)][n]
                        stats["lifted"] -= 1
                        stats["reverted"] = stats.get("reverted", 0) + 1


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
                kind = kind_of(op)
                specs[(method.upper(), path)] = {"params": names, "kind": kind,
                                                 "shape": record_shape(op, f, d, kind) if method == "get" else None}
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
    for f in sorted(glob.glob(os.path.join(ROOT, "data", "bindings-*.json"))):  # sister sites (CUNY)
        ops += json.load(open(f))["operations"]
    routes, skipped = [], {}
    shapes = {k: v for k, v in json.load(open(SHAPES)).items() if not k.startswith("_")} if os.path.exists(SHAPES) else {}
    used = set()
    stats = {"lifted": 0, "unlifted": 0}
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
        sources = [{k: s.get(k) for k in ("dataset", "datasetName", "owner", "host", "id", "fields", "filters", "where", "rows", "rowsRequire") if k in s or k in ("dataset", "fields", "filters", "where")}
                   for s in srcs if s.get("dataset")]
        for src in sources:
            normalize_where(src, sources)
        lift(sources, spec.get("shape"), stats)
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
            "note": o.get("note") or "", "sources": sources, "shape": spec.get("shape"),
            **({"join": shape["join"]} if shape.get("join") else {}),
            **({"order": o["order"]} if o.get("order") else {}),  # newest first on an output field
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
    dropped = stats.pop("droppedColumns", [])
    print(f"{len(used & set(shapes))} routes shaped by shapes.json; object fields lifted from columns: {stats}")
    json.dump(sorted(set(dropped)), open(os.path.join(ROOT, "data", "lift-dropped-columns.json"), "w"), indent=1)
    print(f"{len(set(dropped))} partial lifts left columns out -> data/lift-dropped-columns.json")


if __name__ == "__main__":
    sys.exit(main())
