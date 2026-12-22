#!/usr/bin/env python3
"""Render one static page per domain at <id>/index.html, plus sitemap.xml.

Everything the old client-side domain.html?d=<id> explorer fetched and drew in
the browser is written into the HTML here, so each domain has a real, crawlable
URL (https://nyc.apievangelist.com/<id>/). The tabs and the table filters are
small progressive enhancements over content that is already on the page.

Reads data/manifest.json (build-manifest.py) and each domain's fruit.json and
Open Data index. Run after build-manifest.py.
"""
import html, json, os, re

SITE = "https://nyc.apievangelist.com"
IMG = f"{SITE}/assets/social.png"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

e = lambda s: html.escape("" if s is None else str(s), quote=True)


def coverage_of(it):
    m = it.get("opendata_match")
    if it.get("opendata_gap") or (isinstance(m, list) and not m and it.get("machine_readable") is False):
        return "gap"
    if isinstance(m, list) and m:
        return "partial" if any(re.search(r"partial", x, re.I) for x in m) else "twin"
    return "twin" if it.get("machine_readable") is True else "gap"


COV = {"twin": '<span class="badge ok">Open Data twin</span>',
       "partial": '<span class="badge partial">partial</span>',
       "gap": '<span class="badge gap">gap</span>'}


def public_badge(p):
    if p is True:
        return '<span class="badge ok">yes</span>'
    if p is False:
        return '<span class="badge gap">no</span>'
    return f'<span class="badge partial">{e(p)}</span>'


def load(path):
    try:
        with open(path) as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


API = "https://api.nyc.apievangelist.com"
_ROUTES = (load("infra/api/routes.json") or {}).get("routes") or []
# a concrete path the contract test called and validated, per operation
_TESTED = {}
for _r in (load("data/contract-report.json") or {}).get("routes") or []:
    if _r.get("result") == "pass" and _r.get("operationId"):
        _TESTED.setdefault((_r["path"].split("/")[1], _r["operationId"]), _r["path"])


_FRUIT = (load("data/fruit-datasets.json") or {}).get("datasets") or []
_ODCAT = (load("data/opendata-catalog.json") or {})


_FRUIT_SRC = (load("data/fruit-datasets.json") or {}).get("sourceList") or []


def _why(detail):
    d = str(detail or "")
    if "404" in d: return "the link is dead (404)"
    if "403" in d: return "the site refused the request (403)"
    if "zip file" in d or "detect file format" in d: return "the link no longer serves a spreadsheet"
    if "styleshe" in d or "workbook" in d: return "the workbook could not be read"
    return d[:80] or "could not be fetched"


def fruit_findings(did):
    bad = [x for x in _FRUIT_SRC if x["domain"] == did and x["status"] in ("failed", "unsupported")]
    if not bad:
        return ""
    li = "".join(f'<li><a href="{e(x["url"])}">{e(x["name"])}</a>: {e(_why(x.get("detail")))}'
                 + (f'. {e(x["finding"])}' if x.get("finding") else "") + '</li>' for x in bad)
    return ('<h3>Findings: published tables we could not read</h3><p class="muted small">Listed in this agency\'s '
            'low-hanging fruit assessment, but the source did not answer with a table this week. Each one is a gap '
            'in what the agency publishes, not data we dropped.</p><ul class="small">' + li + "</ul>")


def fruit_block(did):
    fs = [d for d in _FRUIT if d["domain"] == did]
    if not fs:
        return fruit_findings(did)
    rows = "".join(f'<tr><td>{e(d["name"])}<br><code class="small">GET /datasets/{e(d["id"])}</code></td><td>{d["rows"]:,}</td>'
                   f'<td>{d["columns"]}</td><td class="small"><a href="{e(d["url"])}">{e(d["kind"])}</a>'
                   f'{"" if d["sheet"] in ("csv", "Sheet1") else " · " + e(d["sheet"])}</td></tr>' for d in fs)
    return (f'<h3>Low-hanging fruit, mirrored as datasets</h3><p>{len(fs)} table{"s" if len(fs) != 1 else ""} this agency publishes '
            'outside NYC Open Data (spreadsheets and web tables with more than 10 rows), fetched from the source every week '
            f'and served as raw datasets. <code>{API}/datasets/&lt;id&gt;/schema</code> gives each one\'s JSON Schema.</p>'
            '<div class="tablewrap"><table><thead><tr><th>Dataset</th><th>Rows</th><th>Columns</th><th>Source</th></tr></thead><tbody>'
            + rows + "</tbody></table></div>" + fruit_findings(did))


