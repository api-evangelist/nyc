#!/usr/bin/env bash
# The NYC API line: api.nyc.apievangelist.com → CloudFront → ALB → the line (Fargate ARM) → the
# query Lambda's Function URL. Keys and plans live on hub.apievangelist.com, tenant nyc.
#
#   infra/line-deploy.sh repos     # the ECR repository (NycApiLineRepos)
#   infra/line-deploy.sh image     # ko-build the line (infra/line), push
#   infra/line-deploy.sh stack     # NycApiLineStack (needs the certificate ISSUED and the image)
#   infra/line-deploy.sh dns       # Cloudflare DNS-only CNAMEs: nyc-line-origin → ALB, api.nyc + api.cuny → CloudFront
#   infra/line-deploy.sh cert-dns  # the ACM validation records for the CloudFront certificate (every name on it)
#   infra/line-deploy.sh cuny-cert # request the certificate for api.nyc + api.cuny (once; then set CERT below)
#   infra/line-deploy.sh verify    # smoke-test api.nyc
#
# The query Lambda itself ships with infra/deploy.sh deploy (NycApiMirrorStack), which also needs
# the secrets below: it checks the line's signature and issues keys through the hub.
# Needs in ~/Github/.env: NYC_HUB_LINE_TOKEN, NYC_HUB_KEYS_TOKEN, NYC_LINE_IDENTITY_SECRET,
# NYC_LINE_ORIGIN_SECRET, NYC_KEYS_COOKIE_SECRET, CLOUDFLARE_API_EVANGELIST_KEY. Never printed.
set -euo pipefail
cd "$(dirname "$0")"
ENV_FILE="${ENV_FILE:-$HOME/Github/.env}"
get() { grep -E "^$1=" "$ENV_FILE" | head -1 | cut -d= -f2- | sed -e 's/^"//' -e 's/"$//'; }
export AWS_ACCESS_KEY_ID="$(get AWS_KEY)" AWS_SECRET_ACCESS_KEY="$(get AWS_SECRET)"
export AWS_DEFAULT_REGION=us-east-1 AWS_REGION=us-east-1
# the whole app synthesizes, so the mirror stack's secrets are needed too
for v in NYC_HUB_LINE_TOKEN NYC_LINE_IDENTITY_SECRET NYC_LINE_ORIGIN_SECRET NYC_HUB_KEYS_TOKEN NYC_KEYS_COOKIE_SECRET; do
  export "$v=$(get $v)"; [[ -n "${!v}" ]] || { echo "$v is empty in $ENV_FILE" >&2; exit 1; }
done
DOMAIN=apievangelist.com
HOST=api.nyc.$DOMAIN
CUNY_HOST=api.cuny.$DOMAIN
# *.apievangelist.com (ACM) for the ALB's origin name; CloudFront's certificate must cover every
# name it answers: api.nyc and api.cuny. CERT is api.nyc's alone until 'cuny-cert' has issued its
# replacement; put the new ARN here (CERT=) before 'stack', or CloudFront rejects api.cuny.
WILDCARD="arn:aws:acm:us-east-1:007596076917:certificate/2bd21258-fffc-42b2-99a1-dffd1388734a"
CERT="arn:aws:acm:us-east-1:007596076917:certificate/8a8c8066-f346-40c9-875b-e973f1451188"  # api.nyc + api.cuny (was 4d7bdacd..., api.nyc only)
REG="007596076917.dkr.ecr.us-east-1.amazonaws.com"
TAGS=.line-image   # the last pushed image (gitignored)
[[ -d line-tools/node_modules ]] || (cd line-tools && npm ci --no-audit --no-fund >/dev/null)
export NODE_PATH="$PWD/line-tools/node_modules"
redact(){ sed -E "s/(${NYC_HUB_LINE_TOKEN}|${NYC_LINE_IDENTITY_SECRET}|${NYC_LINE_ORIGIN_SECRET}|${NYC_HUB_KEYS_TOKEN}|${NYC_KEYS_COOKIE_SECRET})/<redacted>/g"; }

