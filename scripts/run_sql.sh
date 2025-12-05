#!/bin/sh

echo "Running SQL init scripts..."

for file in /app/sql/init/*.sql; do
    echo "Executing $file"
    docker exec -i trino trino --execute "$(cat $file)"
done

echo "All init SQL executed."
