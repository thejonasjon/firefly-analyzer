import boto3
import os
import json


def upload_report(report_data, bucket="firefly-reports"):
    endpoint = os.getenv("AWS_ENDPOINT")

    s3 = boto3.client(
        "s3",
        endpoint_url=endpoint,
        aws_access_key_id="test",
        aws_secret_access_key="test",
        region_name="us-east-1",
    )

    # Create bucket if not exists
    try:
        s3.create_bucket(Bucket=bucket)
    except Exception:
        pass

    s3.put_object(
        Bucket=bucket,
        Key="report.json",
        Body=json.dumps(report_data, indent=2),
    )

    print("Report uploaded to S3 (LocalStack)")