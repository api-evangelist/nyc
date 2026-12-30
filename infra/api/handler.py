"""NYC aggregate API: serve the designed operations from the Parquet mirror.

Routes come from routes.json (scripts/build-api-routes.py). Each request:
  match /<domain><path> -> route; read each source dataset's current.json;
  build one DuckDB query (projection from `fields`, conditions from `filters`
  and `where`, UNION ALL BY NAME across sources); return
  {data, meta, links}. Errors are RFC 9457 problem details.

Env: BUCKET (S3 mirror) or LOCAL_MIRROR (a directory with the same layout).
Free endpoints: / (index), /<domain> (its routes), /sync-log, /healthz, /keys (sign up).
Public traffic arrives through the NYC line (Function URL, payload 2.0), which signs each
request (Line-Consumer, Line-Plan, Line-Identity: HMAC-SHA256 of "t.consumer.plan" with
LINE_IDENTITY_SECRET, within five minutes). Unsigned requests get 403; the line's anonymous
plan (no key) gets only the free endpoints, and 401 with the sign-up link everywhere else.
"""
import base64, hashlib, hmac, json, math, os, re, time, traceback, urllib.parse

import duckdb

import keys

HERE = os.path.dirname(os.path.abspath(__file__))
ROUTES = json.load(open(os.path.join(HERE, "routes.json")))["routes"]
# a literal segment beats a {parameter}: /opportunities/historical must not match
# /opportunities/{opportunityId} (stable sort, so the file order holds otherwise)
ROUTES.sort(key=lambda r: r.get("path", "").count("{"))
for _r in ROUTES:
    _r["rx"] = re.compile(_r["pattern"])
DOMAINS = sorted({r["domain"] for r in ROUTES})
BUCKET = os.environ.get("BUCKET")
LOCAL = os.environ.get("LOCAL_MIRROR")
BASE = os.environ.get("PUBLIC_BASE", "https://api.nyc.apievangelist.com")
# Other public names for parts of this API: host -> the path prefix it stands for. api.cuny/<path>
# is /cuny/<path> (a CloudFront Function adds the prefix), so its links drop it again.
ALIASES = {"api.cuny.apievangelist.com": "/cuny"}
_alias = None   # (base, prefix) for the request being served; set per invocation by handler()


def public_alias(h):
    """The alias the caller used, from the LAST Forwarded element: the one the line appends with the
    Host it received. Earlier elements come from the caller and are ignored. None when not an alias."""
    m = re.findall(r'host="?([^";,\s]+)', (h.get("forwarded") or "").rsplit(",", 1)[-1])
    host = m[-1].lower() if m else ""
    return (f"https://{host}", ALIASES[host]) if host in ALIASES else None


def link(path):
    """A public URL for path: on the alias's own host when the caller used one and path is under it."""
    if _alias and (path == _alias[1] or path.startswith(_alias[1] + "/")):
        return _alias[0] + (path[len(_alias[1]):] or "/")
    return BASE + path
DEFAULT_LIMIT, MAX_LIMIT = 25, 1000
GEOMETRY = {"point", "multipoint", "line", "multiline", "polygon", "multipolygon", "location"}
PAGING = {"limit", "perPage", "per_page", "cursor", "page"}

_con = None
_s3 = None
_meta_cache = {}  # dataset -> (fetched_at, current.json or None)


class Problem(Exception):
    def __init__(self, status, title, detail="", **extra):
        super().__init__(detail)
        self.status, self.title, self.detail, self.extra = status, title, detail, extra


# ---------------------------------------------------------------- storage

def s3():
    global _s3
    if _s3 is None:
        import boto3
        _s3 = boto3.client("s3")
    return _s3


def read_json(key):
    try:
        if LOCAL:
            with open(os.path.join(LOCAL, key)) as f:
                return json.load(f)
        return json.loads(s3().get_object(Bucket=BUCKET, Key=key)["Body"].read())
    except Exception as e:  # missing object or file
        if LOCAL or "NoSuchKey" in repr(e) or "404" in repr(e):
            return None
        raise


def current(ds):
    hit = _meta_cache.get(ds)
    if hit and time.time() - hit[0] < 300:
        return hit[1]
    cur = read_json(f"{ds}/current.json")
    _meta_cache[ds] = (time.time(), cur)
    return cur


def parquet_uri(cur):
    return os.path.join(LOCAL, cur["key"]) if LOCAL else f"s3://{BUCKET}/{cur['key']}"


def con():
    global _con
    if _con is None:
        _con = duckdb.connect()
        _con.execute("SET preserve_insertion_order=true")
        if not LOCAL:
            _con.execute("SET home_directory='/tmp'")
            _con.execute("SET extension_directory='/tmp/duckdb_ext'")
            _con.execute("INSTALL httpfs; LOAD httpfs;")
            sql = "CREATE OR REPLACE SECRET mirror (TYPE s3, REGION ?, KEY_ID ?, SECRET ?, SESSION_TOKEN ?)"
            # parameters are not allowed in CREATE SECRET; quote literally
            vals = [os.environ.get("AWS_REGION", "us-east-1"), os.environ["AWS_ACCESS_KEY_ID"],
                    os.environ["AWS_SECRET_ACCESS_KEY"], os.environ.get("AWS_SESSION_TOKEN", "")]
            for v in vals:
                sql = sql.replace("?", lit(v), 1)
            _con.execute(sql)
    return _con


# ---------------------------------------------------------------- SQL building

def lit(v):
    return "'" + str(v).replace("'", "''") + "'"


def ident(name):
    return '"' + str(name).replace('"', '""') + '"'


def self_constant(v):
    if v is None:
        return "NULL"
    if isinstance(v, bool):
        return "TRUE" if v else "FALSE"
    if isinstance(v, (int, float)):
        return repr(v)
    return lit(v)


