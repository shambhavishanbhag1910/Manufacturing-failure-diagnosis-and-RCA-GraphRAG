# System Design: Manufacturing Failure Diagnosis using GraphRAG

## 1. Problem

Maintenance and quality information is scattered across manuals, SOPs, technician logs, warranty claims, SAP/ERP production logs, equipment masters, and error-code glossaries.

Classic RAG can retrieve similar text, but it does not naturally explain relationships such as:

```text
Supplier → Material → Component → Failure Mode → Error Code
```

GraphRAG solves this relationship-reasoning gap.

## 2. Logical Stores

### Document Store
Raw documents and processed chunks.

### Vector Store
Used for semantic or text similarity retrieval.

### Knowledge Graph
Stores manufacturing relationships:

```text
SUP-E → SUPPLIES → Seal Kit
Seal Kit → USED_IN → Turbocharger Assembly
Turbocharger Assembly → HAS_FAILURE_MODE → Oil Seal Leakage
Oil Seal Leakage → RELATED_TO → 641-7
```

### Rules Store
Exact diagnostic definitions:

```text
E-210 = Air Pressure Low
641-7 = Turbo Actuator Position Fault
P0299 = Underboost Detected
```

### Operational Store
SAP-style failure records: line, asset, batch, error code, rejected quantity, downtime, shift.

## 3. Offline Pipeline

```text
Documents uploaded
        ↓
Extract text
        ↓
Clean text
        ↓
Chunk text
        ↓
Build vector index
        ↓
Load graph triples
        ↓
Build knowledge graph
```

## 4. Online Query Pipeline

```text
User question
        ↓
Entity extraction
        ↓
Vector search
        ↓
Graph traversal
        ↓
Rules lookup
        ↓
Operational lookup
        ↓
Evidence fusion
        ↓
Final root-cause answer
```

## 5. AWS Design

```text
S3 Raw Bucket → SQS → Lambda / Step Functions → Processed Artifacts → Vector DB + Graph DB + Metadata DB → Query API → LLM
```
