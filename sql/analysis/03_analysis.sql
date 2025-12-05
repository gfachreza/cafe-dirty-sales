
SELECT
    transaction_date,
    COUNT(*) AS total_transactions
FROM iceberg.cafe_sales.sales_cleaned
GROUP BY 1
ORDER BY 1;

SELECT
    transaction_date,
    SUM(total_spent) AS total_revenue
FROM iceberg.cafe_sales.sales_cleaned
GROUP BY 1
ORDER BY 1;

SELECT
    item,
    SUM(quantity) AS total_sold
FROM iceberg.cafe_sales.sales_cleaned
GROUP BY 1
ORDER BY total_sold DESC;

SELECT
    item,
    SUM(total_spent) AS revenue
FROM iceberg.cafe_sales.sales_cleaned
GROUP BY 1
ORDER BY revenue DESC;

SELECT
    payment_method,
    COUNT(*) AS total
FROM iceberg.cafe_sales.sales_cleaned
GROUP BY 1
ORDER BY total DESC;

SELECT
    location,
    SUM(total_spent) AS revenue
FROM iceberg.cafe_sales.sales_cleaned
GROUP BY 1
ORDER BY revenue DESC;