class Source:
    """One dataset of a route, with its column types from current.json."""

    def __init__(self, spec, cur):
        self.spec, self.cur = spec, cur
        self.types = {c["field"]: c.get("type") or "text" for c in cur.get("columns", [])}
        self.missing = set()
        self.applied = set()
        self.exact = set()  # params matched byte-for-byte, so Parquet row-group stats can skip data

    def col(self, name):
        """Typed expression for a source column (NULL if the mirror lacks it)."""
        if name not in self.types:
            self.missing.add(name)
            return "NULL"
        c, t = ident(name), self.types[name]
        if t in ("number", "money", "percent"):
            return f"TRY_CAST(NULLIF({c}, '') AS DOUBLE)"
        if t == "checkbox":
            return f"TRY_CAST(NULLIF({c}, '') AS BOOLEAN)"
        return f"NULLIF({c}, '')"

    def raw(self, name):
        if name not in self.types:
            self.missing.add(name)
            return "NULL"
        return ident(name)

    def value(self, spec):
        """Projection for one API field: column, a+b, nested object or column list."""
        if spec is None:
            return "NULL"
        if isinstance(spec, str):
            parts = spec.split("+")
            if len(parts) == 1:
                return self.col(spec)
            return "NULLIF(concat_ws(' ', " + ", ".join(f"NULLIF({self.raw(p)}, '')" for p in parts) + "), '')"
        if isinstance(spec, dict) and "$value" in spec:
            return self_constant(spec["$value"])
        if isinstance(spec, dict) and "$expr" in spec:  # SQL over source columns (our own binding files only)
            for c in re.findall(r"\b[a-z_][a-z0-9_]*\b", spec["$expr"]):
                if c in self.types:
                    self.raw(c)
            return f"({spec['$expr']})"
        if isinstance(spec, dict) and "$slug" in spec:  # an identifier derived from a name: "53rd Street Library" -> "53rd-street-library"
            return f"NULLIF(trim(regexp_replace(lower(CAST({self.value(spec['$slug'])} AS VARCHAR)), '[^a-z0-9]+', '-', 'g'), '-'), '')"
        if isinstance(spec, dict) and "$hash" in spec:  # a stable identifier derived from columns that have none
            return f"substr(md5(CAST({self.value(spec['$hash'])} AS VARCHAR)), 1, 12)"
        if isinstance(spec, dict) and "$column" in spec:
            # {"$column": c, "$map": {exact: v}, "$match": [[regex, v], ...], "$default": v}
            # exact values first, then case-insensitive regexes in order, then $default
            # (absent: the raw value passes through).
            base = self.value(spec["$column"])
            mp = spec.get("$map") or {}
            rules = spec.get("$match") or []
            if not mp and not rules and "$default" not in spec:
                return base
            raw = f"trim(CAST({self.raw(spec['$column'].split('+')[0]) if '+' not in spec['$column'] else base} AS VARCHAR))"
            def txt(v):
                return "NULL" if v is None else lit(str(v).lower() if isinstance(v, bool) else v)
            whens = " ".join(f"WHEN {raw} = {lit(k)} THEN {txt(v)}" for k, v in mp.items())
            whens += " " + " ".join(f"WHEN regexp_matches({raw}, {lit(rx)}, 'i') THEN {txt(v)}" for rx, v in rules)
            dflt = txt(spec["$default"]) if "$default" in spec else f"CAST({base} AS VARCHAR)"
            return f"(CASE WHEN {raw} IS NULL THEN NULL {whens} ELSE {dflt} END)"
        if isinstance(spec, dict) and "$split" in spec:
            # {"$split": col, "$sep": ";", "$map": {raw: value}, "$as": "field" | {field: "$" | regex}}
            sep = spec.get("$sep", ";")
            items = (f"list_filter(list_transform(string_split(CAST({self.raw(spec['$split'])} AS VARCHAR), {lit(sep)}), "
                     f"x -> NULLIF(trim(x), '')), x -> x IS NOT NULL)")
            mp = spec.get("$map")
            if mp:  # a mapped value may be a list: one source label naming several design values
                def many(v):
                    vs = v if isinstance(v, list) else [] if v is None else [v]
                    return "CAST([" + ", ".join(lit(x) for x in vs) + "] AS VARCHAR[])"
                whens = " ".join(f"WHEN {lit(k)} THEN {many(v)}" for k, v in mp.items())
                if "$default" in spec:  # value for an item the map does not name
                    dflt = many(spec["$default"])
                else:
                    dflt = "CAST([] AS VARCHAR[])" if spec.get("$strict") else "[x]"
                items = f"flatten(list_transform({items}, x -> CASE x {whens} ELSE {dflt} END))"
                if not spec.get("$first"):  # keep source order for $first; dedupe lists
                    items = f"list_distinct({items})"
            ws = spec.get("$as")
            if isinstance(ws, str):
                ws = {ws: "$"}
            if ws:
                def part(rx):
                    return "x" if rx == "$" else "NULLIF(regexp_extract(x, " + lit(rx) + ", 1), '')"
                parts = ", ".join(f"{ident(k)} := {part(rx)}" for k, rx in ws.items())
                items = f"list_transform({items}, x -> struct_pack({parts}))"
            if spec.get("$first"):  # a single design value: the first mapped item
                return f"{items}[1]"
            return items
        if isinstance(spec, dict) and "$list" in spec:
            # {"$list": [{field: spec, ...}, ...], "$require": "field"} -> array of objects, one per
            # entry, dropping entries whose $require field is null (an unpivot of wide columns).
            entries = spec["$list"]
            if not entries:
                return "NULL"
            need = spec.get("$require") or next(
                (k for k, v in entries[0].items() if not (isinstance(v, dict) and "$value" in v)), None)
            structs = ", ".join(self.value(e) for e in entries)
            out = f"[{structs}]"
            if need:
                out = f"list_filter({out}, x -> x.{ident(need)} IS NOT NULL)"
            return out
        if isinstance(spec, dict):
            if not spec:
                return "NULL"
            return "struct_pack(" + ", ".join(f"{ident(k)} := {self.value(v)}" for k, v in spec.items()) + ")"
        if isinstance(spec, list):
            if not spec:
                return "NULL"
            return "struct_pack(" + ", ".join(f"{ident(c)} := {self.value(c)}" for c in spec) + ")"
        return "NULL"

    def is_date(self, name):
        return self.types.get(name) in ("calendar_date", "date", "floating_timestamp", "fixed_timestamp")

    def condition(self, param, colspec, value, params):
        """SQL condition for one request filter, or None if it cannot apply."""
        cols = colspec if isinstance(colspec, list) else [colspec]
        cols = [c for c in cols if c]
        if not cols:
            return None
        if param == "q":
            params.extend([f"%{value}%"] * len(cols))
            return "(" + " OR ".join(f"{self.raw(c)} ILIKE ?" for c in cols) + ")"
        if param in ("near", "lat", "lon", "lng") or any(self.types.get(c) in GEOMETRY for c in cols):
            return None  # spatial lookups need the spatial extension (not yet)
        if param == "bbl" and len(cols) == 3:
            d = re.sub(r"\D", "", value)
            if len(d) != 10:
                raise Problem(400, "Bad filter", "bbl must be 10 digits: borough (1), block (5), lot (4).")
            params.extend([int(d[0]), int(d[1:6]), int(d[6:])])
            return " AND ".join(f"TRY_CAST({self.raw(c)} AS BIGINT) = ?" for c in cols)
        conds = []
        for c in cols:
            if (param not in ("from", "since", "start", "startDate", "to", "until", "end", "endDate")
                    and self.is_date(c) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(value))):
                # a day against a timestamp column ("2021-03-01" vs "2021-03-01T00:00:00.000")
                conds.append(f"substr(CAST({self.raw(c)} AS VARCHAR), 1, 10) = ?"); params.append(value)
            elif param in self.exact:
                conds.append(f"{self.raw(c)} = ?"); params.append(str(value))
            elif param in ("from", "since", "start", "startDate"):
                conds.append(f"{self.raw(c)} >= ?"); params.append(value)
            elif param in ("to", "until", "end", "endDate"):
                conds.append(f"{self.raw(c)} <= ?"); params.append(value + ("T23:59:59.999" if len(value) == 10 else ""))
            elif param in ("year", "fiscalYear") and self.is_date(c):
                conds.append(f"substr({self.raw(c)}, 1, 4) = ?"); params.append(value[:4])
            elif param == "month" and self.is_date(c):
                conds.append(f"substr({self.raw(c)}, 1, 7) = ?"); params.append(value[:7])
            elif self.types.get(c) in ("number", "money", "percent"):
                try:
                    num = float(value)
                except ValueError:
                    raise Problem(400, "Bad filter", f"{param} must be a number.")
                conds.append(f"TRY_CAST({self.raw(c)} AS DOUBLE) = ?"); params.append(num)
            else:
                conds.append(f"upper(trim({self.raw(c)})) = upper(trim(?))"); params.append(value)
        return "(" + " OR ".join(conds) + ")"

    def constant(self, v):
        if isinstance(v, bool):
            return "TRUE" if v else "FALSE"
        if isinstance(v, (int, float)):
            return repr(v)
        return lit(v)

    def select(self, field_names, args, params, ignored, applied, keys=(), as_json=False):
        """SELECT for this source. `keys` are SQL expressions (over raw columns) exposed as
        __k0.. for joins. `latest` keeps one row per key before request filters apply."""
        sp = self.spec
        fields = sp.get("fields") or {}
        consts = sp.get("constants") or {}
        # "rows": [{field: spec}, ...] unpivots a wide table: each source row becomes one output
        # row per entry, the entry's fields overriding the base ones (the table is read once and
        # crossed with a counter __i; a varying field is the __i-th of its per-entry values).
        rows = sp.get("rows") or []
        varying = [] if not rows else list(dict.fromkeys(k for r in rows for k in r))
        def field_expr(n):
            if n in consts:
                return self.constant(consts[n])
            if n in varying:
                vals = ", ".join(f"CAST({self.value(r.get(n, fields.get(n)))} AS VARCHAR)" for r in rows)
                return f"([{vals}])[__i]"
            return self.value(fields.get(n))
        def col(n):
            e = field_expr(n)
            return f"CAST(to_json({e}) AS VARCHAR)" if as_json else e
        proj = ", ".join(f"{col(n)} AS {ident(n)}" for n in field_names)
        for i, k in enumerate(keys):
            proj += f", ({k}) AS __k{i}"
        inner = f"SELECT * FROM read_parquet({lit(parquet_uri(self.cur))})"
        if sp.get("where"):
            inner += f" WHERE ({sp['where']})"
        lt = sp.get("latest")
        if lt:
            part = ", ".join(lt["key"]) if isinstance(lt["key"], list) else lt["key"]
            inner += f" QUALIFY row_number() OVER (PARTITION BY {part} ORDER BY {lt['order']} DESC NULLS LAST) = 1"
        if rows:
            inner = f"SELECT * FROM ({inner}) CROSS JOIN range(1, {len(rows) + 1}) AS __r(__i)"
        where, outer, outer_params = [], [], []
        if rows:  # an entry whose measured value is empty is no observation: drop it
            need = sp.get("rowsRequire") or next((k for k in varying if not all(
                isinstance(r.get(k), dict) and "$value" in r[k] for r in rows if k in r)), None)
            if need:
                where.append(f"lower(trim({field_expr(need)})) NOT IN ('', 'n/a', 'na', '-', '*')")
        filters = sp.get("filters") or {}
        for k, v in args.items():
            if k in PAGING:
                continue
            if k not in filters or filters[k] is None:
                ignored.add(k)
                continue
            fs = filters[k]
            if isinstance(fs, dict) and "$any" in fs:
                # match any element of a delimited column (raw SQL), ignoring spaces and case:
                # a DCP project lists every ULURP number it carries in one field
                norm = "upper(regexp_replace(trim(x), '\\s+', '', 'g'))"
                where.append(f"list_contains(list_transform(string_split(CAST(({fs['$any']}) AS VARCHAR), "
                             f"{lit(fs.get('$sep', ','))}), x -> {norm}), upper(regexp_replace(trim(?), '\\s+', '', 'g')))")
                params.append(str(v))
                applied.add(k)
                self.applied.add(k)
                continue
            if isinstance(fs, dict) and "$field" not in fs:
                # a mapped filter ($column/$map...) filters on the field it produces
                if k not in (self.spec.get("fields") or {}):
                    ignored.add(k)
                    continue
                fs = {"$field": k}
            if isinstance(fs, dict) and "$field" in fs:  # filter on an output field (e.g. an unpivoted year)
                f = fs["$field"]
                val = f"trim(CAST({ident(f)} AS VARCHAR), '\" ')"  # plain or JSON text (unions)
                if k in ("from", "fromFiscalYear", "since", "start"):
                    outer.append(f"{val} >= ?")
                elif k in ("to", "toFiscalYear", "until", "end"):
                    outer.append(f"{val} <= ?")
                else:
                    outer.append(f"upper({val}) = upper(trim(?))")
                outer_params.append(str(v))
                applied.add(k)
                self.applied.add(k)
                continue
            cond = self.condition(k, filters[k], v, params)
            if cond is None:
                ignored.add(k)
            else:
                where.append(cond)
                applied.add(k)
                self.applied.add(k)
        sql = f"SELECT {proj} FROM ({inner})"
        if where:
            sql += " WHERE " + " AND ".join(where)
        if outer:
            sql = f"SELECT * FROM ({sql}) WHERE " + " AND ".join(outer)
            params.extend(outer_params)
        return sql

    @property
    def narrowed(self):
        return bool(self.spec.get("where") or self.spec.get("latest") or self.spec.get("rows") or self.applied)


