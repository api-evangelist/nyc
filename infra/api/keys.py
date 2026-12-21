"""Free API keys for api.nyc.apievangelist.com: sign in with GitHub, get a key.

Sign-in goes through the API Evangelist authorization server (api.apievangelist.com), which
signs people in with GitHub. This page is a public OAuth client there, identified by a Client
ID Metadata Document it serves itself (/keys/client.json), so nothing is registered anywhere.
The access token comes straight back from the token endpoint over TLS, so its claims are read
without checking a signature; it is used once, to learn who signed in, and never sent on.

Keys are issued by the Line hub (hub.apievangelist.com, tenant nyc) as member nyc-keys: the
hub keeps only each key's SHA-256 and the line picks the key up within a minute. One key per
person: signing in again issues a new key and revokes the old one.

Env: KEYS_HUB_TOKEN (the nyc-keys member's token), KEYS_COOKIE_SECRET (signs the sign-in
state cookie), PUBLIC_BASE.
"""
import base64, hashlib, hmac, html, json, os, secrets, time, urllib.parse, urllib.request

BASE = os.environ.get("PUBLIC_BASE", "https://api.nyc.apievangelist.com")
AS = "https://api.apievangelist.com"
AUTHORIZE, TOKEN = f"{AS}/v1/auth/authorize", f"{AS}/v1/auth/token"
RESOURCE = f"{AS}/v1"  # the token is only read here, never presented to that resource
HUB = os.environ.get("KEYS_HUB", "https://hub.apievangelist.com")
TENANT = "nyc"
CLIENT_ID = f"{BASE}/keys/client.json"
REDIRECT = f"{BASE}/keys/callback"
COOKIE = "nyc_keys_state"
PATHS = {"/keys", "/keys/client.json", "/keys/signin", "/keys/callback"}


def _b64(b):
    return base64.urlsafe_b64encode(b).rstrip(b"=").decode()


def _sign(v):
    key = os.environ["KEYS_COOKIE_SECRET"].encode()
    return v + "." + _b64(hmac.new(key, v.encode(), hashlib.sha256).digest())


def _unsign(s):
    v, _, sig = (s or "").rpartition(".")
    return v if v and hmac.compare_digest(_sign(v), s) else None


def _page(title, body, status=200, headers=None, cookies=None):
    doc = f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>{html.escape(title)} · NYC API</title>
