# Contract-fix brief: make each bound operation return what its design says

Context: `/Users/kinlane/Github/new-york/nyc` holds one read-only REST API across NYC agencies. Each domain folder `<domain>/` has a designed OpenAPI (`<domain>/openapi/*.yaml`), JSON Schemas (`<domain>/schemas/*.json`, plus shared `nyc-commons/*.json`) and **`<domain>/bindings.json`**, which maps every operation's response fields to columns of NYC Open Data datasets (format: `scripts/BINDING-BRIEF.md`). A query engine serves the bindings from a mirror of those datasets. A contract test validated live responses against the designed schemas; the failures for your domains are in worksheets:

  `/private/tmp/claude-501/s/914278866603/scratchpad/fix/<domain>.json`

Each worksheet entry is one failing operation: its `errors` (field, JSON Schema keyword, message, count), `designedButNeverReturned`, the `compiledSources` (the binding as the engine compiled it, after automatic fixes) and a live `sampleRecord`.

## Your job

For each assigned domain, edit **only `<domain>/bindings.json`** so that the failing operations return records that satisfy their designed schema, wherever the source data allows it. Do not edit schemas, OpenAPI, other domains, or any other file. Do not run git.

## What the engine already does (do not duplicate)

- Converts types to the schema (string <-> number/integer/boolean), drops nulls, matches enums case-insensitively, maps borough codes/names (1, MN, BK, "BROOKLYN"...) to the designed borough enum, parses `POINT (lon lat)` / `(lat, lon)` text into `{latitude, longitude}`.
- Field names with dots (`"coordinates.latitude": "lat"`) become nested objects.
- A plain string spec on a field the design types as an object is auto-lifted when every column's name matches a sub-property. The worksheet's `compiledSources` shows the result; if a field still fails there, write an explicit spec.

## Field spec forms (values in `fields`)

- `"col"`: one column. `"a+b"`: columns joined with a space.
- `{"sub": <spec>, ...}`: a nested object; keys MUST be the designed sub-property names (read the schema).
- `{"$column": "col", "$map": {"raw value": "Designed value", ...}, "$default": "Other"}`: map raw values onto a designed enum. `$default` is optional: give it only if the enum has a catch-all (e.g. "Other"); without it, unmapped values pass through unchanged.
- `{"$value": x}`: a literal constant (use for a per-dataset discriminator, e.g. `{"$value": "yellow"}` for a serviceType).
- `{"$split": "col", "$sep": ";"}`: an array from delimited text.
- `null`: no source.
- Avoid bare lists of columns (`["a","b"]`): they produce raw column-name keys that the design rejects. Use a dict with designed keys.

## How to fix each error kind

- **type `str -> object`**: the design wants an object; write a dict spec mapping its sub-properties to columns. A full address string goes to the sub-property meant for a full/one-line address if the design has one; otherwise to `street` only if it really is the street line. Never split text you cannot split.
- **enum**: get the real values: `curl -s "https://data.cityofnewyork.us/resource/<id>.json?\$select=<col>,count(*)%20as%20n&\$group=<col>&\$order=n%20DESC&\$limit=50"`. Write a `$map` from each raw value to the designed enum value it clearly means. Do not force a value into an enum it does not mean.
- **required**: bind the required property if a column carries it. If no column does, leave it null, and record it in the operation's `note` as `required <field>: no source`. That is a finding, not a failure.
- **additionalProperties**: nested keys that are raw column names (from a list spec or wrong keys); rewrite as a dict with the designed keys.
- **type `dict -> number` / `dict -> string`** etc.: the design wants a scalar; bind one column (the correct one).
- **pattern**: check the format the schema wants; bind the right column or `$map` it; if the data simply is not in that format, note it.

## Rules

- Every column you name must exist: check `.columns[].fieldName` from `curl -s "https://data.cityofnewyork.us/api/views/<id>.json"`, or the local cache `data/_views-cache/<id>.json` (`columns` list). Never invent a column, dataset or value.
- Keep `status`, `dataset`, `datasets`, `filters`, `where` and `id` as they are unless they are wrong; if you change one, say why in `note`.
- Use `curl -s -m 20`; pause if you get 429s.
- Validate: `DOMAINS=<d1>,<d2> python3 scripts/verify-bindings.py` must end with no `ERROR` lines (it checks every column you name; with DOMAINS set it writes nothing). Also `python3 -m json.tool <domain>/bindings.json >/dev/null`.
- Report back briefly: per domain, operations changed, errors you expect fixed, and the `required ... no source` findings (data the city does not publish).
