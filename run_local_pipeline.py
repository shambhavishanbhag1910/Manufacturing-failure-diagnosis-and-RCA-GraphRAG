from src.chunk_documents import create_chunks
from src.build_vector_index import build_vector_index
from src.graph_store import visualize_graph

def main():
    print('STEP 1: Creating document chunks...'); chunks=create_chunks(); print(f'Chunks created: {len(chunks)}')
    print('\nSTEP 2: Building vector index...'); count=build_vector_index(); print(f'Indexed chunks: {count}')
    print('\nSTEP 3: Building graph visualization...'); out=visualize_graph(); print(f'Graph visualization saved to: {out}')
    print('\nLOCAL PIPELINE COMPLETED')
    print('Try: python -m src.query_cli --question "Why are turbo seal failures increasing on Line 1?"')
if __name__=='__main__': main()
