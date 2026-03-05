# Dockerfile
FROM python:3.11-slim

WORKDIR /app

# Copy project files
COPY . .

# Upgrade pip and install dependencies
RUN pip install --upgrade pip
RUN pip install --no-cache-dir -r requirements.txt

# Default command runs CLI with upload
CMD ["python", "-m", "firefly.cli", "--cloud", "cloud_resources.json", "--iac", "iac_resources.json", "--output", "output/report.json", "--upload"]