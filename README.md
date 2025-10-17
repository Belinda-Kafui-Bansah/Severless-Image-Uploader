Serverless Image Upload System
 # Overview
 A simple serverless system to upload images to AWS S3, process them with AWS Lambda, and store metadata (filename, size, timestamp) in DynamoDB. Built in October 2025.
 
 ## How It Works
S3: Stores uploaded JPEG/PNG images and triggers Lambda on upload.
Lambda: Processes images, extracts metadata, and saves it to DynamoDB.
DynamoDB: Stores metadata with filename as the key.

# Prerequisites
AWS account (free tier recommended).
AWS CLI installed and configured (aws configure with access key, secret key, region like us-east-1).
Python 3.x for Lambda code.
Git for version control.

# Setup Steps

1. Create S3 Bucket

In AWS Console > S3 > "Create bucket."
Name: Unique, e.g., my-image-upload-2025.
Region: e.g., us-east-1.
Keep public access blocked.
Click "Create."

2. Create DynamoDB Table

In DynamoDB > "Create table."
Name: ImageMetadata.
Partition key: filename (String).
Use default settings (on-demand).
Click "Create."

3. Create IAM Role for Lambda

In IAM > "Roles" > "Create role."
Select: AWS service > Lambda.
Attach policies: AmazonS3ReadOnlyAccess, AmazonDynamoDBFullAccess, AWSLambdaBasicExecutionRole.
Name: LambdaImageProcessorRole.
Click "Create."

4. Create Lambda Function

In Lambda > "Create function."
Name: ImageMetadataProcessor.
Runtime: Python 3.12.
Role: Select LambdaImageProcessorRole.
Paste your lambda_function python code
Click "Deploy."

5. Connect S3 to Lambda

In S3 bucket > "Properties" > "Event notifications" > "Create event notification."
Name: ImageUploadTrigger.
Event: "All object create events."
Optional: Filter for .jpg, .jpeg, .png.
Destination: Lambda > ImageMetadataProcessor.
Click "Save." Grant permission if prompted.

# Testing

Upload JPEG/PNG images to S3 bucket.
Upload a non-image (e.g., .txt) to confirm it’s skipped.
Check Lambda logs in CloudWatch (Lambda > Monitor > Logs).
Verify metadata in DynamoDB (ImageMetadata > "Explore items")