# Firefly Cloud vs IaC Analyzer

A cloud-to-IaC resource analyzer that compares actual cloud infrastructure
against Infrastructure-as-Code (IaC) definitions and reports drift.

It identifies Missing, Modified, or Matching resources and generates
a structured report with detailed change logs. Optionally, reports
can be uploaded to S3 (LocalStack or real AWS).

---

## Architecture
firefly/
│
├── cli.py # CLI argument parser and entrypoint
├── main.py # Orchestration logic (load, analyze, save, upload)
├── services/
│ └── analyzer.py # Core comparison logic
├── integrations/
│ ├── json_loader.py # Load/Save JSON files
│ ├── logger.py # Logging utility
│ └── s3_uploader.py # S3 upload logic
├── cloud_resources.json # Sample cloud resources input
├── iac_resources.json # Sample IaC resources input
└── output/
│ └── report.json # Generated analysis report

---

## Features

- Detect **Missing** resources (exist in cloud but not in IaC)
- Detect **Modified** resources (value differences)
- Detect **Matching** resources
- **Deep recursive comparison** (handles nested objects and lists)
- Structured **ChangeLog**
- Optional **S3 upload** (works with LocalStack or AWS)
- Full **Docker + LocalStack** integration
- Unit-testable with **pytest**

---

## Prerequisites

- Python 3.11+
- pip
- Docker Desktop (if running with Docker)
- LocalStack (handled via Docker Compose)

---

## Run Locally

1. Create a virtual environment (recommended):

```bash
python3 -m venv venv
source venv/bin/activate   # macOS/Linux
venv\Scripts\activate      # Windows
```

---

## Install dependencies:

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

---

## Run the analyzer:
```bash
python -m firefly.cli --cloud cloud_resources.json --iac iac_resources.json --output output/report.json
```

---

## upload report to S3: (Optional)

```bash
python -m firefly.cli --cloud cloud_resources.json --iac iac_resources.json --output output/report.json --upload
```

---

## Run with Docker
1. Make sure Docker Desktop is running.
2. Build and start the services:

```bash
docker compose up --build
```

3. Check S3 bucket contents inside LocalStack:
```bash
docker exec -it localstack awslocal s3 ls
```
- firefly container will run the analyzer and optionally upload the report to S3 (LocalStack)

4. List files in the firefly-reports bucket:
```bash
docker exec -it localstack awslocal s3 ls s3://firefly-reports/
```

5. View the uploaded report:
```bash
docker exec -it localstack awslocal s3 cp s3://firefly-reports/report.json - | cat
```

---

## Run Tests

```bash
pytest
```
- Unit tests for analyzer logic
- Tests for Missing, Modified, Match states

---

## Configuration
- cloud_resources.json - Cloud infrastructure input
- iac_resources.json - IaC definitions input
- output/report.json - Generated analysis report
- AWS_ENDPOINT - Environment variable for S3 upload endpoint (LocalStack or AWS)