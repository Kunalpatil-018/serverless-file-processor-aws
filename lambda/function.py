import json
import boto3

s3 = boto3.client('s3')

def lambda_handler(event, context):
    print("Event received:", json.dumps(event))
    
    for record in event['Records']:
        bucket = record['s3']['bucket']['name']
        key = record['s3']['object']['key']
        
        print(f"File uploaded: {key}")
        
        # Read file
        response = s3.get_object(Bucket=bucket, Key=key)
        content = response['Body'].read()
        
        print(f"File size: {len(content)} bytes")
        
        # Move file to processed folder
        new_key = f"processed/{key}"
        
        s3.copy_object(
            Bucket=bucket,
            CopySource={'Bucket': bucket, 'Key': key},
            Key=new_key
        )
        
        s3.delete_object(Bucket=bucket, Key=key)
        
        print(f"File moved to {new_key}")
    
    return {
        'statusCode': 200,
        'body': 'Processing complete'
    }