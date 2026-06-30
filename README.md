# Manufacturing Failure Diagnosis and Root Cause Analysis using GraphRAG

An advanced, end-to-end enterprise intelligence engine that accelerates root-cause analysis (RCA) for engineering and maintenance teams. This platform moves beyond simple semantic search by combining **Classic Vector RAG**, **Knowledge Graph Traversal**, and **Deterministic Operational Rules Lookup** into a hybrid evidence fusion pipeline.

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

## System Architecture

The pipeline unifies unstructured tribal knowledge with structured plant metrics to isolate complex industrial failure modes:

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


### Core Pipeline Elements
* **Vector Ingestion Layer:** Chunks and indexes local technician logs, warranty documentation, and standard operating procedures (SOPs).
* **GraphRAG Node (`NetworkX`):** Traverses cross-functional entities (Assets, Fault Codes, Components, Suppliers) to map non-obvious failure dependencies.
* **Deterministic Reference Mapping:** Cross-references hard failure thresholds and structured error logs dynamically extracted from tabular operational data.
* **Infrastructure Blueprint:** Pre-configured with an **AWS SAM (Serverless Application Model)** template for scalable cloud deployment using AWS Lambda and Amazon S3.


## Tech Stack

* **Language & Automation:** Python 3.10+, Standard Library
* **Orchestration & Graph Logic:** NetworkX (Knowledge Graph Traversal)
* **Mathematical Operations:** NumPy, Pandas, Scikit-learn (TF-IDF Vector Space Analysis)
* **Frontend UI:** Streamlit
* **Cloud & Infrastructure:** AWS SAM, AWS Lambda, Amazon S3, CloudWatch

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
