# cli.py

import argparse
from firefly.main import run_analysis
from dotenv import load_dotenv

load_dotenv()

def parse_args():
    parser = argparse.ArgumentParser(description="Cloud to IaC Drift Analyzer")
    parser.add_argument("--cloud", required=True, help="Cloud resources JSON file")
    parser.add_argument("--iac", required=True, help="IaC resources JSON file")
    parser.add_argument("--output", default="output/report.json", help="Output report JSON file")
    parser.add_argument("--upload", action="store_true", help="Upload report to S3")
    return parser.parse_args()

def main():
    args = parse_args()
    run_analysis(args.cloud, args.iac, args.output, upload=args.upload)

if __name__ == "__main__":
    main()