"""Low-hanging fruit tables: parse an agency-published spreadsheet / CSV / HTML table into a
header + rows of text. Shared by scripts/build-fruit-datasets.py (discovery) and sync.py (weekly).
Kin's low-hanging fruit theory: the tables agencies already publish outside Open Data are
datasets in waiting; every one with more than 10 rows is mirrored as its own dataset."""
import io, re, urllib.request

UA = {"User-Agent": "Mozilla/5.0 (nyc.apievangelist.com weekly mirror)"}
MIN_ROWS = 10


# read cap: 200 MB (DOE attendance results is 88 MB; a truncated xlsx reads as "Cannot detect file format")
def fetch(url, timeout=90, cap=200_000_000):
    # Open Data's zips (Phase 9) run to 452 MB (the DOF Digital Tax Map): a .zip gets 1 GB
    if ".zip" in url.lower() or url.lower().split("?")[0].endswith(".json"):
        cap = 1_000_000_000  # Parks' street tree eco-benefits feed is past 200 MB
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout) as r:
        return r.read(cap), r.headers.get("content-type", "")


def kind_of(url, ctype, blob=b""):
    u = url.lower().split("?")[0]
    # served as application/octet-stream (Socrata attachments): sniff the file itself
    if blob[:2] == b"PK" and not u.endswith(".csv"): return "zip" if is_zip(url, blob) else "xlsx"
    if blob[:8] == b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1": return "xls"
    if u.endswith((".xlsx", ".xlsm")) or "openxmlformats" in ctype: return "xlsx"
    if u.endswith(".xls") or "ms-excel" in ctype: return "xls"
    if u.endswith(".csv") or "csv" in ctype: return "csv"
    if u.endswith(".json") or "json" in ctype or (blob[:1] in (b"[", b"{") and "html" not in ctype): return "json"
    if "html" in ctype: return "html"
    return None


def slug(s, n=60):
    return re.sub(r"[^a-z0-9]+", "-", str(s).lower()).strip("-")[:n].strip("-") or "table"


def field(s, i):
    f = re.sub(r"[^a-z0-9]+", "_", str(s).strip().lower()).strip("_")
    return (("c_" + f) if f[:1].isdigit() else f) or f"column_{i + 1}"


def _cell(v):
    import math, datetime
    if v is None: return None
    if isinstance(v, float):
        if math.isnan(v): return None
        return str(int(v)) if v.is_integer() else repr(v)
    if isinstance(v, (datetime.datetime, datetime.date)):
        return v.isoformat()[:10] if getattr(v, "hour", 0) == 0 and getattr(v, "minute", 0) == 0 else v.isoformat()
    s = str(v).strip()
    return s or None


def tidy(grid):
    """grid: list of rows (lists). Find the header row (first row filled to >= 60% of the widest
    row), drop empty rows/columns, name fields. Returns (fields, labels, rows, header_row)."""
    grid = [[_cell(v) for v in r] for r in grid]
    grid = [r for r in grid if any(v is not None for v in r)]
    if not grid: return [], [], [], None
    width = max(sum(v is not None for v in r) for r in grid)
    h = next(i for i, r in enumerate(grid) if sum(v is not None for v in r) >= max(2, 0.6 * width) or width < 2)
    head, body = grid[h], grid[h + 1:]
    ncol = max(len(r) for r in [head] + body)
    keep = [j for j in range(ncol) if (j < len(head) and head[j] is not None) or any(j < len(r) and r[j] is not None for r in body)]
    labels, fields, seen = [], [], {}
    for k, j in enumerate(keep):
        lab = head[j] if j < len(head) and head[j] is not None else f"Column {k + 1}"
        f = field(lab, k)
        seen[f] = seen.get(f, 0) + 1
        if seen[f] > 1: f = f"{f}_{seen[f]}"
        labels.append(lab); fields.append(f)
    rows = [[(r[j] if j < len(r) else None) for j in keep] for r in body]
    return fields, labels, rows, h


