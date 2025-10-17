import json
import boto3
import datetime
import os

s3 = boto3.client('s3')
dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('ImageMetadata')  # Replace with your table name if different

def lambda_handler(event, context):
    for record in event['Records']:
        bucket = record['s3']['bucket']['name']
        key = record['s3']['object']['key']
        
        # Check if it's a JPEG or PNG
        if not (key.lower().endswith('.jpg') or key.lower().endswith('.jpeg') or key.lower().endswith('.png')):
            print(f"Skipping non-image file: {key}")
            continue
        
        # Get metadata from S3
        response = s3.head_object(Bucket=bucket, Key=key)
        size = response['ContentLength']
        timestamp = datetime.datetime.now().isoformat()
        filename = os.path.basename(key)
        
        # Insert into DynamoDB
        table.put_item(
            Item={
                'filename': filename,
                'size': size,
                'timestamp': timestamp
            }
        )
    
    return {
        'statusCode': 200,
        'body': json.dumps('Metadata processed successfully')
    }