<style>body{{font:16px/1.5 system-ui,sans-serif;max-width:40rem;margin:3rem auto;padding:0 1rem;color:#111}}
code,pre{{background:#f3f3f3;padding:.15rem .35rem;border-radius:4px}}pre{{padding:1rem;overflow:auto}}
a.button{{display:inline-block;background:#111;color:#fff;padding:.6rem 1rem;border-radius:6px;text-decoration:none}}</style>
</head><body><h1>{html.escape(title)}</h1>{body}</body></html>"""
    out = {"statusCode": status, "headers": {"content-type": "text/html; charset=utf-8", "cache-control": "no-store",
                                             **(headers or {})}, "body": doc}
    if cookies:
        out["cookies"] = cookies
    return out


def _hub(method, path, body=None):
    req = urllib.request.Request(f"{HUB}/api/v1/tenants/{TENANT}{path}", method=method,
                                 data=json.dumps(body).encode() if body is not None else None,
                                 headers={"authorization": "Bearer " + os.environ["KEYS_HUB_TOKEN"],
                                          "content-type": "application/json"})
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.loads(r.read() or b"{}")


def _issue(login):
    """A new free key for login; that login's earlier keys are revoked."""
    consumer = login.lower()
    old = []
    for lst in _hub("GET", "/consumers").get("lists", []):
        if lst.get("name") == TENANT:
            old = [k["id"] for k in lst.get("keys") or [] if k.get("consumer") == consumer and not k.get("revoked")]
    out = _hub("POST", "/consumers", {"consumer": consumer, "plan": "free"})
    for kid in old:
        try:
            _hub("DELETE", f"/consumers/keys/{kid}")
        except Exception as e:  # the new key works either way; an old one lingering is logged, not fatal
            print(json.dumps({"evt": "keys-revoke-failed", "consumer": consumer, "id": kid, "error": str(e)[:200]}))
    print(json.dumps({"evt": "keys-issued", "consumer": consumer, "id": out.get("id"), "revoked": old}))
    return out["key"], len(old)


def client_document():
    return {"statusCode": 200, "headers": {"content-type": "application/json", "cache-control": "public, max-age=300"},
            "body": json.dumps({"client_id": CLIENT_ID, "client_name": "NYC API keys", "client_uri": "https://nyc.apievangelist.com/api/",
                                "redirect_uris": [REDIRECT], "grant_types": ["authorization_code"], "response_types": ["code"],
                                "token_endpoint_auth_method": "none", "scope": "ae:read"})}


def landing():
    return _page("Get a free NYC API key", f"""
<p>The NYC API serves the operations designed for the city's agencies from a weekly mirror of
NYC Open Data. Every data call needs a key.</p>
<p><strong>Free:</strong> 1,000 calls a day, one a second.</p>
<p><a class="button" href="{BASE}/keys/signin">Sign in with GitHub</a></p>
<p>Signing in again later gives you a new key and turns the old one off.</p>
<p>Then send it as a header: <code>x-api-key: &lt;your key&gt;</code></p>""")


def signin():
    verifier, state = _b64(secrets.token_bytes(32)), _b64(secrets.token_bytes(16))
    challenge = _b64(hashlib.sha256(verifier.encode()).digest())
    q = {"response_type": "code", "client_id": CLIENT_ID, "redirect_uri": REDIRECT, "scope": "ae:read",
         "state": state, "code_challenge": challenge, "code_challenge_method": "S256", "resource": RESOURCE}
    cookie = f"{COOKIE}={_sign(state + ':' + verifier + ':' + str(int(time.time())))}; Path=/keys; Max-Age=600; HttpOnly; Secure; SameSite=Lax"
    return {"statusCode": 302, "headers": {"location": AUTHORIZE + "?" + urllib.parse.urlencode(q), "cache-control": "no-store"},
            "cookies": [cookie], "body": ""}


def callback(args, cookie_header):
    clear = [f"{COOKIE}=; Path=/keys; Max-Age=0; HttpOnly; Secure; SameSite=Lax"]
    if args.get("error"):
        return _page("Sign-in cancelled", f"<p>{html.escape(args.get('error_description') or args['error'])}</p>"
                     f'<p><a href="{BASE}/keys">Try again</a></p>', 400, cookies=clear)
    jar = dict(c.strip().split("=", 1) for c in (cookie_header or "").split(";") if "=" in c)
    raw = _unsign(jar.get(COOKIE))
    try:
        state, verifier, at = raw.split(":")
        fresh = time.time() - int(at) < 600
    except (AttributeError, ValueError):
        state, verifier, fresh = None, None, False
    if not fresh or not hmac.compare_digest(state or "", args.get("state") or "") or not args.get("code"):
        return _page("Sign-in expired", f'<p>That sign-in did not start here or took too long. <a href="{BASE}/keys/signin">Start again</a>.</p>',
                     400, cookies=clear)
    if args.get("iss") and args["iss"] != AS:
        return _page("Sign-in refused", "<p>The answer came from an unexpected issuer.</p>", 400, cookies=clear)
    form = urllib.parse.urlencode({"grant_type": "authorization_code", "code": args["code"], "redirect_uri": REDIRECT,
                                   "client_id": CLIENT_ID, "code_verifier": verifier, "resource": RESOURCE}).encode()
    try:
        with urllib.request.urlopen(urllib.request.Request(TOKEN, data=form, headers={"content-type": "application/x-www-form-urlencoded"}),
                                    timeout=15) as r:
            tok = json.loads(r.read())
        payload = tok["access_token"].split(".")[1]
        claims = json.loads(base64.urlsafe_b64decode(payload + "=" * (-len(payload) % 4)))
    except Exception as e:
        print(json.dumps({"evt": "keys-token-failed", "error": str(e)[:300]}))
        return _page("Sign-in failed", f'<p>The sign-in could not be completed. <a href="{BASE}/keys/signin">Try again</a>.</p>', 502, cookies=clear)
    login = claims.get("login") or ""
    if claims.get("iss") != AS or claims.get("client_id") != CLIENT_ID or not login:
        return _page("Sign-in refused", "<p>That token was not issued to this page.</p>", 400, cookies=clear)
    try:
        key, revoked = _issue(login)
    except Exception as e:
        print(json.dumps({"evt": "keys-issue-failed", "login": login, "error": str(e)[:300]}))
        return _page("No key this time", f'<p>The key service did not answer. <a href="{BASE}/keys/signin">Try again</a> in a minute.</p>', 502, cookies=clear)
    note = f"<p>Your earlier key{'s are' if revoked > 1 else ' is'} now turned off.</p>" if revoked else ""
    return _page(f"Your key, {login}", f"""
<p>Copy it now: it is shown once, and only its fingerprint is kept.</p>
<pre>{html.escape(key)}</pre>{note}
<p>It works within a minute. Try:</p>
<pre>curl -H 'x-api-key: {html.escape(key)}' {BASE}/dob/certificates-of-occupancy?limit=3</pre>
<p>Free plan: 1,000 calls a day, one a second. The index of every operation is at <a href="{BASE}/">{BASE}/</a>.</p>""",
                 cookies=clear)


def serve(method, path, args, headers):
    if method != "GET":
        return None
    if path == "/keys":
        return landing()
    if path == "/keys/client.json":
        return client_document()
    if path == "/keys/signin":
        return signin()
    if path == "/keys/callback":
        return callback(args, headers.get("cookie"))
    return None
