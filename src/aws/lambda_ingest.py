import json, os, urllib.parse, boto3
s3=boto3.client('s3')
PROCESSED_PREFIX=os.environ.get('PROCESSED_PREFIX','processed/')

def handler(event, context):
    processed=[]
    for record in event.get('Records', []):
        body=record.get('body')
        if body:
            message=json.loads(body); s3_records=message.get('Records', [])
        else:
            s3_records=[record]
        for s3_record in s3_records:
            bucket=s3_record['s3']['bucket']['name']; key=urllib.parse.unquote_plus(s3_record['s3']['object']['key'])
            metadata={'bucket':bucket,'key':key,'status':'RECEIVED','message':'Starter ingestion Lambda received this S3 object. Add text extraction/chunking here.'}
            output_key=f"{PROCESSED_PREFIX}metadata/{key.replace('/', '_')}.json"
            s3.put_object(Bucket=bucket, Key=output_key, Body=json.dumps(metadata, indent=2).encode('utf-8'), ContentType='application/json')
            processed.append(metadata)
    return {'statusCode':200,'body':json.dumps({'processed_count':len(processed),'processed':processed})}
