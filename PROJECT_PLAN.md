# Implementation Plan

## Phase 1: Local MVP
1. Prepare dummy documents
2. Chunk documents
3. Build vector index
4. Build NetworkX graph
5. Add error-code rules
6. Add operational CSV lookup
7. Build hybrid answer

## Phase 2: AWS Ingestion
1. Create S3 raw bucket
2. Configure S3 ObjectCreated events
3. Send events to SQS
4. Lambda receives SQS event
5. Lambda extracts document metadata/text
6. Store processed chunks/triples in S3

## Phase 3: Production Upgrade
1. Replace local vector index with OpenSearch/pgvector/Pinecone
2. Replace NetworkX with Neo4j/Neptune
3. Replace CSV ops data with RDS PostgreSQL
4. Add Amazon Bedrock for LLM response
5. Add Step Functions for large-scale ingestion