_MIRROR = {d["id"]: d for d in (load("data/mirror-datasets.json") or {}).get("datasets", [])}
_CAT = {d["id"]: d for d in _ODCAT.get("datasets", [])}


def opendata_block(did):
    """Every Open Data dataset the assessment found for this agency, and whether the weekly
    mirror serves it at /datasets/<id>."""
    import glob
    ids = []
    for p in glob.glob(f"{did}/opendata-*.json"):
        L = load(p)
        for a in L if isinstance(L, list) else []:
            if isinstance(a, dict) and a.get("id") and a.get("type", "dataset") == "dataset" and a["id"] not in ids:
                ids.append(a["id"])
    ids += [i for i, m in _MIRROR.items() if did in m.get("agencyDomains", []) and i not in ids]
    if not ids:
        return ""
    def row(i):
        c, m = _CAT.get(i), _MIRROR.get(i)
        n = (m or {}).get("rows") if (m or {}).get("rows") is not None else (c or {}).get("rows")
        name = (c or {}).get("name") or (m or {}).get("name") or i
        if m:
            st, path = '<span class="badge ok">mirrored</span>', f'<code class="small">GET /datasets/{e(i)}</code>'
        elif c:
            st, path = '<span class="badge partial">staged</span>', '<span class="muted small">first load in progress</span>'
        else:
            st, path = '<span class="badge neutral">gone</span>', '<span class="muted small">no longer in the Open Data catalog</span>'
        return (n or 0, f'<tr><td><a href="https://data.cityofnewyork.us/d/{e(i)}">{e(name)}</a><br>{path}</td>'
                        f'<td>{f"{n:,}" if isinstance(n, int) else "—"}</td><td>{st}</td></tr>')
    rows = [row(i) for i in ids]
    rows.sort(key=lambda r: -r[0])
    nm = sum(1 for i in ids if i in _MIRROR)
    ns = sum(1 for i in ids if i not in _MIRROR and i in _CAT)
    ng = len(ids) - nm - ns
    first = next((i for i in ids if i in _MIRROR), None)
    ex = f'<pre>curl -H "x-api-key: $KEY" "{API}/datasets/{e(first)}?limit=3"</pre>' if first else ""
    body = "".join(r[1] for r in rows)
    table = ('<div class="tablewrap"><table><thead><tr><th>Dataset</th><th>Rows</th><th>Mirror</th></tr></thead><tbody>'
             + body + "</tbody></table></div>")
    if len(ids) > 25:
        table = f'<details><summary>All {len(ids)} datasets, largest first</summary>{table}</details>'
    return (f'<h3>Open Data, mirrored as datasets</h3><p>{len(ids)} NYC Open Data dataset{"s" if len(ids) != 1 else ""} '
            f'this agency publishes. <b>{nm}</b> {"is" if nm == 1 else "are"} in the weekly mirror and served raw at '
            f'<code>{API}/datasets/&lt;id&gt;</code>, with a JSON Schema at <code>/datasets/&lt;id&gt;/schema</code>'
            + (f'; {ns} more {"is" if ns == 1 else "are"} in their first load' if ns else "")
            + (f'; {ng} {"is" if ng == 1 else "are"} no longer in the catalog' if ng else "")
            + f'. The catalog for this agency: <code>{API}/datasets?domain={e(did)}</code>.</p>' + ex + table)


def live_api(did):
    return _live_api(did) + opendata_block(did) + fruit_block(did)


