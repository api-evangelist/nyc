#!/usr/bin/env python3
"""Weekly mirror of the NYC Open Data datasets the API binds to.

For each dataset in mirror-datasets.json:
  1. read its Socrata metadata; if rowsUpdatedAt matches the current snapshot -> `unchanged`
  2. download the full CSV export, rename the headers to Socrata fieldNames
  3. write Parquet (zstd, every column as text; types kept in current.json for the query layer)
  4. compare rows written with the source's count(*): within 0.5% -> `ok` and flip
     <id>/current.json to the new snapshot; otherwise `held` and the old snapshot stays live
  5. keep two snapshots; delete older ones
Every dataset gets one sync-log entry (DynamoDB + the run's JSONL in S3), status ok /
unchanged / held / failed. A CloudWatch metric counts held + failed for the alarm.

Low-hanging fruit (fruit-datasets.json, Phase 8): agency spreadsheets / CSVs / HTML tables
outside Open Data with more than 10 rows, one dataset per sheet. Each source is fetched once a
run; unchanged content (sha256) -> `unchanged`; else the sheet is re-parsed (infra/sync/fruit.py).

Env: BUCKET, TABLE (optional locally), ONLY=id,id (optional), WORKDIR (default /tmp/mirror),
     SHARD=i/n (optional: this task syncs every n-th dataset, for a parallel first load),
     FRUIT=path to fruit-datasets.json (optional), FRUIT_ONLY_RUN=1 (fruit pass only),
     LOCAL=1 to write to WORKDIR/out instead of S3 (testing).
"""
import csv, datetime as dt, json, os, shutil, sys, time, traceback, urllib.parse, urllib.request
import duckdb
csv.field_size_limit(sys.maxsize)  # geometry columns (the_geom) run past 128 KB

BUCKET = os.environ.get("BUCKET", "")
TABLE = os.environ.get("TABLE", "")
LOCAL = os.environ.get("LOCAL") == "1"
WORK = os.environ.get("WORKDIR", "/tmp/mirror")
ONLY = {x for x in os.environ.get("ONLY", "").split(",") if x}
HOST = "https://data.cityofnewyork.us"
UA = {"User-Agent": "nyc.apievangelist.com weekly mirror"}
RUN = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H%M%SZ")
SNAP = RUN[:10]

if not LOCAL:
    import boto3
    s3 = boto3.client("s3")
    ddb = boto3.client("dynamodb") if TABLE else None
    cw = boto3.client("cloudwatch")


def get(url, timeout=120, tries=4):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504) and i < tries - 1:
                time.sleep(5 * 2 ** i); continue
            raise
        except Exception:
            if i < tries - 1:
                time.sleep(5 * 2 ** i); continue
            raise


PAGE = 50000


def page_csv(ds, path, where=None, host=None):
    """Pull every row through SODA (/resource/<id>.csv), keyset-paged on the row id :id so deep
    pages stay fast. Headers are Socrata fieldNames. Returns (bytes written, column names).
    where (SoQL) narrows what is pulled, e.g. only the latest extract."""
    names, last, total = None, None, 0
    with open(path, "w", newline="", encoding="utf-8") as out:
        w = csv.writer(out)
        while True:
            q = {"$select": "*,:id", "$order": ":id", "$limit": PAGE}
            conds = [c for c in (f"({where})" if where else None, f":id > '{last}'" if last else None) if c]
            if conds:
                q["$where"] = " AND ".join(conds)
            body = get(f"{host or HOST}/resource/{ds}.csv?" + urllib.parse.urlencode(q), timeout=300).decode("utf-8")
            rows = list(csv.reader(body.splitlines(keepends=True)))
            if not rows:
                break
            head, data = rows[0], rows[1:]
            if names is None:
                names = head[:-1]
                w.writerow(names)
            elif head[:-1] != names:
                raise ValueError("columns changed between pages")
            # a body cut off mid-row leaves a short last record whose final field is not the :id;
            # drop it (the next page starts after the last whole row)
            data = [r for r in data if len(r) == len(head)]
            if not data:
                break
            for r in data:
                w.writerow(r[:-1])
            total += len(data)
            # page until an empty page, not a short one: Socrata returned a short page partway
            # through 2016 Yellow Taxi (uacg-pexx, Dec 22) and paging stopped at 44.0M of 131.2M
            last = data[-1][-1]
    return os.path.getsize(path), names


