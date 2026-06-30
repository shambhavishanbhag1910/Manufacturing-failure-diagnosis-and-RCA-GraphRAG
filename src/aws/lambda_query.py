import json

def handler(event, context):
    body=event.get('body') or '{}'
    try: payload=json.loads(body)
    except Exception: payload={}
    question=payload.get('question','Why are turbo seal failures increasing on Line 1?')
    response={'question':question,'message':'Starter AWS query Lambda. Local implementation is in src/hybrid_rag.py. Connect this Lambda to vector DB, graph DB, and Bedrock for production.'}
    return {'statusCode':200,'headers':{'Content-Type':'application/json'},'body':json.dumps(response)}