def _live_api(did):
    rs = [r for r in _ROUTES if r["domain"] == did]
    if not rs:
        return ('<p class="muted">None of this domain\'s designed operations are served yet: no public '
                'source binds to them. <a href="/api/">About the live API →</a></p>')
    rows = []
    for r in rs:
        ex = _TESTED.get((did, r["operationId"]))
        if ex and r["kind"] == "list":
            ex += "?limit=3"
        srcs = ", ".join(f'<a href="https://data.cityofnewyork.us/d/{e(s["dataset"])}">{e(s.get("datasetName") or s["dataset"])}</a>'
                         for s in r.get("sources") or [] if s.get("dataset"))
        rows.append(
            f'<tr><td><code>GET /{e(did)}{e(r["path"])}</code><br><span class="muted small">{e(r["operationId"])}</span></td>'
            f'<td>{"<span class=\"badge ok\">bound</span>" if r["status"] == "bound" else "<span class=\"badge partial\">partial</span>"}'
            f'{" <span class=\"badge neutral\">tested</span>" if ex else ""}</td>'
            f'<td class="small">{srcs}</td>'
            f'<td class="small">{f"<code>curl -H &quot;x-api-key: $KEY&quot; {e(API + ex)}</code>" if ex else "<span class=\"muted\">—</span>"}</td></tr>')
    nb = sum(r["status"] == "bound" for r in rs)
    return (f'<p>{len(rs)} of this domain\'s operations answer live at <code>{API}/{e(did)}</code>: {nb} fully bound to Open Data, '
            f'{len(rs) - nb} partly (some designed fields have no public source and come back null). Read-only, '
            f'from a weekly mirror of NYC Open Data. Calls need a free key: <a href="/api/">get one and read the docs →</a></p>'
            '<p class="muted small"><b>bound</b>: every designed field has a source. <b>partial</b>: some fields are null. '
            '<b>tested</b>: the example was called and its response validated against this domain\'s OpenAPI schema.</p>'
            '<div class="tablewrap"><table><thead><tr><th>Route</th><th>Status</th><th>Source</th><th>Example</th></tr></thead><tbody>'
            + "".join(rows) + "</tbody></table></div>")


_ODN = sum(1 for d in (load("data/mirror-datasets.json") or {}).get("datasets", []))


def _findings_line():
    bad = [x for x in _FRUIT_SRC if x["status"] in ("failed", "unsupported")]
    if not bad:
        return ""
    import collections
    c = collections.Counter(_why(x.get("detail")) for x in bad)
    return (f"Findings: {len(bad)} tables named in the assessments could not be read this week: "
            + "; ".join(f"{w}: {n}" for w, n in c.most_common())
            + ". Each agency's Live API tab lists its own.")


def api_page(doms):
    by = {}
    for r in _ROUTES:
        by.setdefault(r["domain"], []).append(r)
    nb = sum(r["status"] == "bound" for r in _ROUTES)
    tested = len(_TESTED)
    rows = "".join(
        f'<tr><td><a href="/{e(d["id"])}/#live">{e(d["short"])}</a></td><td><code>/{e(d["id"])}</code></td>'
        f'<td>{len(by[d["id"]])}</td><td>{sum(r["status"] == "bound" for r in by[d["id"]])}</td></tr>'
        for d in sorted(doms, key=lambda d: -len(by.get(d["id"], []))) if by.get(d["id"]))
    title = f"The NYC API: {len(_ROUTES)} read operations across {len(by)} city agencies"
    desc = (f"{len(_ROUTES)} read operations across {len(by)} New York City agencies, designed first and served "
            "from a weekly mirror of NYC Open Data. Free key, 1,000 calls a day.")
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="stylesheet" href="/assets/style.css">
<link rel="canonical" href="{SITE}/api/">
<meta property="og:type" content="website">
<meta property="og:site_name" content="NYC — Digital Exploration">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE}/api/">
<meta property="og:image" content="{IMG}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{IMG}">
<style>pre{{background:var(--bg-soft);padding:1em;overflow:auto;border-radius:6px}} .wrap h2{{margin-top:1.6em}}</style>
</head>
<body>
<div id="nav"></div>
<div class="dhead"><div class="wrap">
  <h1>The NYC API</h1>
  <p class="muted" style="max-width:72ch">{e(desc)}</p>
  <div class="stats" style="margin-top:18px">
    <div class="stat"><b>{len(_ROUTES)}</b><span>live operations</span></div>
    <div class="stat"><b>{len(by)}</b><span>agencies</span></div>
    <div class="stat"><b>{nb}</b><span>fully bound</span></div>
    <div class="stat"><b>{tested}</b><span>contract-tested</span></div>
  </div>
  <p style="margin-top:1.2em"><a class="btn" href="{API}/keys">Get a free key</a></p>
