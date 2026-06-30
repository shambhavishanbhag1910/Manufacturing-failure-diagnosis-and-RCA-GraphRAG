import csv
from collections import Counter
from src.config import OPERATIONAL_LOGS_FILE
from src.entity_extraction import extract_entities

def load_operational_rows():
    with open(OPERATIONAL_LOGS_FILE,'r',encoding='utf-8') as f: return list(csv.DictReader(f))

def operational_search(question):
    rows=load_operational_rows(); ents=set(extract_entities(question)); matched=[]
    for row in rows:
        searchable=' '.join(row.values()).lower()
        if any(e.lower() in searchable for e in ents): matched.append(row)
    if not matched: return {'matched_event_count':0,'summary':[],'matched_rows':[]}
    line_counts=Counter(r['line'] for r in matched); asset_counts=Counter(r['asset_id'] for r in matched); code_counts=Counter(r['error_code'] for r in matched); supplier_counts=Counter(r['supplier'] for r in matched); batch_counts=Counter(r['batch_number'] for r in matched)
    rejected=sum(int(r['rejected_qty']) for r in matched); downtime=sum(int(r['downtime_minutes']) for r in matched)
    summary=[f'Matched operational events: {len(matched)}',f'Total rejected quantity in matched events: {rejected}',f'Total downtime minutes in matched events: {downtime}',f'Top lines: {dict(line_counts)}',f'Top assets: {dict(asset_counts)}',f'Top error codes: {dict(code_counts)}',f'Top suppliers: {dict(supplier_counts)}',f'Batches involved: {dict(batch_counts)}']
    return {'matched_event_count':len(matched),'summary':summary,'matched_rows':matched[:10]}