def tables(blob, kind):
    """Yield (sheet name, grid) for every sheet / table in the file."""
    if kind == "csv":
        import csv
        txt = blob.decode("utf-8-sig", errors="replace")
        yield "csv", list(csv.reader(io.StringIO(txt)))
    elif kind in ("xlsx", "xls"):
        import pandas as pd
        try:
            book = pd.read_excel(io.BytesIO(blob), sheet_name=None, header=None,
                                 engine="openpyxl" if kind == "xlsx" else "xlrd")
        except Exception:
            # openpyxl refuses workbooks with a broken stylesheet (NYCEDC lease lists); calamine
            # reads the cells and ignores styles
            book = pd.read_excel(io.BytesIO(blob), sheet_name=None, header=None, engine="calamine")
        for name, df in book.items():
            yield str(name), df.astype(object).where(df.notna(), None).values.tolist()
    elif kind == "json":
        # a JSON list of records, or an object holding one ({"meta": ..., "data": [...]}): one
        # table per list of objects; nested values stay JSON text
        import json
        doc = json.loads(blob.decode("utf-8-sig", errors="replace"))
        found = [("records", doc)] if isinstance(doc, list) else \
            [(k, v) for k, v in doc.items() if isinstance(v, list)] if isinstance(doc, dict) else []
        for name, recs in found:
            recs = [r for r in recs if isinstance(r, dict)]
            if not recs:
                continue
            keys = list(dict.fromkeys(k for r in recs for k in r))
            cell = lambda v: json.dumps(v, ensure_ascii=False) if isinstance(v, (dict, list)) else v
            yield str(name), [keys] + [[cell(r.get(k)) for k in keys] for r in recs]
    elif kind == "html":
        import pandas as pd
        try:
            dfs = pd.read_html(io.BytesIO(blob), header=None)
        except ValueError:
            return
        for i, df in enumerate(dfs):
            g = [list(map(str, df.columns))] if not all(isinstance(c, int) for c in df.columns) else []
            yield f"table {i + 1}", g + df.astype(object).where(df.notna(), None).values.tolist()


# ------------------------------------------------------------------ zip archives (Phase 9)
# Open Data's uploaded zips: shapefiles and file geodatabases (pyogrio lists and reads the
# layers; force_2d also turns LION's curves into lines), delimited text (DuckDB) and
# workbooks (the parser above). Every member or layer over MIN_ROWS is its own dataset, named
# by its path in the archive ("lion/lion.gdb › lion"). Geometry is stored as WKT in WGS84
# (the_geom), the way Socrata exports it, so the API serves it as GeoJSON and bbox/near work.
SEP = " › "
GEOM_TYPE = {"point": "point", "multipoint": "multipoint", "linestring": "line", "multilinestring": "multiline",
             "polygon": "polygon", "multipolygon": "multipolygon"}
TEXT_EXT = (".csv", ".txt", ".tsv")
BOOK_EXT = (".xlsx", ".xls")


def is_zip(url, blob):
    if blob[:2] != b"PK":
        return False
    import zipfile
    try:
        names = zipfile.ZipFile(io.BytesIO(blob)).namelist()
    except zipfile.BadZipFile:
        return False
    return "[Content_Types].xml" not in names  # an xlsx is a zip too