</div></div>
<div class="wrap">
<h2>What it is</h2>
<p>Every domain on this site has a designed OpenAPI: the API the agency would publish if it designed one around the
things people ask it about. This is those designs, served. Each operation is bound to the NYC Open Data datasets
that hold its data and answers in the designed shape: the same field names, the same JSON Schemas, and the shared
<code>borough</code> / <code>bbl</code> / <code>bin</code> keys across agencies. It is read-only and unofficial, built by
API Evangelist, not by the City.</p>
<p>Operations marked <b>partial</b> have designed fields that no public dataset holds. Those fields come back
<code>null</code> rather than invented. The data is a weekly mirror, and every response says which snapshot it came from.</p>

<h2>Get a key</h2>
<p><a href="{API}/keys">Sign in with GitHub</a> and you get a free key, shown once. Signing in again replaces it.
Send it on every call in the <code>x-api-key</code> header.</p>
<div class="tablewrap"><table><thead><tr><th>Access</th><th>Rate</th><th>Daily</th><th>Reaches</th></tr></thead><tbody>
<tr><td>No key</td><td>2 a second</td><td>200 per address</td><td>The index, each agency's route list, the dataset catalog and schemas, the sync log</td></tr>
<tr><td>Free key</td><td>1 a second</td><td>1,000</td><td>Every operation</td></tr>
</tbody></table></div>
<p class="muted small">Every response carries <code>RateLimit</code> and <code>RateLimit-Policy</code> headers.</p>

<h2>First call</h2>
<pre>curl -H "x-api-key: $KEY" "{API}/tlc/trip-records/daily-totals?company=Lyft&amp;pickupZone=132&amp;limit=3"</pre>
<ul>
<li><b>Shape:</b> <code>{{"data": [...], "meta": {{"source", "snapshot", "total", "limit", "offset"}}, "links": {{"self", "next"}}}}</code>. Single-record routes return one object in <code>data</code>.</li>
<li><b>Paging:</b> <code>limit</code> (1 to 1,000, default 25), then follow <code>links.next</code>.</li>
<li><b>Discovery:</b> <code>GET {API}/</code> lists the agencies and <code>GET {API}/&lt;agency&gt;</code> lists its routes. Neither needs a key.</li>
<li><b>Errors:</b> RFC 9457 problem details. With no key, data calls answer 401 with the sign-up link.</li>
<li><b>Freshness:</b> <a href="{API}/sync-log">/sync-log</a> shows when each dataset was last mirrored. Two very large datasets are narrowed: DOF property tax bills keep only the latest quarterly extract, and high-volume for-hire trips (Uber, Lyft, Via, Juno) are served as daily totals by company and pickup zone.</li>
</ul>