def page_aggregate(ds, path, spec, host=None):
    """Totals Socrata computes server-side ($select/$group), one window (a SoQL where) at a
    time and offset-paged within it, for a dataset too large to mirror row by row."""
    names, total = None, 0
    with open(path, "w", newline="", encoding="utf-8") as out:
        w = csv.writer(out)
        for win in spec.get("windows") or [None]:
            off = 0
            while True:
                q = {"$select": spec["select"], "$group": spec["group"], "$order": spec.get("order") or spec["group"],
                     "$limit": PAGE, "$offset": off}
                conds = [c for c in (spec.get("where"), win) if c]
                if conds:
                    q["$where"] = " AND ".join(f"({c})" for c in conds)
                body = get(f"{host or HOST}/resource/{ds}.csv?" + urllib.parse.urlencode(q), timeout=600).decode("utf-8")
                rows = list(csv.reader(body.splitlines(keepends=True)))
                if not rows:
                    break
                head, data = rows[0], rows[1:]
                if names is None:
                    names = head
                    w.writerow(names)
                elif head != names:
                    raise ValueError("columns changed between windows")
                w.writerows(data)
                total += len(data)
                if len(data) < PAGE:
                    break
                off += PAGE
    return os.path.getsize(path), names


def download(url, path, tries=4):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=600) as r, open(path, "wb") as f:
                shutil.copyfileobj(r, f, 1 << 22)
            return os.path.getsize(path)
        except Exception:
            if i < tries - 1:
                time.sleep(10 * 2 ** i); continue
            raise


# ---- storage (S3 or local folder) ----
def put_bytes(key, data, ctype="application/json"):
    if LOCAL:
        p = os.path.join(WORK, "out", key); os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "wb").write(data if isinstance(data, bytes) else data.encode()); return
    s3.put_object(Bucket=BUCKET, Key=key, Body=data, ContentType=ctype)


def put_file(key, path):
    if LOCAL:
        p = os.path.join(WORK, "out", key); os.makedirs(os.path.dirname(p), exist_ok=True)
        shutil.copy(path, p); return
    s3.upload_file(path, BUCKET, key)


def get_json(key):
    try:
        if LOCAL:
            return json.load(open(os.path.join(WORK, "out", key)))
        return json.loads(s3.get_object(Bucket=BUCKET, Key=key)["Body"].read())
    except Exception:
        return None


def prune(ds, keep):
    """Delete snapshot folders for ds other than those in keep."""
    if LOCAL:
        base = os.path.join(WORK, "out", ds)
        for d in os.listdir(base) if os.path.isdir(base) else []:
            if d not in keep and d != "current.json":
                shutil.rmtree(os.path.join(base, d), ignore_errors=True)
        return
    pages = s3.get_paginator("list_objects_v2").paginate(Bucket=BUCKET, Prefix=f"{ds}/")
    dead = [o["Key"] for p in pages for o in p.get("Contents", [])
            if o["Key"].split("/")[1] not in keep and not o["Key"].endswith("current.json")]
    for i in range(0, len(dead), 1000):
        s3.delete_objects(Bucket=BUCKET, Delete={"Objects": [{"Key": k} for k in dead[i:i + 1000]]})


