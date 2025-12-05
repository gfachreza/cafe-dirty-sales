import boto3
from botocore.exceptions import ClientError

def create_bucket_if_not_exists(bucket_name):
    s3 = boto3.client(
        "s3",
        endpoint_url="http://minio:9000",
        aws_access_key_id="admin",
        aws_secret_access_key="admin123",
    )

    try:
        # Check if bucket exists
        s3.head_bucket(Bucket=bucket_name)
        print(f"[OK] Bucket already exists: {bucket_name}")

    except ClientError as e:
        error_code = int(e.response['Error']['Code'])

        # 404 = bucket does not exist → create it
        if error_code == 404:
            s3.create_bucket(Bucket=bucket_name)
            print(f"[CREATED] Bucket created: {bucket_name}")
        else:
            print("[ERROR] Failed checking bucket:", e)

if __name__ == "__main__":
    bucket = "warehouse"
    create_bucket_if_not_exists(bucket)
