import pickle
from src.config import VECTOR_INDEX_FILE

def vector_search(question, top_k=5):
    with open(VECTOR_INDEX_FILE,'rb') as f: data=pickle.load(f)
    qv=data['vectorizer'].transform([question])
    n=min(top_k, len(data['chunks']))
    distances, indices=data['index'].kneighbors(qv, n_neighbors=n)
    results=[]
    for rank, idx in enumerate(indices[0], start=1):
        c=data['chunks'][idx]
        results.append({'rank':rank,'score':round(float(1-distances[0][rank-1]),4),'chunk_id':c['chunk_id'],'file_name':c['file_name'],'document_group':c['document_group'],'text':c['text']})
    return results