def sync_one(d):
    ds = d["id"]
    host = d.get("host") or HOST  # most datasets are NYC Open Data; CUNY's are on data.ny.gov
    e = {"runId": RUN, "dataset": ds, "name": d.get("name"), "owner": d.get("owner"),
         "domains": d.get("domains", []), "startedAt": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}
    try:
        meta = json.loads(get(f"{host}/api/views/{ds}.json"))
        e["name"] = meta.get("name") or e["name"]
        upd = meta.get("rowsUpdatedAt")
        e["sourceUpdatedAt"] = dt.datetime.fromtimestamp(upd, dt.timezone.utc).isoformat() if upd else None
        cur = get_json(f"{ds}/current.json")
        narrow = d.get("mirror") or None
        if cur and upd and cur.get("rowsUpdatedAt") == upd and cur.get("sortedBy") == d.get("sortBy") \
                and cur.get("narrowed") == narrow:
            e.update(status="unchanged", snapshot=cur["snapshot"], rowsWritten=cur["rows"], rowsSource=cur["rows"],
                     bytes=cur.get("bytes"))
            return e
        if cur and upd and cur.get("rowsUpdatedAt") == upd and cur.get("narrowed") == narrow \
                and d.get("sortBy") and cur.get("sortedBy") != d.get("sortBy") and cur.get("key") and not LOCAL:
            # unchanged data, new sort key: sort the Parquet already mirrored instead of
            # downloading it all again (parking violations: 155.6M rows)
            return resort(ds, d["sortBy"], cur, e, d.get("derive"))
        cols = [c for c in meta.get("columns", []) if c.get("fieldName") and not c["fieldName"].startswith(":")]
        # narrowing (data/bindings.json source "mirror"): "latest": col keeps only the rows
        # carrying the newest value of col (DOF's balances re-publish every quarterly extract);
        # "aggregate" stores server-side totals instead of rows (2023 HVFHV: 232M trips)
        where = None
        if narrow and narrow.get("latest"):
            col = narrow["latest"]
            mx = json.loads(get(f"{host}/resource/{ds}.json?" + urllib.parse.urlencode({"$select": f"max({col}) as m"})))
            where = f"{col} = '{mx[0]['m']}'"
            e["narrowedTo"] = where
        cq = {"$select": "count(*) as n"}
        if where:
            cq["$where"] = where
        n = json.loads(get(f"{host}/resource/{ds}.json?" + urllib.parse.urlencode(cq)))
        e["rowsSource"] = int(n[0]["n"])

        tmp = os.path.join(WORK, ds); shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
        raw = os.path.join(tmp, "rows.csv")
        if narrow and narrow.get("aggregate"):
            e["bytesDownloaded"], names = page_aggregate(ds, raw, narrow["aggregate"], host)
            e["rowsSource"] = None  # totals, not rows: there is no source count to check against
        else:
            e["bytesDownloaded"], names = page_csv(ds, raw, where, host)
        pq = os.path.join(tmp, "data.parquet")
        lit = lambda x: "'" + str(x).replace("'", "''") + "'"
        con = duckdb.connect()
        # preserve_insertion_order off: wide datasets (psx2-aqx3, 175 columns x 4.7M rows) ran out
        # of memory converting with it on
        con.execute(f"SET memory_limit='6GB'; SET preserve_insertion_order=false; SET temp_directory={lit(tmp)}")
        src_sql = f"""SELECT * FROM read_csv({lit(raw)}, header=true, all_varchar=true,
                         names=[{", ".join(lit(n) for n in names)}], quote='"', escape='"',
                         max_line_size=100000000, parallel=true)"""
        out_opts = f"TO {lit(pq)} (FORMAT parquet, COMPRESSION zstd, ROW_GROUP_SIZE 250000)"
        con.execute(f"COPY ({src_sql}) {out_opts}")
        key = d.get("sortBy")
        if key and (key in names or key in (d.get("derive") or {})):
            sort_parquet(con, pq, key, e, d.get("derive"))
        e["rowsWritten"] = con.execute("SELECT count(*) FROM read_parquet(?)", [pq]).fetchone()[0]
        e["bytes"] = os.path.getsize(pq)
        con.close()
        src, got = e["rowsSource"], e["rowsWritten"]
        if src and abs(got - src) > max(5, 0.005 * src):
            e["status"] = "held"
            e["error"] = f"row count {got:,} vs source {src:,}; previous snapshot stays live"
        else:
            put_file(f"{ds}/{SNAP}/data.parquet", pq)
            current = {"dataset": ds, "host": host, "name": e["name"], "snapshot": SNAP, "rows": got, "bytes": e["bytes"],
                       "rowsUpdatedAt": upd, "sourceUpdatedAt": e["sourceUpdatedAt"], "syncedAt": RUN,
                       "sortedBy": e.get("sortedBy"), "narrowed": narrow, "narrowedTo": e.get("narrowedTo"),
                       "key": f"{ds}/{SNAP}/data.parquet",
                       "columns": [{"field": x, "type": next((c.get("dataTypeName") for c in cols if c["fieldName"] == x), "text")} for x in names]
                                  + [{"field": c, "type": "floating_timestamp"} for c in (d.get("derive") or {}) if c not in names]}
            put_bytes(f"{ds}/current.json", json.dumps(current, indent=1))
            prune(ds, {SNAP, (cur or {}).get("snapshot")})
            e.update(status="ok", snapshot=SNAP)
        shutil.rmtree(tmp, ignore_errors=True)
    except Exception as ex:
        e["status"] = "failed"
        e["error"] = f"{type(ex).__name__}: {ex}"[:500]
        traceback.print_exc()
        shutil.rmtree(os.path.join(WORK, ds), ignore_errors=True)
    return e