<h2>Datasets: the data first</h2>
<p>Underneath the designed operations sits the cache itself: <b>{_ODN:,} NYC Open Data datasets</b> (the whole
catalog) and <b>{len(_FRUIT):,} low-hanging fruit tables</b>: the spreadsheets and web tables agencies publish
outside Open Data, one dataset per sheet, wherever a table has more than 10 rows. All of it syncs weekly from the source, as stored,
for any kind of application.</p>
<ul>
<li><code>GET {API}/datasets</code>: the catalog. Filter with <code>kind=opendata|fruit</code>, <code>domain</code> or <code>q</code>. No key needed.</li>
<li><code>GET {API}/datasets/&lt;id&gt;/schema</code>: a JSON Schema generated from the dataset's columns. No key needed.</li>
<li><code>GET {API}/datasets/&lt;id&gt;</code>: the rows. Any column is an exact-match filter, plus <code>fields</code>, <code>order</code> (<code>-col</code> for descending), <code>limit</code> (up to 1,000) and <code>offset</code>. Datasets over 10 million rows page at any size but filter only on their sorted column; anything else answers 400 with what is possible. <code>bbox=minLon,minLat,maxLon,maxLat</code> and <code>near=lat,lon&amp;radius=</code> (meters, up to 2,000; nearest first, with <code>distance_m</code>) work on any dataset with a geometry or latitude/longitude column.</li>
</ul>
<pre>curl -H "x-api-key: $KEY" "{API}/datasets/fruit.brooklynbp.2026-borough-board-cumulative-attendance-june-2026?limit=3"</pre>
<p>The contract: <a href="/api/datasets.yaml">datasets.yaml</a> (OpenAPI 3.1).</p>
<p class="muted small">{_findings_line()}</p>
<p class="muted small">Open Data ids are the Socrata ids (<code>xxxx-xxxx</code>). Fruit ids are <code>fruit.&lt;agency&gt;.&lt;table&gt;</code>, and each agency's <b>Live API</b> tab lists its own. A source that stops answering stays listed as a finding.</p>