# ---------------------------------------------------------------- handlers

def source_meta(s):
    c = s.cur
    return {"dataset": s.spec["dataset"], "name": c.get("name") or s.spec.get("datasetName"),
            "owner": s.spec.get("owner"), "snapshot": c.get("snapshot"),
            "sourceUpdatedAt": c.get("sourceUpdatedAt"), "lastSynced": c.get("syncedAt"),
            "url": (c.get("source") or {}).get("url") if (c.get("source") or {}).get("kind") == "fruit"
            else f"{s.spec.get('host') or c.get('host') or 'https://data.cityofnewyork.us'}/d/{s.spec['dataset']}"}


def run_route(route, args, path, path_params, query):
    join = route.get("join")
    sources, unsynced = [], []
    for i, sp in enumerate(route["sources"]):
        # a source with no filter for a path parameter cannot answer for that item
        # (in a join only the primary must; the others hang off it)
        if (not join or i == 0) and any(not (sp.get("filters") or {}).get(k) for k in path_params):
            continue
        cur = current(sp["dataset"])
        (sources if cur else unsynced).append(Source(sp, cur) if cur else sp["dataset"])
    if not sources and not unsynced:
        raise Problem(501, "Not supported yet", "No mirrored dataset can filter on " + ", ".join(path_params) + ".")
    if not sources:
        raise Problem(503, "Not yet mirrored",
                      "The data behind this operation has not been mirrored yet. See /sync-log.",
                      datasets=unsynced)

    names = []
    for s in sources:
        for n in list(s.spec.get("fields") or {}) + list(s.spec.get("constants") or {}):
            if n not in names:
                names.append(n)
    if join and sources[0].spec["dataset"] != route["sources"][0]["dataset"]:
        raise Problem(503, "Not yet mirrored", "The primary dataset of this operation has not been mirrored yet.",
                      datasets=[route["sources"][0]["dataset"]])

    item = route["kind"] == "item"
    limit = 1 if item else args.get("limit") or args.get("perPage") or args.get("per_page") or DEFAULT_LIMIT
    try:
        limit = max(1, min(MAX_LIMIT, int(limit)))
    except ValueError:
        raise Problem(400, "Bad limit", f"limit must be an integer from 1 to {MAX_LIMIT}.")
    offset = 0
    if args.get("cursor"):
        try:
            offset = int(base64.urlsafe_b64decode(args["cursor"] + "==").decode())
        except Exception:
            raise Problem(400, "Bad cursor", "Use the links.next value from the previous page.")
    elif args.get("page"):
        try:
            offset = (max(1, int(args["page"])) - 1) * limit
        except ValueError:
            raise Problem(400, "Bad page", "page must be an integer.")

    def build():
        params, ignored, applied = [], set(), set()
        for s in sources:
            s.applied = set()
        if join and len(sources) > 1:
            base = join_sql(route, sources, names, args, params, ignored, applied)
        else:
            parts = [s.select(names, args, params, ignored, applied, as_json=len(sources) > 1) for s in sources]
            base = parts[0] if len(parts) == 1 else " UNION ALL BY NAME ".join(f"({p})" for p in parts)
        if route.get("order"):  # e.g. a building's latest certificate across two datasets
            keys = route["order"] if isinstance(route["order"], list) else [route["order"]]
            by = []
            for k in keys:  # "field" or "field asc|desc"; newest first by default
                f, _, d = k.partition(" ")
                by.append(f"{ident(f)} {'ASC' if d.lower() == 'asc' else 'DESC'} NULLS LAST")
            base = f"SELECT * FROM ({base}) ORDER BY {', '.join(by)}"
        return base, params, ignored, applied

    # A path-keyed lookup first matches its key exactly (Parquet min/max stats then skip most of
    # the file); only if that finds nothing does it retry case- and space-insensitively.
    for s in sources:
        s.exact = set(path_params)
    base, params, ignored, applied = build()
    # an item route bound to one record by a fixed source where (CUNY: /colleges/<slug>) needs no request filter
    if (item or path_params) and not applied and not (item and not path_params and all(x.spec.get("where") for x in sources)):
        raise Problem(501, "Not supported yet",
                      ("This lookup needs a filter the mirror cannot apply yet: " + ", ".join(sorted(ignored) or path_params) + "."
                       if ignored or path_params else
                       "This lookup needs one of these query parameters: "
                       + ", ".join(p for p in route.get("params") or [] if p not in PAGING) + "."))

    c = con().cursor()
    t0 = time.time()
    rows = c.execute(f"SELECT * FROM ({base}) LIMIT {limit + (0 if item else 1)} OFFSET {offset}", params).fetchall()
    # the loose (case- and space-insensitive) retry cannot use row-group stats, so it reads
    # every row: only on small mirrors (a miss on 155M parking rows would time out)
    if path_params and not rows and all((s.cur.get("rows") or 0) < 5_000_000 for s in sources):
        for s in sources:
            s.exact = set()
        base, params, ignored, applied = build()
        rows = c.execute(f"SELECT * FROM ({base}) LIMIT {limit + (0 if item else 1)} OFFSET {offset}", params).fetchall()
    cols = [d[0] for d in c.description]
    if len(sources) > 1 and not join:  # union: fields arrive as JSON text
        rows = [tuple(json.loads(x) if isinstance(x, str) else x for x in r) for r in rows]
    data = [conform(clean(dict(zip(cols, r))), route.get("shape")) for r in rows]

    meta = {"operationId": route["operationId"], "sources": [source_meta(s) for s in sources]}
    if route["status"] == "partial":
        meta["partial"] = route["note"] or "Some fields of this operation have no public source."
    if unsynced:
        meta["notYetMirrored"] = unsynced
    # in a join one source applying a filter narrows every row; in a union each member must
    ign = ignored - applied if join else ignored
    if ign:
        meta["ignoredParameters"] = sorted(ign)
    links = {"self": link(path) + qs(query)}

    if item:
        if not data:
            raise Problem(404, "Not found", f"No record matches {path}.")
        meta["ms"] = int((time.time() - t0) * 1000)
        return {"data": data[0], "meta": meta, "links": links}

    more = len(data) > limit
    data = data[:limit]
    primary = sources[0]
    if join and len(sources) > 1 and not primary.narrowed and not any(s.applied for s in sources[1:]):
        total = primary.cur.get("rows")  # left joins keep every primary row: the synced count is exact
    elif not (join and len(sources) > 1) and not any(s.narrowed for s in sources):
        total = sum(s.cur.get("rows") or 0 for s in sources)  # nothing narrows: synced counts are exact
    else:
        total = c.execute(f"SELECT count(*) FROM ({base})", params).fetchone()[0]
    meta.update({"total": total, "limit": limit, "offset": offset, "ms": int((time.time() - t0) * 1000)})
    if more:
        nxt = dict(query)
        nxt.pop("page", None)
        nxt["cursor"] = base64.urlsafe_b64encode(str(offset + limit).encode()).decode().rstrip("=")
        links["next"] = link(path) + qs(nxt)
    return {"data": data, "meta": meta, "links": links}


