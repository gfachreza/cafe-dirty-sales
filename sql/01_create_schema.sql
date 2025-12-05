CREATE SCHEMA IF NOT EXISTS iceberg.cafe_sales
WITH (
    location = 's3://warehouse/cafe_sales/'
);