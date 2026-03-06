# s3_uploader.py

import os
import json
import boto3
from botocore.exceptions import ClientError
from firefly.integrations.logger import get_logger

BUCKET_NAME = "firefly-reports"

def upload_report(report):
    """
    Upload a JSON report to S3. Supports LocalStack or AWS via environment variables.
    """

    logger = get_logger()
    s3 = boto3.client(
        "s3",
        endpoint_url=os.getenv("AWS_ENDPOINT"),
        aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID", "test"),
        aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY", "test"),
    )

    try:
        s3.create_bucket(Bucket=BUCKET_NAME)
        logger.info(f"Created bucket: {BUCKET_NAME}")

    except ClientError as e:
        error_code = e.response["Error"]["Code"]

        if error_code in ["BucketAlreadyOwnedByYou", "BucketAlreadyExists"]:
            logger.info(f"Bucket {BUCKET_NAME} already exists.")
        else:
            logger.error("Failed to create S3 bucket.")
            logger.exception(e)
            raise

    try:
        s3.put_object(
            Bucket=BUCKET_NAME,
            Key="report.json",
            Body=json.dumps(report)
        )
        logger.info("Report uploaded successfully.")

    except ClientError:
        logger.exception("Failed to upload report to S3.")
        raise