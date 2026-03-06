# Dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY . .

# Upgrade pip without caching
RUN python -m pip install --upgrade pip --no-cache-dir

# Install requirements from a specific mirror, also no cache
RUN python -m pip install --no-cache-dir -r requirements.txt -i https://pypi.org/simple

# Default command runs CLI with upload
CMD ["python", "-m", "firefly.cli", "--cloud", "cloud_resources.json", "--iac", "iac_resources.json", "--output", "output/report.json", "--upload"]