// The NYC API line: api.nyc.apievangelist.com, phase 4 of API-PLAN.md.
// Also api.cuny.apievangelist.com: the same line and data, where a CloudFront Function maps
// api.cuny/<path> to /cuny/<path>, so CUNY gets its own address with nothing new to run.
//
//   api.nyc.<root> → CloudFront (WAF) → ALB (answers CloudFront only) → the line, Fargate ARM
//   → the query Lambda's Function URL (NycApiMirrorStack), which answers only what the line signed.
//
// The line (infra/line) carries auth (keys from hub.apievangelist.com tenant nyc, plans free and
// anonymous), rate limits and metering. Its own Fargate service, ALB and distribution, not the API
// Evangelist line's, so its costs separate under project=nyc-api. Images are built with ko
// (infra/line-deploy.sh image), not Docker. Same shape as apievangelist-aws lib/line-stack.js.
const cdk = require('aws-cdk-lib');
const ec2 = require('aws-cdk-lib/aws-ec2');
const ecs = require('aws-cdk-lib/aws-ecs');
const ecr = require('aws-cdk-lib/aws-ecr');
const elbv2 = require('aws-cdk-lib/aws-elasticloadbalancingv2');
const acm = require('aws-cdk-lib/aws-certificatemanager');
const cloudfront = require('aws-cdk-lib/aws-cloudfront');
const origins = require('aws-cdk-lib/aws-cloudfront-origins');
const wafv2 = require('aws-cdk-lib/aws-wafv2');
const logs = require('aws-cdk-lib/aws-logs');

class NycLineReposStack extends cdk.Stack {
  constructor(scope, id, props) {
    super(scope, id, props);
    new ecr.Repository(this, 'LineRepo', {
      repositoryName: 'nyc-api-line',
      removalPolicy: cdk.RemovalPolicy.RETAIN,
      lifecycleRules: [{ maxImageCount: 10 }],
    });
  }
}