def join_sql(route, sources, names, args, params, ignored, applied):
    """Primary source LEFT JOIN each other source on route["join"][dataset] key pairs.
    Each field comes from the first source (primary first) that maps it. A request
    filter that lands on a joined source makes that join INNER."""
    by_ds = {j["dataset"]: j for j in route["join"]}
    owner = {}
    for n in names:
        for s in sources:
            if (s.spec.get("fields") or {}).get(n) is not None or n in (s.spec.get("constants") or {}):
                owner[n] = s
                break
    sel, frm = [], ""
    for i, s in enumerate(sources):
        alias = f"s{i}"
        mine = [n for n in names if owner.get(n) is s]
        if i == 0:
            keys = [k[0] for j in route["join"] for k in j["on"]]
            sql = s.select(mine, args, params, ignored, applied, keys)
            frm = f"({sql}) s0"
        else:
            j = by_ds.get(s.spec["dataset"])
            if not j:
                continue
            first = sum(len(x["on"]) for x in route["join"][:route["join"].index(j)])
            sql = s.select(mine, args, params, ignored, applied, [k[1] for k in j["on"]])
            ks = ", ".join(f"__k{n}" for n in range(len(j["on"])))
            if j.get("many"):  # one-to-many: collect this source's fields into arrays per key
                aggs = ", ".join(f"list(DISTINCT {ident(n)}) AS {ident(n)}" for n in mine)
                sql = f"SELECT {ks}{', ' + aggs if aggs else ''} FROM ({sql}) GROUP BY {ks}"
            else:
                sql = f"SELECT * FROM ({sql}) QUALIFY row_number() OVER (PARTITION BY {ks}) = 1"
            on = " AND ".join(f"s0.__k{first + n} = {alias}.__k{n}" for n in range(len(j["on"])))
            frm += f" {'INNER' if s.applied else 'LEFT'} JOIN ({sql}) {alias} ON {on}"
        sel += [f"{alias}.{ident(n)}" for n in mine]
    cols = ", ".join(sel_for(n, sel) for n in names)
    return f"SELECT {cols} FROM {frm}"


def sel_for(name, sel):
    for x in sel:
        if x.endswith("." + ident(name)):
            return x
    return f"NULL AS {ident(name)}"


# ---------------------------------------------------------------- conform to the designed schema

BOROUGHS = {"1": "Manhattan", "MN": "Manhattan", "MANHATTAN": "Manhattan", "NEW YORK": "Manhattan",
            "2": "Bronx", "BX": "Bronx", "BRONX": "Bronx", "THE BRONX": "Bronx",
            "3": "Brooklyn", "BK": "Brooklyn", "BKLYN": "Brooklyn", "BROOKLYN": "Brooklyn", "KINGS": "Brooklyn",
            "4": "Queens", "QN": "Queens", "QUEENS": "Queens",
            "5": "Staten Island", "SI": "Staten Island", "STATEN ISLAND": "Staten Island", "STATEN IS": "Staten Island",
            "RICHMOND": "Staten Island", "RICHMOND / STATEN ISLAND": "Staten Island"}
POINT_WKT = re.compile(r"POINT\s*\(\s*(-?[\d.]+)\s+(-?[\d.]+)\s*\)", re.I)
LOC_TEXT = re.compile(r"\((-?\d+\.\d+),\s*(-?\d+\.\d+)\)")


