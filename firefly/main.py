# main.py
import sys
import os
from firefly.services.analyzer import analyze_resources
from firefly.integrations.json_loader import load_json, save_json
from firefly.integrations.logger import get_logger
from firefly.integrations.s3_uploader import upload_report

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

if __name__ == "__main__":
    if len(sys.argv) == 1:
        sys.argv.extend([
            "--cloud", "cloud_resources.json",
            "--iac", "iac_resources.json",
            "--output", "output/report.json"
        ])