def sort_parquet(con, pq, key, e, derive=None):
    """Rewrite pq ordered by key so an exact lookup reads one or two row groups. Lean: the
    external sort spills to the work disk; on failure the unsorted file stays. derive
    (data/sort-keys.json): {column: SQL expression} added first, e.g. one timestamp built from
    Weigh in Motion's separate year/month/day/hour/minute/second columns, so it can be the key."""
    lit = lambda x: "'" + str(x).replace("'", "''") + "'"
    srt = pq + ".sorted"
    try:
        con.execute("SET preserve_insertion_order=false; SET threads=2")
        extra = "".join(f', {x} AS "{c}"' for c, x in (derive or {}).items()
                        if c not in [r[0] for r in con.execute(f"DESCRIBE SELECT * FROM read_parquet({lit(pq)})").fetchall()])
        con.execute(f'COPY (SELECT *{extra} FROM read_parquet({lit(pq)}) '
                    f'ORDER BY "{key.replace(chr(34), chr(34) * 2)}" NULLS LAST) '
                    f'TO {lit(srt)} (FORMAT parquet, COMPRESSION zstd, ROW_GROUP_SIZE 250000)')
        os.replace(srt, pq)
        e["sortedBy"] = key
    except duckdb.Error as err:
        e["sortError"] = str(err)[:300]
        if os.path.exists(srt):
            os.remove(srt)


def resort(ds, key, cur, e, derive=None):
    tmp = os.path.join(WORK, ds); shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
    try:
        pq = os.path.join(tmp, "data.parquet")
        s3.download_file(BUCKET, cur["key"], pq)
        con = duckdb.connect()
        con.execute(f"SET memory_limit='6GB'; SET temp_directory='{tmp}'")
        sort_parquet(con, pq, key, e, derive)
        if not e.get("sortedBy"):
            e.update(status="failed", error="sort failed: " + str(e.get("sortError")))
            return e
        got = con.execute("SELECT count(*) FROM read_parquet(?)", [pq]).fetchone()[0]
        con.close()
        if got != cur["rows"]:
            e.update(status="held", error=f"sorted {got:,} rows vs {cur['rows']:,}; previous snapshot stays live")
            return e
        put_file(f"{ds}/{SNAP}/data.parquet", pq)
        new = dict(cur, snapshot=SNAP, syncedAt=RUN, sortedBy=key, key=f"{ds}/{SNAP}/data.parquet",
                   bytes=os.path.getsize(pq))
        have = {c["field"] for c in new.get("columns", [])}
        new["columns"] = new.get("columns", []) + [{"field": c, "type": "floating_timestamp"} for c in (derive or {}) if c not in have]
        put_bytes(f"{ds}/current.json", json.dumps(new, indent=1))
        prune(ds, {SNAP, cur.get("snapshot")})
        e.update(status="resorted", snapshot=SNAP, rowsWritten=got, rowsSource=cur["rows"], bytes=new["bytes"])
        return e
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def geo_copy(d, e):
    """Phase 9: a second copy of a large point dataset ordered by latitude (geo.parquet in the
    same snapshot), so near/bbox read a thin band of row groups instead of every row. The main
    file keeps its own sort (311: unique_key, for the lookup by request number)."""
    ds = d["id"]; lat, lon = d["geoSort"]
    cur = get_json(f"{ds}/current.json")
    if not cur or (cur.get("geo") or {}).get("snapshot") == cur.get("snapshot") or LOCAL:
        return
    tmp = os.path.join(WORK, ds + "-geo"); shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
    q = lambda x: "'" + str(x).replace("'", "''") + "'"
    try:
        pq, geo = os.path.join(tmp, "data.parquet"), os.path.join(tmp, "geo.parquet")
        s3.download_file(BUCKET, cur["key"], pq)
        con = duckdb.connect()
        con.execute(f"SET memory_limit='6GB'; SET temp_directory={q(tmp)}; SET preserve_insertion_order=false; SET threads=2")
        # latitudes in New York all read "40.", so text order is numeric order and the row
        # group min/max on the text column prunes a range query
        con.execute(f'COPY (SELECT * FROM read_parquet({q(pq)}) WHERE "{lat}" LIKE \'40.%\' AND "{lon}" LIKE \'-7%\' '
                    f'ORDER BY "{lat}") TO {q(geo)} (FORMAT parquet, COMPRESSION zstd, ROW_GROUP_SIZE 50000)')
        n = con.execute(f"SELECT count(*) FROM read_parquet({q(geo)})").fetchone()[0]
        con.close()
        key = f"{ds}/{cur['snapshot']}/geo.parquet"
        put_file(key, geo)
        cur = get_json(f"{ds}/current.json")  # unchanged meanwhile: one writer per dataset
        cur["geo"] = {"snapshot": cur["snapshot"], "key": key, "lat": lat, "lon": lon, "rows": n,
                      "bytes": os.path.getsize(geo), "builtAt": RUN}
        put_bytes(f"{ds}/current.json", json.dumps(cur, indent=1))
        e["geoRows"] = n
    except Exception as ex:
        e["geoError"] = f"{type(ex).__name__}: {ex}"[:300]
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