_WKT = re.compile(r"^\s*(MULTIPOLYGON|POLYGON|MULTILINESTRING|LINESTRING|MULTIPOINT|POINT)\s*(\(.*\))\s*$", re.I | re.S)
_GEO_TYPES = {"POINT": "Point", "MULTIPOINT": "MultiPoint", "LINESTRING": "LineString",
              "MULTILINESTRING": "MultiLineString", "POLYGON": "Polygon", "MULTIPOLYGON": "MultiPolygon"}


def wkt_to_geojson(text):
    """WKT (as Socrata exports geometry) -> GeoJSON geometry; None if it is not WKT."""
    m = _WKT.match(text)
    if not m:
        return None
    body = m.group(2)
    # turn "x y, x y" coordinate runs into JSON arrays, keeping the nesting parentheses
    js = re.sub(r"(-?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?)\s+(-?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?)", r"[\1,\2]", body)
    js = js.replace("(", "[").replace(")", "]")
    try:
        coords = json.loads(js)
    except ValueError:
        return None
    kind = m.group(1).upper()
    if kind == "POINT":
        coords = coords[0]
    elif kind == "MULTIPOINT":
        coords = [c[0] if c and isinstance(c[0], list) else c for c in coords]  # "((1 2), (3 4))" form
    return {"type": _GEO_TYPES[kind], "coordinates": coords}


def _norm(k):
    return re.sub(r"[^a-z0-9]", "", str(k).lower())


def expand(rec):
    """{'a.b': 1} -> {'a': {'b': 1}}"""
    out = {}
    for k, v in rec.items():
        if isinstance(k, str) and "." in k:
            node = out
            parts = k.split(".")
            for part in parts[:-1]:
                if not isinstance(node.get(part), dict):
                    node[part] = {} if node.get(part) is None else {"value": node[part]}
                node = node[part]
            node[parts[-1]] = v
        else:
            if isinstance(out.get(k), dict) and isinstance(v, dict):
                out[k].update(v)
            elif k not in out or v is not None:
                out[k] = v
    return out


SUPPRESSED = re.compile(r"\*+|-+|n/?a|s|suppressed|redacted", re.I)
DIGIT_WIDTH = re.compile(r"\^\[0-9\]\{(\d+)\}")
NUMERIC = re.compile(r"[-+]?\d*\.?\d+(?:[eE][-+]?\d+)?")


def number(sv):
    """'16.97%', '$1,200', '* 140,000.00' -> float; None unless the whole text is one number
    with only currency, percent, thousands separators or a footnote star around it."""
    t = re.sub(r"(°\s*[FC]|\bin\.?|\binches)$", "", str(sv).strip(), flags=re.I)  # a trailing unit
    t = re.sub(r"[\s,$%*]", "", t)
    if not NUMERIC.fullmatch(t):
        return None
    return float(t)


MOJIBAKE = re.compile("[Â-ô][\u0080-¿]+")


def _unmojibake(m):
    try:
        return m.group(0).encode("latin-1").decode("utf-8")
    except UnicodeError:
        return m.group(0)


def demojibake(s):
    """Repair UTF-8 text the source decoded as Latin-1 ('â\\x80\\x99' -> '’'; 658,661 of
    311's resolution descriptions arrive that way). Only byte runs that decode as valid
    UTF-8 change; correct text never contains a lead byte followed by C1 controls."""
    return MOJIBAKE.sub(_unmojibake, s) if "\u0080" <= max(s, default="") else s


def conform(v, sh):
    """Coerce a value toward its compiled shape ({t, e, p, i}). Never invents data:
    unknown keys are kept, unparseable values are left as they are."""
    if isinstance(v, str):
        v = demojibake(v)
    if v is None:
        return v
    if not sh:  # unshaped nested values still get the text repair
        if isinstance(v, dict):
            return {k: conform(x, None) for k, x in v.items()}
        if isinstance(v, list):
            return [conform(x, None) for x in v]
        return v
    types = sh.get("t") or []
    if isinstance(v, dict):
        v = expand(v)
        props = sh.get("p")
        if props:
            idx = {_norm(k): k for k in props}
            out = {}
            for k, x in v.items():
                if x is None or x == [] or x == {}:
                    continue
                key = k if k in props else idx.get(_norm(k), k)
                if key not in props and sh.get("c"):
                    continue  # the design closes this object: an undeclared key is not part of the contract
                x = conform(x, props.get(key) or sh.get("a"))
                if x is None or x == {} or x == []:
                    continue
                if key in out and isinstance(out[key], dict) and isinstance(x, dict):
                    out[key].update(x)
                else:
                    out[key] = x
            return out
        ap = sh.get("a")
        out = {k: conform(x, ap) if ap else x for k, x in v.items()}
        return {k: x for k, x in out.items() if x is not None}
    if isinstance(v, list):
        it = sh.get("i")
        if "array" in types or not types:
            return [y for y in (conform(x, it) for x in v) if y is not None]
        return v
    # scalars
    if "object" in types and "string" not in types:
        props = sh.get("p") or {}
        if isinstance(v, str) and "type" in props and "coordinates" in props:
            g = wkt_to_geojson(v)
            if g:
                return g
        if isinstance(v, str) and "latitude" in props and "longitude" in props:
            m = POINT_WKT.search(v)
            if m:
                return {"longitude": float(m.group(1)), "latitude": float(m.group(2))}
            m = LOC_TEXT.search(v)
            if m:
                return {"latitude": float(m.group(1)), "longitude": float(m.group(2))}
        return v
    if "array" in types and isinstance(v, str) and "string" not in types:
        parts = [x.strip() for x in re.split(r";|\|", v) if x.strip()]
        return [conform(x, sh.get("i")) for x in parts] if parts else None
    enum = sh.get("e")
    if enum:
        if v in enum:
            return v
        sv = str(v).strip()
        for e in enum:
            if isinstance(e, str) and e.lower() == sv.lower():
                return e
        if "Manhattan" in enum and sv.upper().split(".")[0] in BOROUGHS:
            return BOROUGHS[sv.upper().split(".")[0]]
        n = number(sv)
        if n is not None:
            for e in enum:
                if not isinstance(e, (bool, str)) and e == n:
                    return e
        return v
    if "string" in types and isinstance(v, (int, float)) and not isinstance(v, bool):
        return str(int(v)) if isinstance(v, float) and v.is_integer() else str(v)
    if isinstance(v, str):
        sv = v.strip()
        if sv == "":
            return None
        pad = DIGIT_WIDTH.match(sh.get("x") or "")
        if pad and sv.isdigit() and len(sv) < int(pad.group(1)):
            return sv.zfill(int(pad.group(1)))  # a zip read as a number lost its leading zero
        if "string" in types and re.fullmatch(r"\d{5,}\.0+", sv):  # ids exported as floats: "2023350016.0"
            return sv.split(".")[0]
        if ("integer" in types or "number" in types) and "string" not in types:
            if SUPPRESSED.fullmatch(sv) and "null" in types:
                return None  # a suppression mark ("*", "-", "N/A") is a withheld value, not a number
            n = number(sv)
            if n is None:
                return v
            if "integer" in types and float(n).is_integer():
                return int(n)
            return n if "number" in types else v
        if "boolean" in types and "string" not in types:
            b = {"y": True, "yes": True, "true": True, "1": True, "t": True,
                 "n": False, "no": False, "false": False, "0": False, "f": False}.get(sv.lower())
            return v if b is None else b
    if "boolean" in types and isinstance(v, (int, float)) and "number" not in types and "integer" not in types:
        return bool(v)
    if "integer" in types and isinstance(v, float) and v.is_integer():
        return int(v)
    return v


