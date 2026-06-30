import json
from src.config import CHUNKS_FILE, CHUNK_SIZE, CHUNK_OVERLAP
from src.ingest_documents import ingest_documents

def chunk_text(text, chunk_size=CHUNK_SIZE, overlap=CHUNK_OVERLAP):
    chunks=[]; start=0; text=' '.join(text.split())
    while start < len(text):
        end=start+chunk_size; chunk=text[start:end].strip()
        if chunk: chunks.append(chunk)
        start=end-overlap
        if start < 0: start=0
        if start >= len(text): break
    return chunks

def create_chunks():
    all_chunks=[]; cid=1
    for doc in ingest_documents():
        for chunk in chunk_text(doc['text']):
            all_chunks.append({'chunk_id':f'chunk_{cid:05d}','file_name':doc['file_name'],'file_path':doc['file_path'],'document_group':doc['document_group'],'text':chunk})
            cid+=1
    CHUNKS_FILE.parent.mkdir(parents=True, exist_ok=True)
    CHUNKS_FILE.write_text(json.dumps(all_chunks, indent=2), encoding='utf-8')
    return all_chunks

if __name__=='__main__':
    chunks=create_chunks(); print(f'Chunks created: {len(chunks)}'); print(f'Saved to: {CHUNKS_FILE}')