<h2>Agencies</h2>
<p class="muted small">Each agency page has a <b>Live API</b> tab listing every route, its source datasets and a tested example.</p>
<div class="tablewrap"><table><thead><tr><th>Agency</th><th>Base path</th><th>Operations</th><th>Fully bound</th></tr></thead><tbody>{rows}</tbody></table></div>
</div>
<div id="footer"></div>
<script src="/assets/app.js"></script>
<script>document.getElementById("nav").innerHTML=navBar();document.getElementById("footer").innerHTML=footer();</script>
</body>
</html>
"""


def page(d, ids):
    did, c = d["id"], d["counts"]
    title = f"{d['short']} — NYC Exploration"
    desc = f"{d['agency']}: {d['tagline']}"
    url = f"{SITE}/{did}/"

    stats = "".join(f'<div class="stat"><b>{b}</b><span>{s}</span></div>' for b, s in [
        (c["fruit"], "fruit items"), (f"{c['opendata']:,}", "Open Data assets"),
        (c["schemas"], "JSON Schemas"), (c["openapiOps"], "API operations"), (c["mcpTools"], "MCP tools")])

    # overview
    sister = ('<div class="callout" style="margin-bottom:1.4em"><b>Sister site: <a href="https://cuny.apievangelist.com/">CUNY Exploration</a>.</b> '
              'A design-first API for each of CUNY\'s 26 colleges and schools plus the Central Office, bound to the NY State open data portal, '
              'Academic Works and college WordPress APIs, with shared schemas and Agent Skills.</div>') if did == "cuny" else ""
    overview = (
        sister + "<h3>Headline findings</h3><ol>" +
        "".join(f'<li style="margin:.4em 0">{e(f)}</li>' for f in d.get("findings", [])) + "</ol>"
        '<h3 style="margin-top:1.4em">Entities → schemas</h3>'
        f'<p class="muted small">The reverse-engineered object model. Net-new write resource: <span class="badge write">{e(d.get("netnew"))}</span></p><p>' +
        " ".join(f'<a class="badge neutral" style="margin:3px;display:inline-block" href="{e(s["file"])}">{e(s["title"])}</a>'
                 for s in d.get("schemas", []) if not s.get("shared")) + "</p>")

    # fruit
    fruit = (load(d["files"]["fruit"]) or {}).get("fruit", [])
    frows = []
    for it in fruit:
        cov = coverage_of(it)
        m = it.get("opendata_match")
        extra = f'<br><span class="muted small">{e("; ".join(m[:2]))}</span>' if isinstance(m, list) and m else ""
        link = f' <a href="{e(it["url"])}" title="source">↗</a>' if it.get("url") else ""
        rows = it.get("confirmed_rows")
        frows.append(
            f'<tr data-cov="{cov}"><td>{e(it.get("name"))}{link}</td>'
            f'<td>{"<code>"+e(it["entity"])+"</code>" if it.get("entity") else ""}</td>'
            f'<td>{e(it.get("type"))}</td><td>{f"{rows:,}" if isinstance(rows, int) else ""}</td>'
            f'<td>{COV[cov]}{extra}</td></tr>')
    fruit_html = (
        '<div class="toolbar"><input data-filter="ftable" placeholder="Filter by name, entity, type…">'
        '<select data-cov="ftable"><option value="">All coverage</option><option value="twin">Open Data twin</option>'
        '<option value="partial">Partial</option><option value="gap">Gap / net-new</option></select>'
        f'<span class="count-pill" data-count="ftable">{len(frows)} / {len(frows)}</span></div>'
        '<div class="tablewrap"><table id="ftable"><thead><tr><th>Resource</th><th>Entity</th><th>Type</th><th>Rows</th><th>Open Data</th></tr></thead><tbody>'
        + "".join(frows) + "</tbody></table></div>")

    # apis & tech
    apis = (
        "<h3>APIs observed while crawling</h3>"
        '<div class="tablewrap"><table><thead><tr><th>Endpoint</th><th>Type</th><th>Owner</th><th>Public?</th><th>Notes</th></tr></thead><tbody>' +
        "".join(f'<tr><td><code>{e(a.get("endpoint"))}</code></td><td>{e(a.get("type"))}</td><td>{e(a.get("owner"))}</td>'
                f'<td>{public_badge(a.get("public"))}</td><td class="muted small">{e(a.get("note"))}</td></tr>'
                for a in d.get("apis_observed") or []) +
        '</tbody></table></div><p style="margin-top:1em">'
        f'<a class="btn sec" href="/docs.html?d={e(did)}&amp;f=tech-stack.md">Full technology &amp; vendor inventory →</a> '
        f'<a class="btn sec" href="/docs.html?d={e(did)}&amp;f=apis-observed.md">APIs-observed writeup →</a></p>')

    # open data
    od = load(d["files"]["opendata"]) if d["files"].get("opendata") else None
    if isinstance(od, list) and od:
        od = sorted(od, key=lambda x: -(x.get("page_views") or 0))
        od_html = (
            f'<p class="muted small">{len(od)} assets attributed to this agency on NYC Open Data, pulled via the Socrata Discovery API. Sorted by views.</p>'
            f'<div class="toolbar"><input data-filter="odtable" placeholder="Filter datasets…"><span class="count-pill" data-count="odtable">{len(od)} / {len(od)}</span></div>'
            '<div class="tablewrap"><table id="odtable"><thead><tr><th>Dataset</th><th>Type</th><th>Cols</th><th>Views</th></tr></thead><tbody>' +
            "".join(f'<tr><td><a href="{e(x.get("permalink"))}">{e(x.get("name"))}</a></td>'
                    f'<td><span class="badge neutral">{e(x.get("type"))}</span></td>'
                    f'<td>{len(x.get("columns") or [])}</td><td>{(x.get("page_views") or 0):,}</td></tr>' for x in od) +
            "</tbody></table></div>")
    else:
        od_html = "<p class='muted'>No Open Data assets are attributed to this agency.</p>"

    # schemas
    schemas = (
        '<ul class="schema-list">' +
        "".join(f'<li><a href="{e(s["file"])}">{e(s["title"])}</a>{" <span class=\"badge neutral\">shared</span>" if s.get("shared") else ""}'
                f'{"<br><span class=\"muted small\">"+e(s["desc"])+"</span>" if s.get("desc") else ""}</li>' for s in d.get("schemas", [])) +
        '</ul><p class="muted small">Individual JSON Schema (2020-12) files. The OpenAPI <code>$ref</code>s these.</p>')

    # openapi
    ops = d.get("openapiOps") or []
    oa = d["files"].get("openapi") or ""
    api = (
        f'<p class="muted small">{len(ops)} operations across {len({o["path"] for o in ops})} paths. Contract: <code>{e(oa)}</code> '
        f'<a href="{e(oa)}">view raw YAML →</a></p>'
        '<div class="tablewrap"><table><thead><tr><th>Method</th><th>Path</th><th>Operation</th><th>Summary</th></tr></thead><tbody>' +
        "".join(f'<tr><td><span class="badge {"write" if o.get("write") else "neutral"}">{e(o["method"])}</span></td>'
                f'<td><code>{e(o["path"])}</code></td><td class="small">{e(o.get("op"))}</td><td class="muted small">{e(o.get("summary"))}</td></tr>'
                for o in ops) + "</tbody></table></div>")

    # live API: the routes the query Lambda serves for this domain, with a tested example each
    live = live_api(did)

    # mcp
    tools = d.get("mcpTools") or []
    mf = d["files"].get("mcp") or ""
    mcp = (
        f'<p class="muted small">{len(tools)} agent tools. Design artifact (not deployed): <code>{e(mf)}</code> '
        f'<a href="{e(mf)}">view raw JSON →</a>. Each tool maps to an OpenAPI operation and <code>$ref</code>s the same object schemas.</p>'
        '<div class="grid cols-2">' +
        "".join(f'<div class="card"><h3 style="font-size:1rem;margin-bottom:.2em"><code>{e(t["name"])}</code> '
                f'{"<span class=\"badge write\">write</span>" if t.get("write") else "<span class=\"badge ok\">read</span>"}</h3>'
                f'<p class="muted small" style="margin:0">{e(t.get("desc"))}</p></div>' for t in tools) + "</div>")

    # docs
    docs = (
        '<p class="muted small">Full narrative writeups, rendered from the repo markdown.</p><div class="grid cols-2">' +
        "".join(f'<a class="card" href="/docs.html?d={e(did)}&amp;f={e(f)}"><h3 style="font-size:1rem;margin:0"><code>{e(f)}</code></h3></a>'
                for f in (d["files"].get("docs") or []) + ["README.md"]) + "</div>")

    tabs = [("overview", "Overview", overview), ("fruit", "Fruit index", fruit_html), ("apis", "APIs &amp; tech", apis),
            ("opendata", "Open Data", od_html), ("schemas", "Schemas", schemas), ("api", "OpenAPI", api),
            ("live", "Live API", live),
            ("mcp", "MCP tools", mcp), ("docs", "Documents", docs)]
    # every pane is in the HTML; without JS they all show, one after another, each under its heading
    panes = "".join(f'<section class="tabpane{" active" if i == 0 else ""}" id="{k}"><h2 class="pane-h">{lbl}</h2>{body}</section>'
                    for i, (k, lbl, body) in enumerate(tabs))
    tabbar = "".join(f'<a href="#{k}" data-t="{k}" class="{"active" if i == 0 else ""}">{lbl}</a>' for i, (k, lbl, _) in enumerate(tabs))

    i = ids.index(did)
    prev_d, next_d = ids[i - 1], ids[(i + 1) % len(ids)]
    ld = {"@context": "https://schema.org", "@type": "GovernmentOrganization", "name": d["agency"],
          "alternateName": d["short"], "description": d["tagline"], "url": url}

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Ccircle cx='50' cy='50' r='46' fill='%233098d8'/%3E%3C/svg%3E">
<link rel="stylesheet" href="/assets/style.css">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="NYC — Digital Exploration">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{IMG}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{IMG}">
<script type="application/ld+json">{json.dumps(ld)}</script>
<style>
.js .tabpane .pane-h{{display:none}}
html:not(.js) .tabpane{{display:block!important;margin-bottom:2.5em}}
.dnav{{display:flex;justify-content:space-between;gap:1em;margin:2.5em 0 1em}}
</style>
<script>document.documentElement.classList.add("js")</script>
</head>
<body>
<div id="nav"></div>
<div class="dhead"><div class="wrap">
  <p class="muted small" style="margin:0 0 .8em"><a href="/#domains">← All {len(ids)} domains</a></p>
  <span class="verb" style="background:{e(d['accent'])}">{e(d['verb'])}</span>
  <h1>{e(d['short'])}</h1>
  <div class="dom">{e(did)} · {e(d['platform'])} · {e(d['agency'])}</div>
  <p class="muted" style="max-width:70ch;margin-top:.6em">{e(d['tagline'])}</p>
  <div class="stats" style="margin-top:18px">{stats}</div>
</div></div>
<div class="wrap">
  <nav class="tabs">{tabbar}</nav>
  <div id="panes">{panes}</div>
  <div class="dnav muted small"><a href="/{e(prev_d)}/">← previous domain</a><a href="/{e(next_d)}/">next domain →</a></div>
</div>
<div id="footer"></div>
<script src="/assets/app.js"></script>
<script>
document.getElementById("nav").innerHTML=navBar();
document.getElementById("footer").innerHTML=footer();
(function(){{
  const tabs=[...document.querySelectorAll(".tabs a")];
  function show(t){{
    if(!document.getElementById(t)) t="overview";
    tabs.forEach(a=>a.classList.toggle("active",a.dataset.t===t));
    document.querySelectorAll(".tabpane").forEach(p=>p.classList.toggle("active",p.id===t));
  }}
  tabs.forEach(a=>a.onclick=ev=>{{ev.preventDefault();history.replaceState(null,"","#"+a.dataset.t);show(a.dataset.t);}});
  show(location.hash.slice(1));
  // filters over the static rows
  document.querySelectorAll("[data-filter]").forEach(inp=>{{
    const id=inp.dataset.filter, sel=document.querySelector('[data-cov="'+id+'"]'), pill=document.querySelector('[data-count="'+id+'"]');
    const rows=[...document.querySelectorAll("#"+id+" tbody tr")];
    function apply(){{
      const q=inp.value.toLowerCase(), cv=sel?sel.value:""; let n=0;
      rows.forEach(r=>{{const ok=(!cv||r.dataset.cov===cv)&&(!q||r.textContent.toLowerCase().includes(q));r.style.display=ok?"":"none";n+=ok;}});
      pill.textContent=n+" / "+rows.length;
    }}
    inp.oninput=apply; if(sel) sel.onchange=apply;
  }});
}})();
</script>
</body>
</html>
"""


def main():
    m = load("data/manifest.json")
    doms = m["domains"]
    ids = [d["id"] for d in doms]
    for d in doms:
        with open(os.path.join(d["id"], "index.html"), "w") as f:
            f.write(page(d, ids))

    os.makedirs("api", exist_ok=True)
    with open("api/index.html", "w") as f:
        f.write(api_page(doms))

    # sitemap: root pages + every domain page
    roots = sorted(f for f in os.listdir(".") if f.endswith(".html") and f != "domain.html")
    urls = [f"{SITE}/" if f == "index.html" else f"{SITE}/{f}" for f in roots] + [f"{SITE}/api/"] + [f"{SITE}/{i}/" for i in ids]
    blog = (load("data/blog.json") or {}).get("posts")
    if isinstance(blog, list):
        urls += [f"{SITE}/blog/{p['slug']}.html" for p in blog if isinstance(p, dict) and p.get("slug")]
    with open("sitemap.xml", "w") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
        f.writelines(f"  <url><loc>{e(u)}</loc></url>\n" for u in urls)
        f.write("</urlset>\n")
    with open("robots.txt", "w") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    print(f"wrote {len(doms)} domain pages, sitemap.xml with {len(urls)} URLs")


if __name__ == "__main__":
    main()
