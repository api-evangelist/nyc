"""Low-hanging fruit tables: parse an agency-published spreadsheet / CSV / HTML table into a
header + rows of text. Shared by scripts/build-fruit-datasets.py (discovery) and sync.py (weekly).
Kin's low-hanging fruit theory: the tables agencies already publish outside Open Data are
datasets in waiting; every one with more than 10 rows is mirrored as its own dataset."""
import io, re, urllib.request

UA = {"User-Agent": "Mozilla/5.0 (nyc.apievangelist.com weekly mirror)"}
MIN_ROWS = 10


# read cap: 200 MB (DOE attendance results is 88 MB; a truncated xlsx reads as "Cannot detect file format")
def fetch(url, timeout=90):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout) as r:
        return r.read(200_000_000), r.headers.get("content-type", "")


def kind_of(url, ctype, blob=b""):
    u = url.lower().split("?")[0]
    # served as application/octet-stream (Socrata attachments): sniff the file itself
    if blob[:2] == b"PK" and not u.endswith(".csv"): return "xlsx"
    if blob[:8] == b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1": return "xls"
    if u.endswith((".xlsx", ".xlsm")) or "openxmlformats" in ctype: return "xlsx"
    if u.endswith(".xls") or "ms-excel" in ctype: return "xls"
    if u.endswith(".csv") or "csv" in ctype: return "csv"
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
    elif kind == "html":
        import pandas as pd
        try:
            dfs = pd.read_html(io.BytesIO(blob), header=None)
        except ValueError:
            return
        for i, df in enumerate(dfs):
            g = [list(map(str, df.columns))] if not all(isinstance(c, int) for c in df.columns) else []
            yield f"table {i + 1}", g + df.astype(object).where(df.notna(), None).values.tolist()
