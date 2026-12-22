#!/usr/bin/env bash
# Deploy the NYC API stacks. Reads AWS credentials from ~/Github/.env (never printed).
#   infra/deploy.sh diff | deploy | sync-now [dataset,dataset]
set -euo pipefail
cd "$(dirname "$0")"
ENV_FILE="${ENV_FILE:-$HOME/Github/.env}"
get() { grep -E "^$1=" "$ENV_FILE" | head -1 | cut -d= -f2- | sed -e 's/^"//' -e 's/"$//'; }
export AWS_ACCESS_KEY_ID="$(get AWS_KEY)" AWS_SECRET_ACCESS_KEY="$(get AWS_SECRET)"
export AWS_DEFAULT_REGION=us-east-1 AWS_REGION=us-east-1
export NYC_LINE_IDENTITY_SECRET="$(get NYC_LINE_IDENTITY_SECRET)" NYC_HUB_KEYS_TOKEN="$(get NYC_HUB_KEYS_TOKEN)" NYC_KEYS_COOKIE_SECRET="$(get NYC_KEYS_COOKIE_SECRET)"
for v in NYC_LINE_IDENTITY_SECRET NYC_HUB_KEYS_TOKEN NYC_KEYS_COOKIE_SECRET; do
  [ -n "${!v}" ] || { echo "$v is empty in $ENV_FILE" >&2; exit 1; }
done

python3 ../scripts/build-mirror-list.py
python3 ../scripts/build-api-routes.py
# Query Lambda bundle: handler + routes + duckdb for linux arm64 / python 3.12
rm -rf api-build && mkdir -p api-build
cp api/handler.py api/keys.py api/routes.json api/datasets.json api-build/
uv pip install -q --target api-build --python-platform aarch64-manylinux_2_28 --python-version 3.12 --only-binary=:all: 'duckdb==1.4.*'
case "${1:-diff}" in
  diff)   npx cdk diff NycApiMirrorStack 2>&1 | sed -E "s/(${NYC_LINE_IDENTITY_SECRET}|${NYC_HUB_KEYS_TOKEN}|${NYC_KEYS_COOKIE_SECRET})/<redacted>/g" ;;
  deploy) npx cdk deploy NycApiMirrorStack --require-approval never 2>&1 | sed -E "s/(${NYC_LINE_IDENTITY_SECRET}|${NYC_HUB_KEYS_TOKEN}|${NYC_KEYS_COOKIE_SECRET})/<redacted>/g" ;;
  sync-now)
    # Run the weekly task once, now (optionally only some datasets).
    out() { aws cloudformation describe-stacks --stack-name NycApiMirrorStack \
            --query "Stacks[0].Outputs[?OutputKey=='$1'].OutputValue" --output text; }
    OVR='{}'
    # every id after the command, space- or comma-separated (sync.py reads ONLY=id,id)
    IDS=$(echo "${@:2}" | tr ' ' ',' | sed 's/,,*/,/g; s/^,//; s/,$//')
    [ -n "$IDS" ] && OVR="{\"containerOverrides\":[{\"name\":\"sync\",\"environment\":[{\"name\":\"ONLY\",\"value\":\"$IDS\"}]}]}"
    aws ecs run-task --cluster "$(out ClusterName)" --task-definition "$(out TaskFamily)" --launch-type FARGATE \
      --network-configuration "awsvpcConfiguration={subnets=[$(out Subnets)],assignPublicIp=ENABLED}" \
      --overrides "$OVR" --tags key=project,value=nyc-api --query 'tasks[0].taskArn' --output text ;;
  *) echo "usage: $0 diff|deploy|sync-now [ids]"; exit 1 ;;
esac
