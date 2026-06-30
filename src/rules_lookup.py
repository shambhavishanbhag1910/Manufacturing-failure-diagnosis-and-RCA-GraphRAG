import csv, re
from src.config import ERROR_GLOSSARY_FILE

def load_error_glossary():
    d={}
    with open(ERROR_GLOSSARY_FILE,'r',encoding='utf-8') as f:
        for row in csv.DictReader(f): d[row['error_code'].upper()]=row
    return d

def find_error_codes(text):
    return list(dict.fromkeys(re.findall(r'\b(?:E-\d{3}|P\d{4}|\d{3}-\d)\b', text.upper())))

def lookup_rules(question, extra_text=''):
    glossary=load_error_glossary(); codes=find_error_codes(question+' '+extra_text)
    return [glossary[c] for c in codes if c in glossary]
