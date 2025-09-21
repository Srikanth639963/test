import boto3
client =boto3.client("s3")
# Create a new S3 bucket
bucket_name = "srikanth-dhhh3"
responce=client.create_bucket(Bucket=bucket_name)
if responce['ResponseMetadata']['HTTPStatusCode'] == 200:
	print(f"Bucket {bucket_name} created successfully.")
	print(responce)
	print("========")
	print(responce['ResponseMetadata']['HTTPHeaders']['server'])
