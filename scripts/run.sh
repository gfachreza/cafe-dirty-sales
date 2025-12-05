#!/bin/sh

echo "=== Waiting for Trino to be ready ==="
sleep 15

echo "=== Running SQL initialization ==="
sh /app/scripts/run_sql.sh

echo "=== Running ETL pipeline ==="
python /app/python/main.py

echo "=== Bootstrap completed ==="