cf(){ # cf METHOD PATH [JSON]
  local args=(-sf -X "$1" "https://api.cloudflare.com/client/v4$2" -H "Authorization: Bearer $(get CLOUDFLARE_API_EVANGELIST_KEY)" -H 'content-type: application/json')
  [[ -n "${3:-}" ]] && args+=(--data "$3")
  curl "${args[@]}"
}
cname(){ # cname NAME TARGET: DNS only (grey cloud); orange gives CloudFront 403s
  local zone id body
  zone=$(cf GET "/zones?name=$DOMAIN" | python3 -c 'import json,sys;print(json.load(sys.stdin)["result"][0]["id"])')
  id=$(cf GET "/zones/$zone/dns_records?name=$1.$DOMAIN" | python3 -c 'import json,sys;r=json.load(sys.stdin)["result"];print(r[0]["id"] if r else "")')
  body="{\"type\":\"CNAME\",\"name\":\"$1\",\"content\":\"$2\",\"proxied\":false,\"ttl\":300}"
  if [[ -n "$id" ]]; then cf PUT "/zones/$zone/dns_records/$id" "$body" >/dev/null; else cf POST "/zones/$zone/dns_records" "$body" >/dev/null; fi
  echo "  $1.$DOMAIN → $2 (DNS only)"
}
stack_output(){ node -e '
  const {CloudFormationClient,DescribeStacksCommand}=require("@aws-sdk/client-cloudformation");
  new CloudFormationClient({}).send(new DescribeStacksCommand({StackName:process.argv[1]}))
    .then(r=>console.log(r.Stacks[0].Outputs.find(o=>o.OutputKey===process.argv[2]).OutputValue));' "$1" "$2"; }

case "${1:-}" in
  repos) npx cdk deploy --require-approval never NycApiLineRepos ;;
  image)
    command -v ko >/dev/null || { echo "brew install ko" >&2; exit 1; }
    export DOCKER_CONFIG="$PWD/.ko-docker"; mkdir -p "$DOCKER_CONFIG"; echo '{}' > "$DOCKER_CONFIG/config.json"
    node -e '
      const {ECRClient,GetAuthorizationTokenCommand}=require("@aws-sdk/client-ecr");
      new ECRClient({}).send(new GetAuthorizationTokenCommand({})).then(r=>process.stdout.write(Buffer.from(r.authorizationData[0].authorizationToken,"base64").toString().split(":")[1]));' \
      | ko login "$REG" --username AWS --password-stdin
    LINE_IMAGE=$(cd line && KO_DOCKER_REPO="$REG/nyc-api-line" ko build --bare --platform=linux/arm64 .)
    printf 'LINE_IMAGE=%s\n' "$LINE_IMAGE" > "$TAGS"; cat "$TAGS" ;;
  stack|diff)
    [[ -f "$TAGS" ]] || { echo "no image yet: run '$0 image' first" >&2; exit 1; }
    # shellcheck disable=SC1090
    source "$TAGS"
    upstream=$(stack_output NycApiMirrorStack QueryUrl | sed 's#/$##')
    CTX=(-c lineEnabled=1 -c "lineImage=$LINE_IMAGE" -c "lineCert=$CERT" -c "originCert=$WILDCARD" -c "lineUpstream=$upstream")
    if [[ $1 == diff ]]; then npx cdk diff "${CTX[@]}" NycApiLineStack 2>&1 | redact
    else npx cdk deploy --require-approval never "${CTX[@]}" NycApiLineStack 2>&1 | redact; fi ;;
  dns)
    cname nyc-line-origin "$(stack_output NycApiLineStack AlbDns)"
    cname api.nyc "$(stack_output NycApiLineStack DistributionDomain)"
    cname api.cuny "$(stack_output NycApiLineStack DistributionDomain)" ;;
  cuny-cert)
    node -e '
      const {ACMClient,RequestCertificateCommand}=require("@aws-sdk/client-acm");
      new ACMClient({}).send(new RequestCertificateCommand({DomainName:process.argv[1],SubjectAlternativeNames:[process.argv[1],process.argv[2]],
        ValidationMethod:"DNS",Tags:[{Key:"project",Value:"nyc-api"}]})).then(r=>console.log(r.CertificateArn));' "$HOST" "$CUNY_HOST" ;;
  cert-dns)
    rr=$(node -e '
      const {ACMClient,DescribeCertificateCommand}=require("@aws-sdk/client-acm");
      new ACMClient({}).send(new DescribeCertificateCommand({CertificateArn:process.argv[1]}))
        .then(r=>{for(const o of r.Certificate.DomainValidationOptions){const x=o.ResourceRecord;if(x)console.log(x.Name.replace(/\.apievangelist\.com\.$/,""),x.Value.replace(/\.$/,""));}});' "$CERT")
    while read -r name value; do [[ -n "$name" ]] && cname "$name" "$value"; done <<< "$rr" ;;
  verify)
    for u in "https://$HOST/healthz" "https://$HOST/" "https://$HOST/keys" "https://$HOST/dob/certificates-of-occupancy?limit=1"; do
      printf '%s  %s\n' "$(curl -s -o /dev/null -w '%{http_code}' "$u")" "$u"
    done
    for u in "https://$CUNY_HOST/healthz" "https://$CUNY_HOST/" "https://$CUNY_HOST/keys" "https://$CUNY_HOST/colleges/hunter/enrollment?limit=1"; do
      printf '%s  %s\n' "$(curl -s -o /dev/null -w '%{http_code}' "$u")" "$u"
    done ;;
  *) sed -n '2,15p' "$0"; exit 1 ;;
esac
