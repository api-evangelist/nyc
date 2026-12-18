# Binding brief: link each designed operation to its NYC Open Data source

Context: we are building one read-only REST API across NYC agencies (see `API-PLAN.md`). Each domain folder (`<domain>/`) has a designed OpenAPI (`<domain>/openapi/*.yaml`), JSON Schemas (`<domain>/schemas/`), a fruit index (`<domain>/fruit.json`, whose `opendata_match` names candidate datasets) and the agency's Open Data assets (`<domain>/opendata-*.json`; the `columns` there are empty, so fetch real columns as below). The data will be served from a **weekly mirror of NYC Open Data** (Socrata, data.cityofnewyork.us), queried with DuckDB. An operation can only return data if it is **bound** to a dataset in the mirror.

## Your job

For each domain assigned to you, write **`<domain>/bindings.json`** covering **every operation** in that domain's OpenAPI. Do not skip any.

## How to bind

1. Read the operation: its path, parameters, response schema and the object schema it `$ref`s.
2. Find the best source dataset. Candidates: the fruit index's `opendata_match`, the domain's `opendata-*.json`, and the Socrata catalog: `curl -s "https://api.us.socrata.com/api/catalog/v1?domains=data.cityofnewyork.us&q=<words>&limit=10"`. A dataset owned by **another** agency is fine (e.g. a borough president's land-use op may bind to a DCP dataset); say so in `note`.
3. **Verify the real columns**: `curl -s "https://data.cityofnewyork.us/api/views/<id>.json"`, then read `.columns[].fieldName` and `.dataTypeName`. Also read `.viewType` and `.assetType`: only tabular datasets (`viewType: tabular`, or `assetType: dataset`) can be mirrored. Maps, charts, filtered views and external links cannot be mirrored; bind to their parent dataset if there is one. Check `rowsUpdatedAt` so you can note datasets that have gone stale (not updated in more than 2 years).
4. Map fields: for each property of the response object, give the source column (`fieldName`), or `null` if the dataset has none. Map each query/path parameter to the column it filters on.
5. Never invent a dataset id or a column. Every id and column you write must come from a `views/<id>.json` response you fetched. If you are unsure, use `partial` and explain.

## Status values

- `bound`: one dataset serves the operation; the id and filters resolve to the real columns.
- `partial`: a dataset exists but covers only some fields or some of the scope; list what is missing in `note`.
- `no-source`: no public tabular dataset holds this data. Say where the data lives instead (a PDF, an HTML page, an internal system, a vendor portal); this is a finding, so be specific.
- `write`: a POST/PUT/PATCH/DELETE operation, i.e. a transaction. The mirror is read-only; still record which dataset would reflect the result, if any.

## Output format (exactly this shape, valid JSON)

```json
{
  "domain": "dot",
  "boundAt": "2026-12-18",
  "operations": [
    {
      "operationId": "listBikeRoutes",
      "method": "GET",
      "path": "/bike-routes",
      "status": "bound",
      "dataset": "mzxg-pwib",
      "datasetName": "New York City Bike Routes",
      "owner": "DOT",
      "rowsUpdatedAt": "2026-11-02",
      "id": "segmentid",
      "fields": {"bikeId": "segmentid", "street": "street", "borough": "boro", "facilityClass": "facilitycl"},
      "filters": {"borough": "boro", "q": ["street"]},
      "where": null,
      "note": ""
    }
  ]
}
```

- `id`: the column that identifies one record (for `/things/{id}` operations).
- `where`: a static SQL condition that narrows a shared dataset to this operation's scope (e.g. `"agency = 'DOT'"` for a 311 subset), or `null`.
- For `{id}` operations, the path parameter goes in `filters` against the `id` column.
- If several datasets serve one operation (a union), use `"datasets": [...]` objects with the same keys, in place of `dataset`, and explain in `note`.

## Rules

- Only write `<domain>/bindings.json` files for your assigned domains. Do not edit any other file. Do not run git.
- Use `curl` with `-s` and a short timeout; Socrata may rate limit, so pause briefly if you get 429s.
- When you finish, validate each file with `python3 -m json.tool <file> >/dev/null`, and check that it lists exactly as many operations as the OpenAPI has.
- Return a short report: per domain, the counts of bound / partial / no-source / write, plus the most notable `no-source` findings (data that the city clearly has but does not publish).
