from src.chunk_documents import create_chunks
from src.build_vector_index import build_vector_index
from src.hybrid_rag import run_hybrid_rag

def test_hybrid_rag_smoke():
    create_chunks(); build_vector_index()
    result=run_hybrid_rag('Why are turbo seal failures increasing on Line 1?')
    assert 'answer' in result
    assert 'TFT-102' in result['answer'] or 'Line 1' in result['answer']