def unzip(blob, into):
    """Extract (a zip inside the zip, once) and list the members: (name, kind, path, layer)."""
    import os, zipfile
    zipfile.ZipFile(io.BytesIO(blob)).extractall(into)
    for root, dirs, files in os.walk(into):
        for f in files:
            if f.lower().endswith(".zip"):
                p = os.path.join(root, f)
                try:
                    zipfile.ZipFile(p).extractall(p[:-4]); os.remove(p)
                except zipfile.BadZipFile:
                    pass
    out, stems = [], set()
    for root, dirs, files in sorted(os.walk(into)):
        rel = os.path.relpath(root, into)
        if ".gdb" in rel.lower():
            if rel.lower().endswith(".gdb"):
                import pyogrio
                try:
                    layers = pyogrio.list_layers(root)
                except Exception:
                    layers = []
                for lay, _g in layers:
                    out.append((rel + SEP + lay, "layer", root, lay))
            continue
        for f in sorted(files):
            p, name, low = os.path.join(root, f), os.path.normpath(os.path.join(rel, f)), f.lower()
            if low.endswith(".shp"):
                out.append((name, "layer", p, None))
            elif low.endswith(TEXT_EXT) and _fixed(p, low):
                out.append((name, "text", _fixed(p, low), None))
            elif low.endswith(TEXT_EXT):
                out.append((name, "text", p, None)); stems.add(os.path.splitext(name)[0].lower())
            elif low.endswith((".mdb", ".accdb")):
                out += _access(p, name)
    for root, dirs, files in sorted(os.walk(into)):  # a workbook that repeats a text file is skipped
        if ".gdb" in root.lower():
            continue
        for f in sorted(files):
            if f.lower().endswith(BOOK_EXT):
                name = os.path.normpath(os.path.join(os.path.relpath(root, into), f))
                if os.path.splitext(name)[0].lower() not in stems:
                    out.append((name, "book", os.path.join(root, f), None))
    return out


# Fixed-width files with a published record layout: (file name pattern, keep a line?, fields as
# (name, from, to), 1-based inclusive). Each converts to CSV, then reads as text.
FIXED = [
    # DCP Street Name Dictionary (SND_metadata.pdf in pad.zip): the regular records; the type-S
    # front-truncated names (GFT "S") and the "0000SND" header are left out
    (r"^snd.*\.txt$", lambda l: l[:1] == "1" and l[50:51] != "S",
     [("rectype", 1, 1), ("boro", 2, 2), ("stname", 3, 34), ("primary_flag", 35, 35), ("principal_flag", 36, 36),
      ("b5sc_boro", 37, 37), ("sc5", 38, 42), ("lgc", 43, 44), ("spv", 45, 47), ("numeric_ind", 50, 50),
      ("gft", 51, 51), ("len_full_name", 52, 53), ("full_stname", 54, 85), ("min_snl", 86, 87),
      ("stn20", 88, 107), ("ht_name_type_code", 108, 108)]),
    # DCP Roadbed Pointer List (rpl_filelayout.pdf, 2015-05-08): generic segment -> roadbed segments
    (r"^rpl.*\.txt$", lambda l: len(l.rstrip("\r\n")) >= 15,
     [("generic_segment_id", 1, 7), ("segment_type", 8, 8), ("roadbed_segment_id", 9, 15),
      ("roadbed_position_code", 17, 17), ("node_correspondence", 19, 19),
      ("from_level_code", 23, 23), ("to_level_code", 27, 27),
      ("from_node_roadbed", 29, 35), ("from_node_generic", 37, 43),
      ("to_node_roadbed", 45, 51), ("to_node_generic", 53, 59)]),
]
_fixed_done = {}


def _fixed(path, low):
    """The CSV a fixed-width file converts to, if a layout in FIXED names it (else None)."""
    import csv, os
    base = os.path.basename(low)
    for pat, keep, fields in FIXED:
        if re.match(pat, base):
            if path not in _fixed_done:
                out = path + ".csv"
                with open(path, encoding="latin-1") as a, open(out, "w", newline="", encoding="utf-8") as b:
                    w = csv.writer(b); w.writerow([f for f, _, _ in fields])
                    for line in a:
                        if keep(line):
                            w.writerow([line[x - 1:y].strip() or None for _, x, y in fields])
                _fixed_done[path] = out
            return _fixed_done[path]
    return None


