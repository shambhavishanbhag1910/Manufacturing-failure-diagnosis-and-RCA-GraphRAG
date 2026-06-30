from pathlib import Path
PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DOCS_DIR = PROJECT_ROOT / "data" / "raw_docs"
CHUNKS_FILE = PROJECT_ROOT / "data" / "processed" / "chunks" / "document_chunks.json"
VECTOR_INDEX_FILE = PROJECT_ROOT / "indexes" / "tfidf_vector_index.pkl"
GRAPH_TRIPLES_FILE = PROJECT_ROOT / "data" / "graph" / "graph_triples.csv"
GRAPH_HTML_FILE = PROJECT_ROOT / "outputs" / "manufacturing_knowledge_graph.html"
ERROR_GLOSSARY_FILE = PROJECT_ROOT / "data" / "rules" / "error_code_glossary.csv"
OPERATIONAL_LOGS_FILE = PROJECT_ROOT / "data" / "operational" / "sap_style_failure_logs.csv"
CHUNK_SIZE = 900
CHUNK_OVERLAP = 150
