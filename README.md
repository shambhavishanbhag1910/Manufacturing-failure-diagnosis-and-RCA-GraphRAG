# Manufacturing Failure Diagnosis and Root Cause Analysis using GraphRAG

GitHub-ready starter project for an end-to-end Manufacturing Failure Diagnosis and Root Cause Analysis system using Hybrid RAG and GraphRAG.

## What this project includes

- Dummy maintenance manuals, SOPs, technician logs, and warranty notes
- Dummy SAP-style operational failure logs
- Error code glossary
- Manufacturing knowledge graph triples
- Classic RAG retrieval using TF-IDF vector search
- GraphRAG retrieval using NetworkX
- Structured rule lookup for diagnostic codes
- Operational lookup from CSV
- Hybrid evidence fusion
- Local CLI query
- Streamlit UI
- AWS S3 ingestion Lambda skeleton
- AWS SAM deployment template

## Business Use Case

Maintenance and quality teams can ask:

```text
Why are turbo seal failures increasing on Line 1?
Which supplier is connected to repeated oil seal leakage?
Which error codes are linked to underboost complaints?
What maintenance action should be taken for repeated E-210 events?
```

The system combines:

```text
Manuals + SOPs + Technician Logs + Warranty Notes + SAP Logs + Error Rules + Knowledge Graph
```

to generate grounded root-cause answers.

## Architecture

```text
S3 / Local Document Folder
        ↓
Document Ingestion
        ↓
Text Cleaning and Chunking
        ↓
Classic RAG Vector Index
        ↓
Entity and Relationship Graph
        ↓
Rules Lookup
        ↓
Operational CSV Lookup
        ↓
Hybrid Evidence Fusion
        ↓
Final Root-Cause Answer
```

## Local Quick Start

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python run_local_pipeline.py
python -m src.query_cli --question "Why are turbo seal failures increasing on Line 1?"
```

Run UI:

```bash
streamlit run app.py
```

## AWS Deployment Design

AWS starter files are available under:

```text
deployment/aws_sam/template.yaml
```

Recommended AWS production architecture:

```text
S3 raw document bucket
        ↓ ObjectCreated event
SQS ingestion queue
        ↓
Lambda ingestion function / Step Functions
        ↓
Processed text/chunks/triples
        ↓
Vector store + Graph store + Rules store
        ↓
API Lambda / FastAPI service
```

Production upgrade options:

```text
Vector store: Amazon OpenSearch Serverless / Aurora PostgreSQL pgvector / Pinecone
Graph DB: Neo4j Aura / Amazon Neptune / self-hosted Neo4j
Operational DB: Amazon RDS PostgreSQL
LLM: Amazon Bedrock
Object storage: Amazon S3
Workflow: AWS Step Functions
```

## Repository Structure

```text
manufacturing-failure-graphrag-aws/
├── data/
├── indexes/
├── outputs/
├── src/
├── deployment/aws_sam/
├── app.py
├── run_local_pipeline.py
├── requirements.txt
└── README.md
```

This project uses synthetic dummy data only. It is safe to push to GitHub.
