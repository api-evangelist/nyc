#!/usr/bin/env node
// api.nyc.apievangelist.com: its own stacks in the API Evangelist account, every resource
// tagged project=nyc-api so its costs separate from APIs.io and API Evangelist.
const cdk = require('aws-cdk-lib');
const { NycMirrorStack } = require('../lib/mirror-stack');

const app = new cdk.App();
const env = { account: '007596076917', region: 'us-east-1' };

new NycMirrorStack(app, 'NycApiMirrorStack', { env, description: 'NYC API: weekly Open Data mirror + sync log' });

cdk.Tags.of(app).add('project', 'nyc-api');
cdk.Tags.of(app).add('site', 'nyc.apievangelist.com');
cdk.Tags.of(app).add('owner', 'api-evangelist');