_fruit_blobs = {}


_fruit_zip = {}  # url -> (extraction dir, members): one archive unpacked for all its layers


def sync_fruit_zip(d, e, blob, digest, cur, tmp):
    """One member or layer of an Open Data zip (Phase 9), written by fruit.zip_write."""
    import fruit as F
    if d["url"] not in _fruit_zip:
        for old, _m in _fruit_zip.values():
            shutil.rmtree(old, ignore_errors=True)
        _fruit_zip.clear()
        into = os.path.join(WORK, "_zip"); shutil.rmtree(into, ignore_errors=True); os.makedirs(into)
        _fruit_zip[d["url"]] = (into, F.unzip(blob, into))
    members = _fruit_zip[d["url"]][1]
    shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
    pq = os.path.join(tmp, "data.parquet")
    cols, n, h = F.zip_write(members, d["sheet"], pq)
    e["rowsSource"] = e["rowsWritten"] = n
    if not F.keeps(n, any(c["field"] == "the_geom" for c in cols)):
        raise ValueError(f"only {n} rows now (the rule is more than {F.MIN_ROWS})")
    e["bytes"] = os.path.getsize(pq)
    put_file(f"{d['id']}/{SNAP}/data.parquet", pq)
    current = {"dataset": d["id"], "name": d.get("name"), "snapshot": SNAP, "rows": n, "bytes": e["bytes"],
               "syncedAt": RUN, "key": f"{d['id']}/{SNAP}/data.parquet", "sha256": digest,
               "source": {"kind": "fruit", "url": d["url"], "format": "zip", "sheet": d["sheet"], "headerRow": h,
                          "domain": d["domain"], "entity": d.get("entity")},
               "columns": cols}
    put_bytes(f"{d['id']}/current.json", json.dumps(current, indent=1))
    prune(d["id"], {SNAP, (cur or {}).get("snapshot")})
    e.update(status="ok", snapshot=SNAP)
    shutil.rmtree(tmp, ignore_errors=True)
    return e


