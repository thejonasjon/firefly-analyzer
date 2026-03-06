# main.py

import sys
import argparse
from firefly.services.analyzer import analyze_resources
from firefly.integrations.json_loader import load_json, save_json
from firefly.integrations.logger import get_logger
from firefly.integrations.s3_uploader import upload_report
from dotenv import load_dotenv

load_dotenv()


def run_analysis(cloud_file, iac_file, output_file="report.json", upload=False):
    logger = get_logger()

    try:
        logger.info("Loading files...")
        cloud_resources = load_json(cloud_file)
        iac_resources = load_json(iac_file)

        logger.info("Running analysis...")
        report = analyze_resources(cloud_resources, iac_resources)

        save_json(output_file, report)
        logger.info(f"Report saved to {output_file}")

        if upload:
            logger.info("Uploading report to S3...")
            upload_report(report)
            logger.info("Upload completed.")

    except Exception:
        logger.exception("Application failed.")
        sys.exit(1)


def cli():
    """
    Command Line Interface logic.
    """
    parser = argparse.ArgumentParser(description="Firefly IaC Drift Analyzer")

    parser.add_argument(
        "--cloud",
        required=True,
        help="Path to cloud resources JSON file"
    )

    parser.add_argument(
        "--iac",
        required=True,
        help="Path to IaC resources JSON file"
    )

    parser.add_argument(
        "--output",
        default="report.json",
        help="Output report file path"
    )

    parser.add_argument(
        "--upload",
        action="store_true",
        help="Upload report to S3"
    )

    args = parser.parse_args()

    run_analysis(
        cloud_file=args.cloud,
        iac_file=args.iac,
        output_file=args.output,
        upload=args.upload
    )


if __name__ == "__main__":
    cli()