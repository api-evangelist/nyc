// Weekly mirror of the NYC Open Data datasets the API binds to, and its sync log.
//
//   S3      nyc-api-mirror-<account>: <dataset>/<snapshot>/data.parquet, <dataset>/current.json,
//           _log/latest.json, _log/history.json, _log/runs/<run>.jsonl, _code/ (the sync script)
//   DynamoDB nyc-api-sync-log: one item per dataset per run (pk dataset, sk startedAt; GSI byRun)
//   ECS     Fargate ARM task, stock python image; installs duckdb + boto3, pulls _code/sync.py, runs
//   Events  weekly, Sunday 06:00 UTC (Kin: weekly, not nightly)
//   Alarm   NycApi/Sync Problems >= 1 (a dataset held or failed)
//   Lambda  nyc-api-query: DuckDB over the mirror (infra/api, bundled into infra/api-build by deploy.sh).
//           Function URL with IAM auth: not public until Line + keys sit in front (phase 4).
//
// No NAT gateway: the task runs in a public subnet with a public IP (it only calls out).
const cdk = require('aws-cdk-lib');
const s3 = require('aws-cdk-lib/aws-s3');
const s3deploy = require('aws-cdk-lib/aws-s3-deployment');
const ddb = require('aws-cdk-lib/aws-dynamodb');
const ec2 = require('aws-cdk-lib/aws-ec2');
const ecs = require('aws-cdk-lib/aws-ecs');
const logs = require('aws-cdk-lib/aws-logs');
const events = require('aws-cdk-lib/aws-events');
const targets = require('aws-cdk-lib/aws-events-targets');
const cloudwatch = require('aws-cdk-lib/aws-cloudwatch');
const lambda = require('aws-cdk-lib/aws-lambda');
const path = require('path');