def _access(path, name):
    """Microsoft Access (DOF's assessment rolls): every table exported to CSV by mdbtools
    (apt mdbtools in the sync image), then read as text. No mdbtools: nothing, the file stays a
    finding."""
    import os, shutil, subprocess
    if not shutil.which("mdb-export"):
        return []
    out = []
    try:
        names = subprocess.run(["mdb-tables", "-1", path], capture_output=True, text=True, timeout=120).stdout.splitlines()
    except Exception:
        return []
    for t in [x for x in names if x.strip()]:
        csvp = f"{path}.{slug(t, 60)}.csv"
        with open(csvp, "w") as f:
            r = subprocess.run(["mdb-export", path, t], stdout=f, stderr=subprocess.DEVNULL, timeout=3600)
        if r.returncode == 0 and os.path.getsize(csvp) > 0:
            out.append((name + SEP + t, "text", csvp, None))
    return out


def _duck():
    import duckdb
    con = duckdb.connect()
    con.execute("SET preserve_insertion_order=false")
    return con


def _q(x):
    return "'" + str(x).replace("'", "''") + "'"


def _text_src(con, path):
    """A read_csv source that parses: sniffed from a sample, then from the whole file (DOE's 2011
    school survey has 1,942 columns), then transcoded from Windows-1252."""
    tries = [(path, 20000), (path, -1)]
    for p, n in tries + [(path + ".utf8", -1)]:
        if p.endswith(".utf8"):
            with open(path, "rb") as a, open(p, "w", encoding="utf-8") as b:
                b.write(a.read().decode("cp1252", errors="replace"))
        src = f"read_csv({_q(p)}, all_varchar=true, sample_size={n})"
        try:
            con.execute(f"SELECT count(*) FROM {src}").fetchone()
            return src
        except Exception as e:
            err = e
    raise err


def keeps(rows, geo):
    """The fruit rule, more than MIN_ROWS rows, except a map layer counts with one shape: the
    future floodplain for 2050 is a single polygon, and "is this address in it" is the question."""
    return rows >= 1 if geo else rows > MIN_ROWS


def zip_tables(members):
    """Discovery: (name, rows, columns, is a map layer) of every member/layer, sheets included."""
    import pyogrio
    for name, kind, path, layer in members:
        try:
            if kind == "layer":
                info = pyogrio.read_info(path, layer=layer)
                geo = bool(info.get("geometry_type"))
                yield name, int(info["features"]), len(info["fields"]) + geo, geo
            elif kind == "text":
                con = _duck()
                src = _text_src(con, path)
                cols = con.execute(f"SELECT * FROM {src} LIMIT 0").description
                if len(cols) >= 2:
                    yield name, con.execute(f"SELECT count(*) FROM {src}").fetchone()[0], len(cols), False
                con.close()
            else:
                blob = open(path, "rb").read()
                for sheet, grid in tables(blob, "xlsx" if path.lower().endswith(".xlsx") else "xls"):
                    fields, labels, rows, h = tidy(grid)
                    yield name + SEP + sheet, len(rows), len(fields), False
        except Exception:
            continue