def sync_fruit(d):
    """One fruit dataset: a sheet of an agency-published file, mirrored as text Parquet."""
    import hashlib, fruit as F
    ds = d["id"]
    e = {"runId": RUN, "dataset": ds, "name": d.get("name"), "owner": d.get("domain"), "domains": [d["domain"]],
         "source": d["url"], "startedAt": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}
    tmp = os.path.join(WORK, ds)
    try:
        if d["url"] not in _fruit_blobs:
            _fruit_blobs.clear()  # one source at a time: the list is ordered by url
            # nyc.gov refuses a client that fetches too fast (403 from 2026-12-22 02:36 on the
            # first load): space the fetches and back off on 403/429 before giving up
            for i in range(4):
                time.sleep(float(os.environ.get("FRUIT_SPACING", "3")) * (1 + 10 * i * i))
                try:
                    _fruit_blobs[d["url"]] = F.fetch(d["url"]); break
                except urllib.error.HTTPError as ex:
                    _fruit_blobs[d["url"]] = ex
                    if ex.code not in (403, 429, 503):
                        break
                except Exception as ex:
                    _fruit_blobs[d["url"]] = ex; break
        got = _fruit_blobs[d["url"]]
        if isinstance(got, urllib.error.HTTPError) and got.code == 403 and not LOCAL:
            # hosts behind a bot wall that refuses AWS outright (comptroller.nyc.gov / Imperva):
            # scripts/relay-blocked-sources.py fetches them from a non-cloud machine each week
            # into _relay/fruit/<sha1(url)>; use that copy when it is under 8 days old
            import hashlib
            try:
                o = s3.get_object(Bucket=BUCKET, Key="_relay/fruit/" + hashlib.sha1(d["url"].encode()).hexdigest())
                if (dt.datetime.now(dt.timezone.utc) - o["LastModified"]).days < 8:
                    got = _fruit_blobs[d["url"]] = (o["Body"].read(), o.get("ContentType", ""))
                    e["relay"] = o["LastModified"].isoformat(timespec="seconds")
            except Exception:
                pass
        if isinstance(got, Exception):
            raise got
        blob, ctype = got
        digest = hashlib.sha256(blob).hexdigest()
        cur = get_json(f"{ds}/current.json")
        if cur and cur.get("sha256") == digest:
            e.update(status="unchanged", snapshot=cur["snapshot"], rowsWritten=cur["rows"], rowsSource=cur["rows"],
                     bytes=cur.get("bytes"))
            return e
        kind = F.kind_of(d["url"], ctype, blob) or d.get("kind")
        if kind == "zip":
            return sync_fruit_zip(d, e, blob, digest, cur, tmp)
        sheet = next((g for name, g in F.tables(blob, kind) if name == d["sheet"]), None)
        if sheet is None:
            raise ValueError(f"sheet {d['sheet']!r} is no longer in the file")
        fields, labels, rows, h = F.tidy(sheet)
        e["rowsSource"] = len(rows)
        floor = d.get("minRows", F.MIN_ROWS)  # a deliberately tiny table (a site list) may set its own floor
        if len(rows) <= floor:
            raise ValueError(f"only {len(rows)} rows now (the rule is more than {floor})")
        shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
        raw, pq = os.path.join(tmp, "rows.csv"), os.path.join(tmp, "data.parquet")
        with open(raw, "w", newline="", encoding="utf-8") as out:
            w = csv.writer(out); w.writerow(fields); w.writerows(rows)
        lit = lambda x: "'" + str(x).replace("'", "''") + "'"
        con = duckdb.connect()
        con.execute(f"""COPY (SELECT * FROM read_csv({lit(raw)}, header=true, all_varchar=true,
                        names=[{", ".join(lit(n) for n in fields)}], quote='"', escape='"'))
                        TO {lit(pq)} (FORMAT parquet, COMPRESSION zstd)""")
        e["rowsWritten"] = con.execute("SELECT count(*) FROM read_parquet(?)", [pq]).fetchone()[0]
        con.close()
        e["bytes"] = os.path.getsize(pq)
        put_file(f"{ds}/{SNAP}/data.parquet", pq)
        current = {"dataset": ds, "name": d.get("name"), "snapshot": SNAP, "rows": e["rowsWritten"], "bytes": e["bytes"],
                   "syncedAt": RUN, "key": f"{ds}/{SNAP}/data.parquet", "sha256": digest,
                   "source": {"kind": "fruit", "url": d["url"], "format": kind, "sheet": d["sheet"], "headerRow": h,
                              "domain": d["domain"], "entity": d.get("entity")},
                   "columns": [{"field": f, "label": str(l), "type": "text"} for f, l in zip(fields, labels)]}
        put_bytes(f"{ds}/current.json", json.dumps(current, indent=1))
        prune(ds, {SNAP, (cur or {}).get("snapshot")})
        e.update(status="ok", snapshot=SNAP)
    except Exception as ex:
        e["status"] = "failed"
        e["error"] = f"{type(ex).__name__}: {ex}"[:500]
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return e


def log_entry(e):
    print(json.dumps(e), flush=True)
    if LOCAL or not TABLE:
        return
    item = {k: ({"S": v} if isinstance(v, str) else {"N": str(v)} if isinstance(v, (int, float)) and not isinstance(v, bool)
                else {"SS": v} if isinstance(v, list) and v else None) for k, v in e.items()}
    ddb.put_item(TableName=TABLE, Item={k: v for k, v in item.items() if v})


