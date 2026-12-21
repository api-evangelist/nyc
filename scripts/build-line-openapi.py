#!/usr/bin/env python3
"""Write infra/line/openapi.json: every route the query Lambda serves (infra/api/routes.json),
as the line's routes module reads it, so each call is metered by operation.

Paths are the served ones (/<domain><path>), so the name a call gets always matches what
answered it. operationIds repeat across agencies (55 do), so each is prefixed with its
domain: dof.getParkingViolation. Run after build-api-routes.py; then line-deploy.sh image.
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
routes = json.load(open(os.path.join(ROOT, "infra", "api", "routes.json")))["routes"]
paths = {}
for r in routes:
    paths.setdefault(f"/{r['domain']}{r['path']}", {})["get"] = {"operationId": f"{r['domain']}.{r['operationId']}"}
for pth, op in (("/datasets", "datasets.listDatasets"), ("/datasets/{datasetId}", "datasets.getDatasetRows"),
                ("/datasets/{datasetId}/schema", "datasets.getDatasetSchema")):
    paths[pth] = {"get": {"operationId": op}}
doc = {"openapi": "3.1.0", "info": {"title": "NYC API (line routing)", "version": "1"},
       "servers": [{"url": "https://api.nyc.apievangelist.com"}], "paths": dict(sorted(paths.items()))}
out = os.path.join(ROOT, "infra", "line", "openapi.json")
with open(out, "w") as f:
    json.dump(doc, f, indent=1)
print(f"{len(paths)} paths -> {os.path.relpath(out, ROOT)}")
