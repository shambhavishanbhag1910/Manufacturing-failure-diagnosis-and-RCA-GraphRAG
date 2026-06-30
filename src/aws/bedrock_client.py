import json, os, boto3

def call_bedrock_claude(prompt):
    region=os.environ.get('AWS_REGION','us-east-1')
    model_id=os.environ.get('BEDROCK_MODEL_ID','anthropic.claude-3-haiku-20240307-v1:0')
    client=boto3.client('bedrock-runtime', region_name=region)
    body={'anthropic_version':'bedrock-2023-05-31','max_tokens':1200,'messages':[{'role':'user','content':prompt}]}
    response=client.invoke_model(modelId=model_id, body=json.dumps(body))
    result=json.loads(response['body'].read())
    return result['content'][0]['text']
