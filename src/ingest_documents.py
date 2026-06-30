from pathlib import Path
from src.config import RAW_DOCS_DIR

def ingest_documents():
    documents=[]
    for file_path in RAW_DOCS_DIR.rglob('*'):
        if file_path.is_file() and file_path.suffix.lower() in ['.txt','.md']:
            text=file_path.read_text(encoding='utf-8', errors='ignore')
            if text.strip():
                documents.append({'file_name':file_path.name,'file_path':str(file_path),'document_group':file_path.parent.name,'text':text})
    return documents

if __name__=='__main__':
    docs=ingest_documents(); print(f'Documents ingested: {len(docs)}')
    for d in docs: print('-', d['file_name'])