class NycLineStack extends cdk.Stack {
  /**
   * @param {cdk.StackProps & {lineImage: string, lineCert: string, originCert: string,
   *   upstream: string, originSecret: string, identitySecret: string, hubLineToken: string}} props
   */
  constructor(scope, id, props) {
    super(scope, id, props);
    const { lineImage, lineCert, originCert, upstream, originSecret, identitySecret, hubLineToken } = props;
    for (const [k, v] of Object.entries({ lineImage, lineCert, originCert, upstream, originSecret, identitySecret, hubLineToken })) {
      if (!v) throw new Error(`NycLineStack: ${k} is required`);
    }
    const host = 'api.nyc.apievangelist.com';
    const cunyHost = 'api.cuny.apievangelist.com';
    const originHost = 'nyc-line-origin.apievangelist.com';

    const m = /^[^/]+\/([^@:]+)[@:](.+)$/.exec(lineImage);
    if (!m) throw new Error(`NycLineStack: ${lineImage} is not <registry>/<repo>@<digest>`);
    const image = ecs.ContainerImage.fromEcrRepository(ecr.Repository.fromRepositoryName(this, 'Repo', m[1]), m[2]);

    const vpc = ec2.Vpc.fromLookup(this, 'Vpc', { isDefault: true });
    const cluster = new ecs.Cluster(this, 'Cluster', { vpc, clusterName: 'nyc-api-line' });
    // Two AZs: each AZ an internet-facing ALB spans holds a public IPv4 ($3.60/mo); two is the minimum.
    const public_ = { subnetType: ec2.SubnetType.PUBLIC, availabilityZones: vpc.availabilityZones.slice(0, 2) };

    const task = new ecs.FargateTaskDefinition(this, 'LineTask', {
      cpu: 256, memoryLimitMiB: 512,
      runtimePlatform: { cpuArchitecture: ecs.CpuArchitecture.ARM64, operatingSystemFamily: ecs.OperatingSystemFamily.LINUX },
    });
    task.addContainer('line', {
      image,
      environment: {
        LINE_UPSTREAM: upstream,
        LINE_HUB: 'https://hub.apievangelist.com',
        LINE_HUB_TOKEN: hubLineToken,
        LINE_IDENTITY_SECRET: identitySecret,
      },
      logging: ecs.LogDrivers.awsLogs({ streamPrefix: 'line', logRetention: logs.RetentionDays.THREE_MONTHS }),
      portMappings: [{ containerPort: 8080 }],
    });
    const svc = new ecs.FargateService(this, 'LineService', {
      cluster, taskDefinition: task, desiredCount: 1, assignPublicIp: true, vpcSubnets: public_,
      circuitBreaker: { rollback: true },
    });

    const cert = acm.Certificate.fromCertificateArn(this, 'OriginCert', originCert);
    const alb = new elbv2.ApplicationLoadBalancer(this, 'Alb', { vpc, internetFacing: true, vpcSubnets: public_ });
    const listener = alb.addListener('Https', {
      port: 443, certificates: [cert],
      defaultAction: elbv2.ListenerAction.fixedResponse(403, { contentType: 'text/plain', messageBody: 'forbidden' }),
    });
    listener.addTargets('Line', {
      priority: 10,
      conditions: [elbv2.ListenerCondition.httpHeader('x-origin-secret', [originSecret]),
                   elbv2.ListenerCondition.hostHeaders([host, cunyHost])],
      port: 8080, protocol: elbv2.ApplicationProtocol.HTTP, targets: [svc],
      healthCheck: { path: '/healthz', healthyHttpCodes: '200' },
      deregistrationDelay: cdk.Duration.seconds(15),
    });

    const webAcl = new wafv2.CfnWebACL(this, 'WebAcl', {
      scope: 'CLOUDFRONT',
      defaultAction: { allow: {} },
      visibilityConfig: { cloudWatchMetricsEnabled: true, sampledRequestsEnabled: true, metricName: 'nycApiLineWebAcl' },
      rules: [{
        name: 'RateLimitPerIp', priority: 1, action: { block: {} },
        statement: { rateBasedStatement: { limit: 3000, aggregateKeyType: 'IP' } },
        visibilityConfig: { cloudWatchMetricsEnabled: true, sampledRequestsEnabled: true, metricName: 'nycApiLineRateLimit' },
      }],
    });
    // api.cuny/<path> → /cuny/<path>. Key sign-up, health and the sync log stay shared and
    // unprefixed; a path already under /cuny is left alone. api.nyc requests pass through untouched.
    const cunyPrefix = new cloudfront.Function(this, 'CunyPrefix', {
      comment: 'api.cuny.apievangelist.com: serve /cuny/<path>',
      runtime: cloudfront.FunctionRuntime.JS_2_0,
      code: cloudfront.FunctionCode.fromInline(`function handler(event) {
  var r = event.request, h = r.headers.host && r.headers.host.value;
  if (h !== '${cunyHost}') return r;
  var u = r.uri;
  if (u === '/cuny' || u.indexOf('/cuny/') === 0 || u === '/healthz' || u === '/sync-log' || u === '/datasets'
      || u === '/keys' || u.indexOf('/keys/') === 0) return r;
  r.uri = u === '/' ? '/cuny' : '/cuny' + u;
  return r;
}`),
    });
    const distribution = new cloudfront.Distribution(this, 'Distribution', {
      comment: 'NYC API (api.nyc.apievangelist.com, api.cuny.apievangelist.com) → its line',
      webAclId: webAcl.attrArn,
      domainNames: [host, cunyHost],
      certificate: acm.Certificate.fromCertificateArn(this, 'Cert', lineCert),
      defaultBehavior: {
        // CloudFront reaches the ALB by a name its certificate covers (a DNS-only CNAME to the ALB),
        // so the TLS hop is verified; Host is forwarded because the ALB routes on it.
        origin: new origins.HttpOrigin(originHost, {
          protocolPolicy: cloudfront.OriginProtocolPolicy.HTTPS_ONLY,
          customHeaders: { 'x-origin-secret': originSecret },
          readTimeout: cdk.Duration.seconds(60),
        }),
        viewerProtocolPolicy: cloudfront.ViewerProtocolPolicy.REDIRECT_TO_HTTPS,
        allowedMethods: cloudfront.AllowedMethods.ALLOW_ALL,
        cachePolicy: cloudfront.CachePolicy.CACHING_DISABLED,
        originRequestPolicy: cloudfront.OriginRequestPolicy.ALL_VIEWER,
        functionAssociations: [{ function: cunyPrefix, eventType: cloudfront.FunctionEventType.VIEWER_REQUEST }],
      },
    });

    new cdk.CfnOutput(this, 'DistributionDomain', { value: distribution.distributionDomainName });
    new cdk.CfnOutput(this, 'AlbDns', { value: alb.loadBalancerDnsName });
  }
}

module.exports = { NycLineStack, NycLineReposStack };