def clean(v):
    if isinstance(v, dict):
        return {k: clean(x) for k, x in v.items()}
    if isinstance(v, list):
        return [clean(x) for x in v]
    if isinstance(v, float) and v.is_integer() and abs(v) < 2 ** 53:
        return int(v)
    if v == "(null)":  # NYPD publishes missing values as the literal text "(null)"
        return None
    return v


def qs(args):
    return ("?" + urllib.parse.urlencode(args)) if args else ""


def index():
    by = {}
    for r in ROUTES:
        by.setdefault(r["domain"], []).append(r)
    return {"data": [{"domain": d, "operations": len(by[d]), "href": f"{BASE}/{d}"} for d in DOMAINS],
            "meta": {"domains": len(DOMAINS), "operations": len(ROUTES),
                     "docs": "https://nyc.apievangelist.com/api/", "syncLog": f"{BASE}/sync-log",
                     "datasets": f"{BASE}/datasets"},
            "links": {"self": BASE + "/"}}


def domain_index(d):
    rs = [r for r in ROUTES if r["domain"] == d]
    return {"data": [{"operationId": r["operationId"], "method": "GET", "path": f"/{d}{r['path']}",
                      "kind": r["kind"], "status": r["status"],
                      "filters": sorted({k for s in r["sources"] for k, v in (s.get("filters") or {}).items() if v}),
                      "datasets": [s["dataset"] for s in r["sources"]]} for r in rs],
            "meta": {"domain": d, "operations": len(rs), "site": f"https://nyc.apievangelist.com/{d}/"},
            "links": {"self": link(f"/{d}"), "up": BASE + "/"}}


def sync_log(args):
    latest = read_json("_log/latest.json") or {}
    history = (read_json("_log/history.json") or {}).get("runs", [])
    if args.get("dataset"):
        ds = args["dataset"]
        return {"data": current(ds), "meta": {"dataset": ds}, "links": {"self": f"{BASE}/sync-log?dataset={ds}"}}
    summary = {k: latest.get(k) for k in ("runId", "startedAt", "finishedAt", "seconds", "datasets",
                                          "status", "rows", "bytes", "problems")}
    return {"data": {"latest": summary, "history": history},
            "meta": {"runs": len(history), "schedule": "weekly, Sunday 06:00 UTC"},
            "links": {"self": f"{BASE}/sync-log"}}


# ---------------------------------------------------------------- /datasets (the data first)
# Every mirrored dataset, raw: all of NYC Open Data, plus the low-hanging fruit
# tables agencies publish outside it (fruit.<domain>.<slug>). Rows come back as stored.

_DS = None
LARGE_ROWS = 10_000_000    # above this, only the sorted column filters (see dataset_rows)
LARGE_OFFSET = 1_000_000


def ds_index():
    global _DS
    if _DS is None:
        p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "datasets.json")
        _DS = json.load(open(p))["datasets"] if os.path.exists(p) else []
    return _DS


DS_TYPES = {"number": {"type": ["number", "null"]}, "money": {"type": ["number", "null"]},
            "percent": {"type": ["number", "null"]}, "checkbox": {"type": ["boolean", "null"]},
            "calendar_date": {"type": ["string", "null"], "format": "date-time"},
            "point": {"type": ["object", "null"], "description": "GeoJSON"},
            "multipolygon": {"type": ["object", "null"], "description": "GeoJSON"},
            "multipoint": {"type": ["object", "null"], "description": "GeoJSON"},
            "multiline": {"type": ["object", "null"], "description": "GeoJSON"},
            "line": {"type": ["object", "null"], "description": "GeoJSON"},
            "polygon": {"type": ["object", "null"], "description": "GeoJSON"}}


def ds_find(did):
    d = next((x for x in ds_index() if x["id"] == did), None)
    if not d:
        raise Problem(404, "No such dataset", f"{did} is not in the mirror. See {BASE}/datasets.")
    return d


def ds_current(did):
    d = ds_find(did)
    cur = current(did)
    if not cur:
        raise Problem(503, "Not mirrored yet", f"{did} is listed but its first sync has not finished. See {BASE}/sync-log?dataset={did}.",
                      dataset=did)
    return d, cur


def ds_value(v, t):
    if v is None or v == "":
        return None
    if t in ("number", "money", "percent"):
        n = number(v)
        return n if n is not None else v
    if t == "checkbox":
        return str(v).lower() in ("true", "1", "y", "yes")
    if t in ("point", "multipolygon", "multipoint", "multiline", "line", "polygon"):
        g = wkt_to_geojson(v) if isinstance(v, str) and not v.startswith("{") else None
        if g is None and isinstance(v, str) and v.startswith("{"):
            try:
                g = json.loads(v)
            except ValueError:
                g = None
        return g if g is not None else v
    return v


def datasets_list(args):
    rows = ds_index()
    kind, q, dom = args.get("kind"), (args.get("q") or "").lower(), args.get("domain")
    if kind:
        rows = [d for d in rows if d["kind"] == kind]
    if dom:
        rows = [d for d in rows if dom in d["domains"]]
    if q:
        rows = [d for d in rows if q in (d["name"] or "").lower() or q in (d.get("agency") or "").lower() or q == d["id"]]
    limit = min(max(int(args.get("limit") or 100), 1), 1000)
    off = max(int(args.get("offset") or 0), 0)
    page = rows[off:off + limit]
    data = [dict(d, href=f"{BASE}/datasets/{d['id']}", schema=f"{BASE}/datasets/{d['id']}/schema") for d in page]
    nxt = {**args, "offset": off + limit, "limit": limit}
    return {"data": data,
            "meta": {"total": len(rows), "offset": off, "limit": limit,
                     "opendata": sum(1 for d in ds_index() if d["kind"] == "opendata"),
                     "fruit": sum(1 for d in ds_index() if d["kind"] == "fruit"),
                     "note": "Every NYC Open Data dataset, and every table an agency publishes outside "
                             "Open Data with more than 10 rows (kind fruit), mirrored weekly."},
            "links": {"self": f"{BASE}/datasets{qs(args)}",
                      **({"next": f"{BASE}/datasets{qs(nxt)}"} if off + limit < len(rows) else {})}}


def dataset_schema(did):
    d, cur = ds_current(did)
    props = {}
    for c in cur.get("columns", []):
        sch = dict(DS_TYPES.get(c.get("type"), {"type": ["string", "null"]}))
        if c.get("label"):
            sch["title"] = str(c["label"])
        sch["x-source-type"] = c.get("type")
        props[c["field"]] = sch
    return {"$schema": "https://json-schema.org/draft/2020-12/schema", "$id": f"{BASE}/datasets/{did}/schema",
            "title": cur.get("name") or d.get("name"), "type": "object", "properties": props,
            "x-dataset": {"id": did, "kind": d["kind"], "source": d.get("source"), "rows": cur.get("rows"),
                          "snapshot": cur.get("snapshot"), "syncedAt": cur.get("syncedAt"),
                          **({"sheet": cur["source"].get("sheet")} if isinstance(cur.get("source"), dict) else {})}}


SHAPES = GEOMETRY - {"location"}  # WKT geometry columns ("location" is Socrata's legacy text)
NEAR_MAX_M, NEAR_DEFAULT_M = 2000, 250
_spatial = False


def spatial():
    """DuckDB spatial, loaded on the first bbox/near query in a container."""
    global _spatial
    if not _spatial:
        con().execute("INSTALL spatial; LOAD spatial;")
        _spatial = True