def main():
    lst = json.load(open(os.environ.get("DATASETS", "mirror-datasets.json")))["datasets"]
    lst.sort(key=lambda d: (d.get("rows") is None, d.get("rows") or 0))  # smallest first
    fp = os.environ.get("FRUIT", "")
    if fp and os.path.exists(fp):
        fr = json.load(open(fp))["datasets"]
        lst += [dict(x, fruit=True) for x in sorted(fr, key=lambda x: (x["url"], x["id"]))]
    if ONLY:
        lst = [d for d in lst if d["id"] in ONLY]
    if os.environ.get("FRUIT_ONLY_RUN"):  # a one-off fruit pass (unchanged files skip by sha256)
        lst = [d for d in lst if d.get("fruit")]
        print(f"FRUIT_ONLY_RUN: {len(lst)} fruit datasets")
    if os.environ.get("RETRY_RUN"):  # S3 keys of run logs, comma-separated: redo their failed/held datasets
        redo = set()
        for k in os.environ["RETRY_RUN"].split(","):
            for line in s3.get_object(Bucket=BUCKET, Key=k)["Body"].read().decode().splitlines():
                e = json.loads(line)
                if e.get("status") in ("failed", "held"):
                    redo.add(e["dataset"])
        lst = [d for d in lst if d["id"] in redo]
        print(f"RETRY_RUN: {len(lst)} datasets")
    shard = os.environ.get("SHARD", "")
    if shard:
        i, n = map(int, shard.split("/"))
        # a source's sheets stay together, so one shard fetches each file once
        key = lambda d: d["url"] if d.get("fruit") else d["id"]
        import zlib
        lst = [d for d in lst if zlib.crc32(key(d).encode()) % n == i]
    os.makedirs(WORK, exist_ok=True)
    started = time.time()
    entries = []
    for d in lst:
        e = sync_fruit(d) if d.get("fruit") else sync_one(d)
        if d.get("geoSort") and e.get("status") in ("ok", "unchanged", "resorted"):
            geo_copy(d, e)
        e["finishedAt"] = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
        log_entry(e)
        entries.append(e)
    # NYC Open Data can turn us away for hours (every dataset after the parking-violations
    # download failed 503 on 2026-12-19): after a cool-down, give transient failures one more pass.
    transient = ("503", "502", "504", "429", "timed out", "Temporarily")
    again = [i for i, e in enumerate(entries)
             if e["status"] == "failed" and any(t in str(e.get("error")) for t in transient)]
    if again and not LOCAL:
        print(f"RETRY {len(again)} datasets after a cool-down")
        time.sleep(int(os.environ.get("RETRY_COOLDOWN", "1800")))
        for i in again:
            e = sync_fruit(lst[i]) if lst[i].get("fruit") else sync_one(lst[i])
            e["finishedAt"] = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
            e["retried"] = True
            log_entry(e)
            entries[i] = e
    tally = {}
    for e in entries:
        tally[e["status"]] = tally.get(e["status"], 0) + 1
    summary = {"runId": RUN, "startedAt": entries[0]["startedAt"] if entries else None,
               "finishedAt": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
               "seconds": round(time.time() - started), "datasets": len(entries), "status": tally,
               "rows": sum(e.get("rowsWritten") or 0 for e in entries),
               "bytes": sum(e.get("bytes") or 0 for e in entries),
               "problems": [{k: e.get(k) for k in ("dataset", "name", "status", "error")}
                            for e in entries if e["status"] in ("held", "failed")]}
    if shard:  # a parallel first-load shard: its own log, the weekly summary stays the scheduled run's
        import uuid  # several one-off tasks can start in the same second: keep their logs apart
        put_bytes(f"_log/runs/{RUN}-shard{shard.replace('/', 'of')}-{uuid.uuid4().hex[:6]}.jsonl",
                  "\n".join(json.dumps(e) for e in entries) + "\n", "application/x-ndjson")
        print("SUMMARY", json.dumps(summary)); return
    put_bytes(f"_log/runs/{RUN}.jsonl", "\n".join(json.dumps(e) for e in entries) + "\n", "application/x-ndjson")
    put_bytes("_log/latest.json", json.dumps({**summary, "entries": entries}, indent=1))
    hist = get_json("_log/history.json") or {"runs": []}
    hist["runs"] = [summary | {"problems": len(summary["problems"])}] + hist["runs"][:103]  # ~2 years of weeks
    put_bytes("_log/history.json", json.dumps(hist, indent=1))
    if not LOCAL:
        cw.put_metric_data(Namespace="NycApi/Sync", MetricData=[
            {"MetricName": "Problems", "Value": tally.get("held", 0) + tally.get("failed", 0), "Unit": "Count"},
            {"MetricName": "Datasets", "Value": len(entries), "Unit": "Count"}])
    print("SUMMARY", json.dumps(summary))


if __name__ == "__main__":
    main()
