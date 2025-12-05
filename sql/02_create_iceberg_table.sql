CREATE TABLE IF NOT EXISTS iceberg.cafe_sales.sales_cleaned (
    transaction_id VARCHAR,
    item VARCHAR,
    quantity INTEGER,
    price_per_unit DOUBLE,
    total_spent DOUBLE,
    payment_method VARCHAR,
    location VARCHAR,
    transaction_date DATE
)
WITH (
    format = 'PARQUET'
);