def _nums(s, n, what):
    try:
        v = [float(x) for x in str(s).split(",")]
    except ValueError:
        v = []
    if len(v) != n:
        raise Problem(400, "Bad " + what.split()[0], what)
    return v


def spatial_lat_band(args):
    """The latitude range a bbox/near query can touch (degrees)."""
    bands = []
    if "bbox" in args:
        x1, y1, x2, y2 = _nums(args["bbox"], 4, "bbox must be minLon,minLat,maxLon,maxLat (WGS84 degrees).")
        bands.append((y1, y2))
    if "near" in args:
        la, lo = _nums(args["near"], 2, "near must be lat,lon (WGS84 degrees).")
        dy = float(args.get("radius") or NEAR_DEFAULT_M) / 111_320
        bands.append((la - dy, la + dy))
    return max(b[0] for b in bands), min(b[1] for b in bands)


def spatial_where(cols, args):
    """bbox=minLon,minLat,maxLon,maxLat and near=lat,lon[&radius=m] on the dataset's geometry
    (its first WKT column) or its latitude/longitude columns. Returns (where, distance_sql)."""
    if "bbox" not in args and "near" not in args:
        return None, None
    g = next((c for c, t in cols.items() if t in SHAPES), None)
    if g:
        geom = f"TRY(ST_GeomFromText({ident(g)}))"
    else:
        lat = next((c for c in cols if c.lower() in ("latitude", "lat")), None)
        lon = next((c for c in cols if c.lower() in ("longitude", "lon", "lng", "long")), None)
        if not (lat and lon):
            raise Problem(400, "Not spatial", "This dataset has no geometry or latitude/longitude columns, so bbox and near do not apply.")
        geom = f"ST_Point(TRY_CAST({ident(lon)} AS DOUBLE), TRY_CAST({ident(lat)} AS DOUBLE))"
    spatial()
    parts, dist = [], None
    if "bbox" in args:
        x1, y1, x2, y2 = _nums(args["bbox"], 4, "bbox must be minLon,minLat,maxLon,maxLat (WGS84 degrees).")
        if not (x1 < x2 and y1 < y2):
            raise Problem(400, "Bad bbox", "bbox must be minLon,minLat,maxLon,maxLat with min below max.")
        parts.append(f"ST_Intersects({geom}, ST_MakeEnvelope({x1}, {y1}, {x2}, {y2}))")
    if "near" in args:
        la, lo = _nums(args["near"], 2, "near must be lat,lon (WGS84 degrees), e.g. near=40.7128,-74.0060.")
        r = float(args.get("radius") or NEAR_DEFAULT_M)
        if not 0 < r <= NEAR_MAX_M:
            raise Problem(400, "Bad radius", f"radius is in meters, up to {NEAR_MAX_M}.")
        # a degree box around the point first (cheap), then the exact distance in
        # New York State Plane (EPSG:2263, feet), accurate across the five boroughs
        dy, dx = r / 111_320, r / (111_320 * math.cos(math.radians(la)))
        pt = f"ST_Transform(ST_Point({lo}, {la}), 'EPSG:4326', 'EPSG:2263', always_xy := true)"
        dist = f"ST_Distance(ST_Transform({geom}, 'EPSG:4326', 'EPSG:2263', always_xy := true), {pt}) * 0.3048"
        parts.append(f"ST_Intersects({geom}, ST_MakeEnvelope({lo - dx}, {la - dy}, {lo + dx}, {la + dy}))")
        parts.append(f"{dist} <= {r}")
    return " AND ".join(parts), dist


_DATEISH = re.compile(r"^\d{4}(-\d{2}(-\d{2}([T ]\d{2}(:\d{2}(:\d{2})?)?)?)?)?$")
DATE_TYPES = ("calendar_date", "floating_timestamp", "date")


def filter_sql(k, v, typ, sorted_col):
    """field=value is an exact match, except on a date column (or the sorted column of a file
    sorted by a timestamp): a date prefix (2016, 2016-03, 2016-03-05, 2016-03-05T08) matches
    everything inside it, and a..b is a range, both ends inclusive at their precision. Values are
    ISO text, so a prefix is a string range the sorted file's row-group statistics can skip on."""
    datey = typ in DATE_TYPES or (sorted_col and re.search(r"date|time|generated", k))
    if datey and ".." in v:
        a, b = v.split("..", 1)
        if not ((not a or _DATEISH.match(a)) and (not b or _DATEISH.match(b))):
            raise Problem(400, "Bad range", f"{k}=from..to takes ISO dates, e.g. 2016-03-01..2016-03-07.")
        parts = ([f"{ident(k)} >= {lit(a)}"] if a else []) + ([f"{ident(k)} < {lit(b + '~')}"] if b else [])
        return "(" + " AND ".join(parts or ["TRUE"]) + ")"
    if datey and _DATEISH.match(v) and len(v) < 19:
        return f"({ident(k)} >= {lit(v)} AND {ident(k)} < {lit(v + '~')})"
    return f"{ident(k)} = {lit(v)}"


def dataset_rows(did, args):
    d, cur = ds_current(did)
    cols = {c["field"]: c.get("type") for c in cur.get("columns", [])}
    limit = min(max(int(args.get("limit") or 100), 1), 1000)
    off = max(int(args.get("offset") or 0), 0)
    fields = [f for f in (args.get("fields") or "").split(",") if f]
    bad = [f for f in fields if f not in cols]
    order = args.get("order")
    desc = bool(order and order.startswith("-"))
    order = order.lstrip("-") if order else None
    filters = {k: v for k, v in args.items() if k not in ("limit", "offset", "fields", "order", "bbox", "near", "radius")}
    bad += [k for k in filters if k not in cols] + ([order] if order and order not in cols else [])
    if bad:
        raise Problem(400, "Unknown field", f"{', '.join(bad)} not in {did}. Fields: {', '.join(cols)}.",
                      fields=list(cols))
    # Query guard: a filter or sort on a column the file is not sorted by scans every row group;
    # past LARGE rows that does not finish inside the function's time limit (parking violations,
    # 155M rows unsorted, timed out at 30 s). Paging with no filter works at any size.
    big = (cur.get("rows") or 0) > LARGE_ROWS
    if big:
        key = cur.get("sortedBy")
        slow = [k for k in filters if k != key] if not (key and key in filters) else []
        if order and order != key:
            slow.append(f"order={order}")
        geo = cur.get("geo") or {}
        if not (geo.get("snapshot") == cur.get("snapshot") and geo.get("key")):
            slow += [p for p in ("bbox", "near") if p in args]
        if slow or off > LARGE_OFFSET:
            hint = (f" Filter on {key} (the column it is sorted by) and the other filters apply within that." if key
                    else " It has no sorted column yet, so read it by paging without filters, or use the source portal.")
            raise Problem(400, "Too large to filter",
                          f"{did} has {cur['rows']:,} rows. " + (f"Offsets past {LARGE_OFFSET:,} are not served." if off > LARGE_OFFSET and not slow
                          else f"Filtering or sorting on {', '.join(slow)} would scan all of them.") + hint,
                          rows=cur["rows"], sortedBy=key, source=d.get("source"))
    where = " AND ".join(filter_sql(k, v, cols.get(k), k == cur.get("sortedBy")) for k, v in filters.items())
    sw, dist = spatial_where(cols, args)
    src_cur = cur
    if sw:
        where = f"{where} AND {sw}" if where else sw
        geo = cur.get("geo") or {}
        if big and geo.get("snapshot") == cur.get("snapshot") and geo.get("key"):
            # the latitude-ordered copy: a text range on the latitude column (all "40.") lets
            # the row-group statistics skip everything outside the band
            src_cur = {"key": geo["key"]}
            la0, la1 = spatial_lat_band(args)
            where += f" AND {ident(geo['lat'])} BETWEEN {lit(f'{la0:.6f}')} AND {lit(f'{la1:.6f}')}"
    sel = ", ".join(ident(f) for f in fields) if fields else "*"
    if dist:
        sel += f", round({dist}, 1) AS distance_m"
    sql = f"SELECT {sel} FROM read_parquet({lit(parquet_uri(src_cur))})" + (f" WHERE {where}" if where else "")
    if order:
        sql += f" ORDER BY {ident(order)} {'DESC' if desc else 'ASC'} NULLS LAST"
    elif dist:
        sql += " ORDER BY distance_m"
    total = con().execute(f"SELECT count(*) FROM read_parquet({lit(parquet_uri(src_cur))})" + (f" WHERE {where}" if where else "")).fetchone()[0] \
        if where else cur.get("rows")
    res = con().execute(sql + f" LIMIT {limit} OFFSET {off}")
    names = [x[0] for x in res.description]
    data = [{n: ds_value(v, cols.get(n)) for n, v in zip(names, row)} for row in res.fetchall()]
    nxt = {**args, "offset": off + limit, "limit": limit}
    return {"data": data,
            "meta": {"dataset": did, "kind": d["kind"], "total": total, "offset": off, "limit": limit,
                     "snapshot": cur.get("snapshot"), "syncedAt": cur.get("syncedAt"), "source": d.get("source")},
            "links": {"self": f"{BASE}/datasets/{did}{qs(args)}", "schema": f"{BASE}/datasets/{did}/schema",
                      **({"next": f"{BASE}/datasets/{did}{qs(nxt)}"} if total and off + limit < total else {})}}


