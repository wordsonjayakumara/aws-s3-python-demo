import boto3
from botocore.exceptions import NoCredentialsError

# Replace with your AWS S3 bucket details
AWS_ACCESS_KEY = "YOUR_AWS_ACCESS_KEY"
AWS_SECRET_KEY = "YOUR_AWS_SECRET_KEY"
BUCKET_NAME = "your-s3-bucket-name"
FILE_NAME = "sample.txt"
OBJECT_NAME = "uploaded_sample.txt"

def upload_to_aws(local_file, bucket, s3_file):
    s3 = boto3.client(
        's3',
        aws_access_key_id=AWS_ACCESS_KEY,
        aws_secret_access_key=AWS_SECRET_KEY
    )
    try:
        s3.upload_file(local_file, bucket, s3_file)
        print(f"✅ Upload Successful: {s3_file} in {bucket}")
        return True
    except FileNotFoundError:
        print("❌ File not found")
        return False
    except NoCredentialsError:
        print("❌ Credentials not available")
        return False

# Run
if __name__ == "__main__":
    upload_to_aws(FILE_NAME, BUCKET_NAME, OBJECT_NAME)
