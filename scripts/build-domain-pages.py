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


def page(d, ids):
    did, c = d["id"], d["counts"]
    title = f"{d['short']} — NYC Modernization"
    desc = f"{d['agency']}: {d['tagline']}"
    url = f"{SITE}/{did}/"

    stats = "".join(f'<div class="stat"><b>{b}</b><span>{s}</span></div>' for b, s in [
        (c["fruit"], "fruit items"), (f"{c['opendata']:,}", "Open Data assets"),
        (c["schemas"], "JSON Schemas"), (c["openapiOps"], "API operations"), (c["mcpTools"], "MCP tools")])

    # overview
    overview = (
        "<h3>Headline findings</h3><ol>" +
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
<meta property="og:site_name" content="NYC — Digital Modernization">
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

    # sitemap: root pages + every domain page
    roots = sorted(f for f in os.listdir(".") if f.endswith(".html") and f != "domain.html")
    urls = [f"{SITE}/" if f == "index.html" else f"{SITE}/{f}" for f in roots] + [f"{SITE}/{i}/" for i in ids]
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
