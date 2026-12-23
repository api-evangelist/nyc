#!/usr/bin/env python3
"""Relay the fruit sources whose host refuses AWS (comptroller.nyc.gov sits behind Imperva, which
403s every request from the sync's ECS task) into s3://<bucket>/_relay/fruit/<sha1(url)>.
Runs weekly on Kin's Mac before the Sunday 06:00 UTC sync (launchd net.kinlane.nyc-relay); the sync
uses a relay copy under 8 days old when the host answers 403. Public files only.
Uses the apievangelist-keys AWS profile (static keys)."""
import hashlib, json, os, sys, time, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOSTS = ("comptroller.nyc.gov",)
BUCKET = "nyc-api-mirror-007596076917"
sys.path.insert(0, os.path.join(ROOT, "infra", "sync"))
import fruit  # noqa: E402

import boto3  # noqa: E402

urls = sorted({d["url"] for d in json.load(open(os.path.join(ROOT, "data", "fruit-datasets.json")))["datasets"]
               if any(h in d.get("url", "") for h in HOSTS)})
s3 = boto3.Session(profile_name=os.environ.get("AWS_PROFILE", "apievangelist-keys")).client("s3", region_name="us-east-1")
ok = bad = 0
for u in urls:
    try:
        blob, ctype = fruit.fetch(u)
        s3.put_object(Bucket=BUCKET, Key="_relay/fruit/" + hashlib.sha1(u.encode()).hexdigest(), Body=blob,
                      ContentType=ctype or "application/octet-stream", Metadata={"source": u[:1000]})
        ok += 1
    except Exception as ex:
        bad += 1
        print(f"failed {u}: {type(ex).__name__}: {ex}")
    time.sleep(2)
print(time.strftime("%Y-%m-%d %H:%M"), f"relayed {ok} of {len(urls)} ({bad} failed)")