def zip_write(members, want, pq):
    """Write one member/layer (or member › sheet) to Parquet. Returns (columns, rows, header row)."""
    import os, pyogrio
    for name, kind, path, layer in members:
        if kind == "book" and want.startswith(name + SEP):
            sheet = want[len(name) + len(SEP):]
            blob = open(path, "rb").read()
            grid = next((g for s, g in tables(blob, "xlsx" if path.lower().endswith(".xlsx") else "xls") if s == sheet), None)
            if grid is None:
                break
            fields, labels, rows, h = tidy(grid)
            import csv
            raw = pq + ".csv"
            with open(raw, "w", newline="", encoding="utf-8") as out:
                w = csv.writer(out); w.writerow(fields); w.writerows(rows)
            con = _duck()
            con.execute(f"COPY (SELECT * FROM read_csv({_q(raw)}, header=true, all_varchar=true, names=[{', '.join(_q(f) for f in fields)}], quote='\"', escape='\"')) TO {_q(pq)} (FORMAT parquet, COMPRESSION zstd)")
            n = con.execute(f"SELECT count(*) FROM {_q(pq)}").fetchone()[0]; os.remove(raw)
            return [{"field": f, "label": str(l), "type": "text"} for f, l in zip(fields, labels)], n, h
        if name != want:
            continue
        con = _duck()
        if kind == "text":
            src = _text_src(con, path)
            labels = [d[0] for d in con.execute(f"SELECT * FROM {src} LIMIT 0").description]
            fields, seen = [], {}
            for k, l in enumerate(labels):
                f = field(l, k); seen[f] = seen.get(f, 0) + 1
                fields.append(f if seen[f] == 1 else f"{f}_{seen[f]}")
            sel = ", ".join(f'"{l.replace(chr(34), chr(34) * 2)}" AS "{f}"' for l, f in zip(labels, fields))
            con.execute(f"COPY (SELECT {sel} FROM {src}) TO {_q(pq)} (FORMAT parquet, COMPRESSION zstd)")
            cols = [{"field": f, "label": l, "type": "text"} for f, l in zip(fields, labels)]
        else:
            import pyarrow as pa
            con.execute("INSTALL spatial; LOAD spatial;")
            info = pyogrio.read_info(path, layer=layer)
            crs = info.get("crs")
            gtype = GEOM_TYPE.get(str(info.get("geometry_type") or "").lower().replace(" z", "").replace(" m", "").strip())
            labels = list(info["fields"])
            fields, seen = [], {}
            for k, l in enumerate(labels):
                f = field(l, k); seen[f] = seen.get(f, 0) + 1
                fields.append(f if seen[f] == 1 else f"{f}_{seen[f]}")
            geo = bool(info.get("geometry_type"))
            parts, total, step = [], int(info["features"]), 100_000
            for i, skip in enumerate(range(0, max(total, 1), step)):
                _m, _fid, geom, vals = pyogrio.raw.read(path, layer=layer, skip_features=skip, max_features=step,
                                                        force_2d=True, read_geometry=geo)
                cols_ = {f: pa.array([None if v is None or (isinstance(v, float) and v != v) else str(v) for v in arr], pa.string())
                         for f, arr in zip(fields, vals)}
                if geo:
                    cols_["__wkb"] = pa.array(list(geom), pa.binary())
                t = pa.table(cols_)
                con.register("t", t)
                g = ""
                if geo:
                    to84 = (f"ST_Transform(ST_GeomFromWKB(__wkb), {_q(crs)}, 'EPSG:4326', always_xy := true)"
                            if crs and crs.upper() not in ("EPSG:4326", "OGC:CRS84") else "ST_GeomFromWKB(__wkb)")
                    g = f", ST_AsText({to84}) AS the_geom"
                part = f"{pq}.{i}.parquet"
                keep = ", ".join(f'"{f}"' for f in fields) or "1 AS _"
                con.execute(f"COPY (SELECT {keep}{g} FROM t) TO {_q(part)} (FORMAT parquet, COMPRESSION zstd)")
                con.unregister("t"); parts.append(part)
            con.execute(f"COPY (SELECT * FROM read_parquet([{', '.join(_q(p) for p in parts)}])) TO {_q(pq)} (FORMAT parquet, COMPRESSION zstd, ROW_GROUP_SIZE 100000)")
            for p in parts:
                os.remove(p)
            cols = [{"field": f, "label": l, "type": "text"} for f, l in zip(fields, labels)]
            if geo:
                cols.append({"field": "the_geom", "label": "Geometry (WGS84)", "type": gtype or "multipolygon",
                             "sourceCrs": crs})
        n = con.execute(f"SELECT count(*) FROM {_q(pq)}").fetchone()[0]
        con.close()
        return cols, n, None
    raise ValueError(f"{want!r} is no longer in the archive")
