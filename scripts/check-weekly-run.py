#!/usr/bin/env python3
"""Monday check of the Sunday mirror run. Nothing else looks at a run after it ends: on Dec 29 2026
five 100M-row tables turned out never to have loaded, found only because Kin asked.

Reads the newest weekly run log in s3://<bucket>/_log/runs/ and reports:
  - the run: start, end, hours, counts by status;
  - failed and held datasets, with their errors;
  - datasets on the mirror list that the run never touched, or that have no current.json (never loaded);
  - Open Data datasets that are live in the catalog but not on the mirror list (new since the last
    catalog build, or dropped because their row count timed out);
  - fruit sources served from the relay copy;
  - total mirror size.
Writes the report to ~/Library/Logs/nyc-weekly-check/<date>.md and posts a macOS notification
(saying "OK" or naming the problems). Exit code 1 when there are problems.
launchd net.kinlane.nyc-weekly-check runs it Mondays. Uses the apievangelist-keys AWS profile."""
import collections, datetime as dt, json, os, subprocess, sys, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUCKET = "nyc-api-mirror-007596076917"
import boto3  # noqa: E402

s3 = boto3.Session(profile_name=os.environ.get("AWS_PROFILE", "apievangelist-keys")).client("s3", region_name="us-east-1")

# every object once: run logs, current.json per dataset, total size
logs, current, size, objects = [], set(), 0, 0
for page in s3.get_paginator("list_objects_v2").paginate(Bucket=BUCKET):
    for o in page.get("Contents", []):
        k = o["Key"]; size += o["Size"]; objects += 1
        if k.startswith("_log/runs/") and k.endswith(".jsonl"):
            logs.append(k)
        elif k.endswith("/current.json"):
            current.add(k[:-len("/current.json")])
# the weekly run: a scheduled run starts on a Sunday at 06:0x UTC and is not a shard/one-off
weekly = sorted(k for k in logs if "shard" not in k and
                dt.datetime.strptime(k[10:20], "%Y-%m-%d").weekday() == 6 and k[21:23] == "06")
if not weekly:
    sys.exit("no weekly run log found")
key = weekly[-1]
recs = []
for line in s3.get_object(Bucket=BUCKET, Key=key)["Body"].read().decode("utf-8", "replace").splitlines():
    try:
        x = json.loads(line)
    except ValueError:
        continue
    if "dataset" in x and "status" in x:
        recs.append(x)
status = collections.Counter(x["status"] for x in recs)
seen = {x["dataset"] for x in recs}
bad = [x for x in recs if x["status"] in ("failed", "held")]
relay = [x["dataset"] for x in recs if x.get("relay")]
start = min((x.get("startedAt") or "~") for x in recs)
end = max((x.get("finishedAt") or "") for x in recs)
hours = (dt.datetime.fromisoformat(end) - dt.datetime.fromisoformat(start)).total_seconds() / 3600 if end else None

mirror = json.load(open(os.path.join(ROOT, "data", "mirror-datasets.json")))["datasets"]
mirror_ids = {d["id"] for d in mirror}
fruit = [d["id"] for d in json.load(open(os.path.join(ROOT, "data", "fruit-datasets.json")))["datasets"]]
untouched = sorted(mirror_ids - seen)
never = sorted(i for i in mirror_ids | set(fruit) if i not in current)

# the live Open Data catalog against the mirror list
live, off = {}, 0
while True:
    u = f"https://api.us.socrata.com/api/catalog/v1?domains=data.cityofnewyork.us&only=dataset&limit=1000&offset={off}"
    r = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "nyc.apievangelist.com weekly check"}), timeout=120))["results"]
    live.update({x["resource"]["id"]: x["resource"]["name"] for x in r})
    off += 1000
    if len(r) < 1000:
        break
missing = sorted(set(live) - mirror_ids)

problems = []
age = (dt.date.today() - dt.date.fromisoformat(key[10:20])).days
if age > 3:  # the newest weekly log is last week's: this week's run did not start or has not finished
    problems.append(f"no weekly run log since {key[10:20]} ({age} days)")
if bad: problems.append(f"{len(bad)} failed/held")
if untouched: problems.append(f"{len(untouched)} on the list but not in the run")
if never: problems.append(f"{len(never)} never loaded")
if missing: problems.append(f"{len(missing)} Open Data datasets not on the mirror list")

today = dt.date.today().isoformat()
out = [f"# NYC mirror weekly check — {today}", "",
       f"Run `{key}`: {start} → {end or 'unfinished'}" + (f" ({hours:.1f} h)" if hours else ""), "",
       "Status: " + ", ".join(f"{k} {v:,}" for k, v in status.most_common()) + f" — {len(recs):,} datasets", "",
       f"Mirror: {size / 1e9:.1f} GB in {objects:,} objects. Relay copies used: {len(relay)}" + (f" ({', '.join(relay)})" if relay else ""), "",
       "**" + ("OK — nothing to look at" if not problems else "Problems: " + "; ".join(problems)) + "**", ""]
if bad:
    out += ["## Failed / held", ""] + [f"- `{x['dataset']}` {x['status']}: {str(x.get('error', ''))[:200]}" for x in bad] + [""]
if untouched:
    out += ["## On the mirror list, not in the run", ""] + [f"- `{i}`" for i in untouched[:100]] + [""]
if never:
    out += ["## Never loaded (no current.json)", ""] + [f"- `{i}`" for i in never[:100]] + [""]
if missing:
    out += ["## Live on Open Data, not on the mirror list", "",
            "New since the catalog was built, or dropped (row count null). Rebuild with "
            "`scripts/build-opendata-catalog.py` then `scripts/build-mirror-list.py` and deploy.", ""]
    out += [f"- `{i}` {live[i]}" for i in missing[:100]] + [""]
d = os.path.expanduser("~/Library/Logs/nyc-weekly-check"); os.makedirs(d, exist_ok=True)
path = os.path.join(d, f"{today}.md")
open(path, "w").write("\n".join(out))
print("\n".join(out))
msg = "OK: " + ", ".join(f"{k} {v:,}" for k, v in status.most_common(3)) if not problems else "; ".join(problems)
subprocess.run(["osascript", "-e", f'display notification "{msg}" with title "NYC mirror weekly check"'], check=False)
sys.exit(1 if problems else 0)
