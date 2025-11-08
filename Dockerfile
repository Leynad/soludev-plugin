FROM python:3.11-slim

WORKDIR /app

RUN apt-get update && apt-get install -y curl ca-certificates && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src/ ./src/

# FIX: Change endpoint from /api/v1/evidence to /evidence/v1/evidence
RUN sed -i 's|endpoint = "/api/v1/evidence"|endpoint = "/evidence/v1/evidence"|g' /app/src/anecdotes_client.py

RUN mkdir -p logs

ENV PYTHONUNBUFFERED=1
ENV LOG_LEVEL=INFO

CMD ["python", "-m", "src.main"]
