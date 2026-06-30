# AWS SAM Deployment

From project root:

```bash
sam build -t deployment/aws_sam/template.yaml
sam deploy --guided -t deployment/aws_sam/template.yaml
```

This template creates an S3 bucket, SQS queue, ingestion Lambda, query Lambda, and API endpoint.

Production upgrades:
- Add S3 bucket notification to SQS.
- Add Vector DB: OpenSearch Serverless, pgvector, or Pinecone.
- Add Graph DB: Neo4j or Amazon Neptune.
- Add Amazon Bedrock LLM call.
- Add DynamoDB/PostgreSQL job tracking.
- Add Step Functions for large document processing.
