#!/usr/bin/env python3
"""Contract test: validate live API samples against each operation's designed OpenAPI schema.

Input: one or more sample files from the query Lambda's sweep mode (list of
{path, query, status, body}). For every 200 response, each record in `data` is
validated (JSON Schema 2020-12, all */schemas and nyc-commons registered by $id)
against the item schema of the operation's 200 response.

Output: data/contract-report.json and a summary on stdout. Run with uv:
  uv run --with jsonschema --with pyyaml python scripts/contract-test.py SAMPLES.json [...]
"""
import collections, glob, json, os, re, sys

import yaml
from jsonschema import Draft202012Validator
from referencing import Registry, Resource

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROUTES = json.load(open(os.path.join(ROOT, "infra", "api", "routes.json")))["routes"]
for r in ROUTES:
    r["rx"] = re.compile(r["pattern"])


def registry():
    reg = Registry()
    for f in glob.glob(os.path.join(ROOT, "*", "schemas", "*.json")) + glob.glob(os.path.join(ROOT, "nyc-commons", "*.json")):
        try:
            d = json.load(open(f))
        except Exception:
            continue
        uri = d.get("$id") or "file://" + f
        reg = reg.with_resource(uri, Resource.from_contents(d))
    return reg


REG = registry()
_specs = {}


def spec_for(domain):
    if domain not in _specs:
        out = {}
        for f in sorted(glob.glob(os.path.join(ROOT, domain, "openapi", "*.y*ml"))):
            d = yaml.safe_load(open(f))
            for p, item in (d.get("paths") or {}).items():
                if isinstance(item.get("get"), dict):
                    out[p] = (item["get"], d, f)
        _specs[domain] = out
    return _specs[domain]


def schema_id_for(ref, openapi_file):
    """../schemas/x.json relative to the OpenAPI file -> that schema's $id."""
    path = os.path.normpath(os.path.join(os.path.dirname(openapi_file), ref.split("#")[0]))
    d = json.load(open(path))
    return d.get("$id") or "file://" + path


def item_schema(route):
    """The schema one record of `data` must satisfy, as {"$ref": <$id>} or an inline schema."""
    op, doc, f = spec_for(route["domain"]).get(route["path"], (None, None, None))
    if not op:
        return None
    resp = (op.get("responses") or {}).get("200") or {}
    sch = ((resp.get("content") or {}).get("application/json") or {}).get("schema")
    if not sch:
        return None

    def deref(s):
        while isinstance(s, dict) and "$ref" in s and s["$ref"].startswith("#/"):
            node = doc
            for part in s["$ref"][2:].split("/"):
                node = node[part]
            s = node
        return s

    def ext(s):
        if isinstance(s, dict) and "$ref" in s and not s["$ref"].startswith("#"):
            return {"$ref": schema_id_for(s["$ref"], f)}
        return s

    sch = deref(sch)
    if route["kind"] == "item":
        return ext(sch)
    if sch.get("type") == "array":
        return ext(deref(sch.get("items") or {}))
    for part in sch.get("allOf", []) + [sch]:
        part = deref(part)
        data = (part.get("properties") or {}).get("data")
        if data and data.get("type") == "array":
            return ext(deref(data.get("items") or {}))
    return ext(sch)


def props_of(schema):
    if "$ref" in schema:
        schema = REG.get_or_retrieve(schema["$ref"]).value.contents
    return set((schema.get("properties") or {}).keys())


def main(files):
    samples = [s for f in files for s in json.load(open(f))]
    report, err_kinds = [], collections.Counter()
    type_issues = collections.Counter()
    for s in samples:
        route = next((r for r in ROUTES if r["rx"].match(s["path"])), None)
        entry = {"path": s["path"], "status": s["status"]}
        if not route or s["status"] != 200:
            entry["result"] = "skipped"
            report.append(entry)
            continue
        entry["operationId"] = route["operationId"]
        sch = item_schema(route)
        if not sch:
            entry["result"] = "no-schema"
            report.append(entry)
            continue
        data = s["body"].get("data")
        recs = data if isinstance(data, list) else [data]
        v = Draft202012Validator(sch, registry=REG)
        errors = []
        for rec in recs:
            for e in v.iter_errors(rec):
                field = ".".join(str(x) for x in e.absolute_path) or "(record)"
                kind = e.validator
                errors.append({"field": field, "kind": kind, "message": e.message[:160]})
                err_kinds[kind] += 1
                if kind == "type":
                    type_issues[f"{type(e.instance).__name__} -> {e.validator_value}"] += 1
        declared = props_of(sch)
        seen = set().union(*[set(r) for r in recs if isinstance(r, dict)]) if recs else set()
        filled = {k for r in recs if isinstance(r, dict) for k, x in r.items() if x not in (None, [], {})}
        entry.update({
            "result": "pass" if not errors else "fail",
            "records": len(recs),
            "errors": errors[:20], "errorCount": len(errors),
            "undeclared": sorted(seen - declared),      # returned but not in the design
            "notReturned": sorted(declared - seen),     # designed but never returned
            "filled": f"{len(filled & declared)}/{len(declared)}",
        })
        report.append(entry)

    out = os.path.join(ROOT, "data", "contract-report.json")
    json.dump({"routes": report, "errorKinds": err_kinds, "typeIssues": type_issues}, open(out, "w"), indent=1)
    res = collections.Counter(e["result"] for e in report)
    print("routes:", dict(res))
    print("error kinds:", dict(err_kinds.most_common()))
    print("type issues:", dict(type_issues.most_common(12)))
    tested = [e for e in report if e["result"] in ("pass", "fail")]
    und = sum(1 for e in tested if e["undeclared"])
    nr = sum(1 for e in tested if e["notReturned"])
    print(f"routes returning undeclared fields: {und}; routes missing designed fields: {nr}")
    print("->", os.path.relpath(out, ROOT))


if __name__ == "__main__":
    main(sys.argv[1:])
