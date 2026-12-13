# Serverless Resume API

Serverless REST API built with AWS API Gateway, AWS Lambda (Python), DynamoDB and AWS SAM.

## Endpoints

- GET /resume/personal
- GET /resume/experience
- GET /resume/education
- GET /resume/skills

All routes require an API key in the `x-api-key` header. The SAM template configures a usage plan with throttling and a monthly quota.

## Architecture

API Gateway → Lambda → DynamoDB. A CloudFormation custom resource loads the section data from `src/resume.json` during deployment.

## Requirements

- AWS CLI with configured credentials
- AWS SAM CLI
- Python 3.12

## Customize and deploy

Replace the sample placeholders in `src/resume.json`, then run from the repository root:

```bash
sam build --template-file infrastructure/template.yaml
sam deploy --guided
```

Get the generated API key from API Gateway → API keys, then test:

```bash
curl -H "x-api-key: YOUR_API_KEY" "YOUR_API_BASE_URL/resume/personal"
```

## DynamoDB

Partition key: `PK` (String), value `RESUME`. Sort key: `SK` (String), one item each for PERSONAL, EXPERIENCE, EDUCATION and SKILLS. The section payload is stored in `data`.

## Security

API keys are for usage tracking and throttling, not strong user authentication. Keep keys and AWS credentials out of source control. Replace sample resume data before deployment and public release. For production, add an identity provider or authorizer and review IAM/CORS settings.

## Cleanup

Delete the CloudFormation stack when finished to remove the provisioned resources.
