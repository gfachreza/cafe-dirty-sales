FROM python:3.10.11-slim

WORKDIR /app

# Copy source files
COPY python/etl/ python/etl/
COPY data/ data/
COPY python/main.py .

# Install dependencies
RUN pip install --no-cache-dir \
    pandas \
    numpy \
    pyarrow \
    fastparquet \
    trino \
    boto3 \
    python-dotenv

CMD ["python", "main.py"]