class NycMirrorStack extends cdk.Stack {
  constructor(scope, id, props) {
    super(scope, id, props);
    for (const k of ['identitySecret', 'keysHubToken', 'keysCookieSecret']) {
      if (!props[k]) throw new Error(`NycMirrorStack: ${k} is required (infra/deploy.sh reads it from .env)`);
    }

    const bucket = new s3.Bucket(this, 'Mirror', {
      bucketName: `nyc-api-mirror-${this.account}`,
      blockPublicAccess: s3.BlockPublicAccess.BLOCK_ALL,
      encryption: s3.BucketEncryption.S3_MANAGED,
      enforceSSL: true,
      removalPolicy: cdk.RemovalPolicy.RETAIN,
      lifecycleRules: [{ abortIncompleteMultipartUploadAfter: cdk.Duration.days(1) }],
    });

    const table = new ddb.Table(this, 'SyncLog', {
      tableName: 'nyc-api-sync-log',
      partitionKey: { name: 'dataset', type: ddb.AttributeType.STRING },
      sortKey: { name: 'startedAt', type: ddb.AttributeType.STRING },
      billingMode: ddb.BillingMode.PAY_PER_REQUEST,
      removalPolicy: cdk.RemovalPolicy.RETAIN,
    });
    table.addGlobalSecondaryIndex({
      indexName: 'byRun',
      partitionKey: { name: 'runId', type: ddb.AttributeType.STRING },
      sortKey: { name: 'dataset', type: ddb.AttributeType.STRING },
    });

    // The sync script and the dataset list ride in the bucket; the task fetches them at start.
    new s3deploy.BucketDeployment(this, 'SyncCode', {
      destinationBucket: bucket,
      destinationKeyPrefix: '_code/',
      sources: [
        s3deploy.Source.asset(path.join(__dirname, '..', 'sync'), { exclude: ['__pycache__', '*.pyc'] }),
        s3deploy.Source.asset(path.join(__dirname, '..', '..', 'data'), { exclude: ['*', '!mirror-datasets.json', '!fruit-datasets.json'] }),
      ],
      prune: false,
    });

    const vpc = new ec2.Vpc(this, 'Vpc', {
      maxAzs: 2, natGateways: 0,
      subnetConfiguration: [{ name: 'public', subnetType: ec2.SubnetType.PUBLIC }],
    });
    const cluster = new ecs.Cluster(this, 'Cluster', { vpc, clusterName: 'nyc-api' });

    const logGroup = new logs.LogGroup(this, 'SyncLogs', {
      logGroupName: '/nyc-api/sync', retention: logs.RetentionDays.SIX_MONTHS,
      removalPolicy: cdk.RemovalPolicy.DESTROY,
    });

    const task = new ecs.FargateTaskDefinition(this, 'SyncTask', {
      family: 'nyc-api-sync',
      cpu: 2048, memoryLimitMiB: 8192, ephemeralStorageGiB: 200,
      runtimePlatform: { cpuArchitecture: ecs.CpuArchitecture.ARM64, operatingSystemFamily: ecs.OperatingSystemFamily.LINUX },
    });
    bucket.grantReadWrite(task.taskRole);
    bucket.grantDelete(task.taskRole);
    table.grantWriteData(task.taskRole);
    task.taskRole.addToPrincipalPolicy(new cdk.aws_iam.PolicyStatement({
      actions: ['cloudwatch:PutMetricData'], resources: ['*'],
      conditions: { StringEquals: { 'cloudwatch:namespace': 'NycApi/Sync' } },
    }));

    const boot = [
      'set -e',
      'apt-get update -qq && apt-get install -y -qq --no-install-recommends mdbtools >/dev/null',
      'pip install -q --no-cache-dir duckdb==1.4.* boto3 pandas openpyxl xlrd lxml html5lib beautifulsoup4 python-calamine pyogrio pyarrow',
      'cd /tmp && python -c "import boto3,os;b=os.environ[\'BUCKET\'];c=boto3.client(\'s3\');' +
        '[c.download_file(b,\'_code/\'+k,\'/tmp/\'+k) for k in (\'sync.py\',\'fruit.py\',\'mirror-datasets.json\',\'fruit-datasets.json\')]"',
      'exec python /tmp/sync.py',
    ].join(' && ').replace('set -e && ', 'set -e; ');
    task.addContainer('sync', {
      image: ecs.ContainerImage.fromRegistry('public.ecr.aws/docker/library/python:3.12-slim'),
      command: ['sh', '-c', boot],
      environment: {
        BUCKET: bucket.bucketName, TABLE: table.tableName,
        DATASETS: '/tmp/mirror-datasets.json', FRUIT: '/tmp/fruit-datasets.json', WORKDIR: '/tmp/mirror', PYTHONUNBUFFERED: '1',
      },
      logging: ecs.LogDrivers.awsLogs({ logGroup, streamPrefix: 'sync' }),
    });

    new events.Rule(this, 'Weekly', {
      ruleName: 'nyc-api-weekly-sync',
      description: 'Weekly NYC Open Data mirror (Sunday 06:00 UTC)',
      schedule: events.Schedule.cron({ minute: '0', hour: '6', weekDay: 'SUN' }),
      targets: [new targets.EcsTask({
        cluster, taskDefinition: task, assignPublicIp: true,
        subnetSelection: { subnetType: ec2.SubnetType.PUBLIC },
      })],
    });

    new cloudwatch.Alarm(this, 'SyncProblems', {
      alarmName: 'nyc-api-sync-problems',
      alarmDescription: 'Weekly NYC mirror: at least one dataset held (row count off) or failed. See s3 _log/latest.json.',
      metric: new cloudwatch.Metric({ namespace: 'NycApi/Sync', metricName: 'Problems', statistic: 'Maximum', period: cdk.Duration.days(1) }),
      threshold: 1, evaluationPeriods: 1,
      comparisonOperator: cloudwatch.ComparisonOperator.GREATER_THAN_OR_EQUAL_TO_THRESHOLD,
      treatMissingData: cloudwatch.TreatMissingData.NOT_BREACHING,
    });

    const query = new lambda.Function(this, 'Query', {
      functionName: 'nyc-api-query',
      runtime: lambda.Runtime.PYTHON_3_12,
      architecture: lambda.Architecture.ARM_64,
      handler: 'handler.handler',
      code: lambda.Code.fromAsset(path.join(__dirname, '..', 'api-build')),
      memorySize: 3008,
      timeout: cdk.Duration.seconds(30),
      ephemeralStorageSize: cdk.Size.gibibytes(2),
      environment: {
        BUCKET: bucket.bucketName, HOME: '/tmp',
        LINE_IDENTITY_SECRET: props.identitySecret,
        KEYS_HUB_TOKEN: props.keysHubToken,
        KEYS_COOKIE_SECRET: props.keysCookieSecret,
      },
      logGroup: new logs.LogGroup(this, 'QueryLogs', {
        logGroupName: '/nyc-api/query', retention: logs.RetentionDays.THREE_MONTHS,
        removalPolicy: cdk.RemovalPolicy.DESTROY,
      }),
    });
    bucket.grantRead(query);
    // Public, but it answers only requests the NYC line signed (handler.py line_signed): 403 otherwise.
    const url = query.addFunctionUrl({ authType: lambda.FunctionUrlAuthType.NONE });

    new cdk.CfnOutput(this, 'QueryFunction', { value: query.functionName });
    new cdk.CfnOutput(this, 'QueryUrl', { value: url.url });
    new cdk.CfnOutput(this, 'Bucket', { value: bucket.bucketName });
    new cdk.CfnOutput(this, 'Table', { value: table.tableName });
    new cdk.CfnOutput(this, 'ClusterName', { value: cluster.clusterName });
    new cdk.CfnOutput(this, 'TaskFamily', { value: task.family });
    new cdk.CfnOutput(this, 'Subnets', { value: vpc.publicSubnets.map(s => s.subnetId).join(',') });
  }
}
module.exports = { NycMirrorStack };
