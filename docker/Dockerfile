FROM python:3.11-slim

# System dependencies
RUN apt-get update && apt-get install -y \
    git wget curl build-essential unzip && \
    rm -rf /var/lib/apt/lists/*

# Install Python packages
COPY docker/requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

# Set working dir
WORKDIR /app
COPY src/ /app/

# Entry point
ENTRYPOINT ["python3", "main.py"]