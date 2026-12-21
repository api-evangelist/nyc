#!/usr/bin/env node
// api.nyc.apievangelist.com: its own stacks in the API Evangelist account, every resource
// tagged project=nyc-api so its costs separate from APIs.io and API Evangelist.
const cdk = require('aws-cdk-lib');
const { NycMirrorStack } = require('../lib/mirror-stack');
const { NycLineStack, NycLineReposStack } = require('../lib/line-stack');

const app = new cdk.App();
const env = { account: '007596076917', region: 'us-east-1' };

new NycMirrorStack(app, 'NycApiMirrorStack', {
  env, description: 'NYC API: weekly Open Data mirror + sync log',
  // the query Lambda checks the line's signature and issues keys through the hub (infra/api/keys.py)
  identitySecret: process.env.NYC_LINE_IDENTITY_SECRET,
  keysHubToken: process.env.NYC_HUB_KEYS_TOKEN,
  keysCookieSecret: process.env.NYC_KEYS_COOKIE_SECRET,
});

// api.nyc.apievangelist.com: the line in front of the query Lambda (infra/line-deploy.sh)
new NycLineReposStack(app, 'NycApiLineRepos', { env, description: 'NYC API: the line image repository' });
if (app.node.tryGetContext('lineEnabled')) {
  new NycLineStack(app, 'NycApiLineStack', {
    env, description: 'NYC API: api.nyc.apievangelist.com → its line (keys, plans, metering) → the query Lambda',
    lineImage: app.node.tryGetContext('lineImage'),
    lineCert: app.node.tryGetContext('lineCert'),
    originCert: app.node.tryGetContext('originCert'),
    upstream: app.node.tryGetContext('lineUpstream'),
    originSecret: process.env.NYC_LINE_ORIGIN_SECRET,
    identitySecret: process.env.NYC_LINE_IDENTITY_SECRET,
    hubLineToken: process.env.NYC_HUB_LINE_TOKEN,
  });
}

cdk.Tags.of(app).add('project', 'nyc-api');
cdk.Tags.of(app).add('site', 'nyc.apievangelist.com');
cdk.Tags.of(app).add('owner', 'api-evangelist');