def route(method, path, args):
    path = "/" + path.strip("/") if path.strip("/") else "/"
    if method not in ("GET", "HEAD"):
        raise Problem(405, "Method not allowed", "This API is read-only.")
    if path == "/":
        return index()
    if path == "/sync-log":
        return sync_log(args)
    if path == "/datasets":
        return datasets_list(args)
    m = re.fullmatch(r"/datasets/([^/]+)(/schema)?", path)
    if m:
        did = urllib.parse.unquote(m[1])
        return dataset_schema(did) if m[2] else dataset_rows(did, args)
    if path.strip("/") in DOMAINS:
        return domain_index(path.strip("/"))
    for r in ROUTES:
        m = r["rx"].match(path)
        if m:
            a = dict(args)
            a.update({k: urllib.parse.unquote(v) for k, v in m.groupdict().items()})
            return run_route(r, a, path, list(m.groupdict()), args)
    raise Problem(404, "Not found", f"No operation at {path}. See {BASE}/ for the index.")


def respond(status, body, ctype="application/json"):
    return {"statusCode": status,
            "headers": {"content-type": ctype,  # CORS is the line's (line.yaml cors)
                        "cache-control": "public, max-age=300" if status == 200 else "no-store"},
            "body": json.dumps(body, default=str, separators=(",", ":"))}


def _trim(v):
    if isinstance(v, str) and len(v) > 300:
        return v[:300] + "…"
    if isinstance(v, dict):
        return {k: _trim(x) for k, x in v.items()}
    if isinstance(v, list):
        return [_trim(x) for x in v[:5]]
    return v


def sweep(items):
    """Direct-invoke only (never reachable from the Function URL): run [path, query] pairs and
    return trimmed responses, for the contract test."""
    out = []
    for path, query in items:
        t0 = time.time()
        r = handler({"rawPath": path, "queryStringParameters": query})
        body = json.loads(r["body"])
        out.append({"path": path, "query": query, "status": r["statusCode"], "body": _trim(body),
                    "ms": int((time.time() - t0) * 1000)})
    return out


def line_signed(h, now=None):
    """The consumer and plan the line vouches for, or None (line-spec auth identity)."""
    secret = os.environ.get("LINE_IDENTITY_SECRET", "")
    m = re.fullmatch(r"t=(\d+),v1=([0-9a-f]{64})", h.get("line-identity", ""))
    consumer, plan = h.get("line-consumer", ""), h.get("line-plan", "")
    if not secret or not m or not consumer or abs((now or time.time()) - int(m[1])) > 300:
        return None
    want = hmac.new(secret.encode(), f"{m[1]}.{consumer}.{plan}".encode(), hashlib.sha256).hexdigest()
    return (consumer, plan) if hmac.compare_digest(want, m[2]) else None


def problem(status, title, detail, path, **extra):
    return respond(status, {"type": "about:blank", "title": title, "status": status, "detail": detail,
                            "instance": path, **extra}, "application/problem+json")


def public_path(path):
    p = "/" + path.strip("/") if path.strip("/") else "/"
    return p in ("/", "/healthz", "/sync-log", "/datasets") or p in keys.PATHS or p.strip("/") in DOMAINS \
        or bool(re.fullmatch(r"/datasets/[^/]+/schema", p))


def handler(event, context=None):
    global _alias
    _alias = None
    if "requestContext" in event and "http" in event.get("requestContext", {}):
        # the Function URL: only the line may call it
        h = {k.lower(): v for k, v in (event.get("headers") or {}).items()}
        path = event.get("rawPath") or "/"
        who = line_signed(h)
        if not who:
            return problem(403, "Forbidden", "This function answers only the NYC API line.", path)
        _alias = public_alias(h)
        if path == "/healthz":
            return respond(200, {"status": "ok"})
        method = event["requestContext"]["http"].get("method", "GET").upper()
        args = {k: v for k, v in (event.get("queryStringParameters") or {}).items() if v not in (None, "")}
        if path in keys.PATHS:
            if event.get("cookies"):
                h["cookie"] = "; ".join(event["cookies"])
            out = keys.serve(method, path, args, h)
            if out:
                return out
        if who[1] == "anonymous" and not public_path(path):
            return problem(401, "API key required",
                           f"Send your key as x-api-key. Get a free one (1,000 calls a day) at {BASE}/keys.",
                           path, signup=f"{BASE}/keys")
        return serve(event)
    return serve(event)


def serve(event):
    if "sweep" in event and "rawPath" not in event and "requestContext" not in event:
        items = event["sweep"]
        if items == "lists":  # every list route without path parameters, chunk `part` of `of`
            lists = [r for r in ROUTES if r["kind"] == "list" and "{" not in r["path"]]
            items = [[f"/{r['domain']}{r['path']}", {"limit": "3"}] for r in lists][event["part"]::event["of"]]
        return sweep(items)
    method = (event.get("requestContext", {}).get("http", {}).get("method") or event.get("httpMethod") or "GET").upper()
    path = event.get("rawPath") or event.get("path") or "/"
    args = {k: v for k, v in (event.get("queryStringParameters") or {}).items() if v not in (None, "")}
    try:
        return respond(200, route(method, path, args))
    except Problem as p:
        return respond(p.status, {"type": "about:blank", "title": p.title, "status": p.status,
                                  "detail": p.detail, "instance": path, **p.extra},
                       "application/problem+json")
    except duckdb.Error as e:
        traceback.print_exc()
        return respond(500, {"type": "about:blank", "title": "Query failed", "status": 500,
                             "detail": str(e).splitlines()[0][:300], "instance": path},
                       "application/problem+json")
