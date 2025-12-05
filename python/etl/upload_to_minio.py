import boto3

def upload_parquet_to_minio(local_path, bucket, object_name):
    s3 = boto3.client(
        "s3",
        endpoint_url="http://minio:9000",
        aws_access_key_id="admin",
        aws_secret_access_key="admin123",
    )

    s3.upload_file(local_path, bucket, object_name)
    print(f"[OK] Uploaded {local_path} → s3://{bucket}/{object_name}")
