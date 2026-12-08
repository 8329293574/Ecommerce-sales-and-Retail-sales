CREATE TABLE sales (
    order_id TEXT PRIMARY KEY,
    order_date DATE,
    customer_id TEXT,
    product TEXT,
    category TEXT,
    region TEXT,
    quantity INTEGER,
    unit_price REAL,
    unit_cost REAL,
    discount REAL,
    revenue REAL,
    profit REAL
);

-- Example business questions:
-- 1. Total revenue and profit
SELECT ROUND(SUM(revenue), 2) AS total_revenue,
       ROUND(SUM(profit), 2) AS total_profit
FROM sales;

-- 2. Best selling products by revenue
SELECT product, ROUND(SUM(revenue), 2) AS revenue
FROM sales GROUP BY product ORDER BY revenue DESC;

-- 3. Category performance
SELECT category, SUM(quantity) AS units_sold,
       ROUND(SUM(revenue), 2) AS revenue,
       ROUND(SUM(profit), 2) AS profit
FROM sales GROUP BY category ORDER BY revenue DESC;

-- 4. Region with highest profit
SELECT region, ROUND(SUM(profit), 2) AS profit
FROM sales GROUP BY region ORDER BY profit DESC;
