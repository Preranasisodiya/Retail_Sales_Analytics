--1. REVENUE KPIs

-- KPI 1.1: Total Revenue
SELECT 
    SUM(total_amount) AS total_revenue
FROM fact_sales;

--KPI 1.2: Daily Revenue Trend
SELECT
    d.full_date,
    SUM(f.total_amount) AS daily_revenue
FROM fact_sales f
JOIN dim_date d 
    ON f.date_id = d.date_id
GROUP BY d.full_date
ORDER BY d.full_date;

-- KPI 1.3: Daily Revenue with Running Total
SELECT
    d.full_date,
    SUM(f.total_amount) AS daily_revenue,
    SUM(SUM(f.total_amount)) 
        OVER (ORDER BY d.full_date) AS running_revenue
FROM fact_sales f
JOIN dim_date d 
    ON f.date_id = d.date_id
GROUP BY d.full_date
ORDER BY d.full_date;

--2. TIME-BASED KPIs

--KPI 2.1: Monthly Revenue
SELECT
    d.year,
    d.month,
    SUM(f.total_amount) AS monthly_revenue
FROM fact_sales f
JOIN dim_date d 
    ON f.date_id = d.date_id
GROUP BY d.year, d.month
ORDER BY d.year, d.month;

--KPI 2.2: Month-over-Month Growth
SELECT
    year,
    month,
    monthly_revenue,
    monthly_revenue -
    LAG(monthly_revenue) OVER (ORDER BY year, month) AS revenue_growth
FROM (
    SELECT
        d.year,
        d.month,
        SUM(f.total_amount) AS monthly_revenue
    FROM fact_sales f
    JOIN dim_date d 
        ON f.date_id = d.date_id
    GROUP BY d.year, d.month
) AS t;

--3. PRODUCT PERFORMANCE KPIs

--KPI 3.1: Revenue by Product Category
SELECT
    p.product_category,
    SUM(f.total_amount) AS revenue
FROM fact_sales f
JOIN dim_product p 
    ON f.product_id = p.product_id
GROUP BY p.product_category
ORDER BY revenue DESC;

--KPI 3.2: Top Category by Revenue
SELECT
    p.product_category,
    SUM(f.total_amount) AS revenue
FROM fact_sales f
JOIN dim_product p 
    ON f.product_id = p.product_id
GROUP BY p.product_category
ORDER BY revenue DESC
LIMIT 1;

--KPI 3.3: Category Revenue Contribution %
SELECT
    p.product_category,
    SUM(f.total_amount) AS category_revenue,
    ROUND(
        SUM(f.total_amount) * 100.0 /
        SUM(SUM(f.total_amount)) OVER (), 2
    ) AS revenue_pct
FROM fact_sales f
JOIN dim_product p 
    ON f.product_id = p.product_id
GROUP BY p.product_category;

--4. CUSTOMER KPIs

--KPI 4.1: Customer Lifetime Value
SELECT
    customer_id,
    SUM(total_amount) AS lifetime_value
FROM fact_sales
GROUP BY customer_id
ORDER BY lifetime_value DESC;

--KPI 4.2: Average Order Value
SELECT
    customer_id,
    COUNT(transaction_id) AS total_orders,
    SUM(total_amount) AS total_spend,
    ROUND(
        SUM(total_amount) * 1.0 / COUNT(transaction_id), 2
    ) AS avg_order_value
FROM fact_sales
GROUP BY customer_id;

--KPI 4.3: Revenue by Gender
SELECT
    c.gender,
    SUM(f.total_amount) AS revenue
FROM fact_sales f
JOIN dim_customer c 
    ON f.customer_id = c.customer_id
GROUP BY c.gender
ORDER BY revenue DESC;

--KPI 4.4: Revenue by Age Group
SELECT
    CASE
        WHEN age < 25 THEN 'Under 25'
        WHEN age BETWEEN 25 AND 40 THEN '25-40'
        ELSE '40+'
    END AS age_group,
    SUM(f.total_amount) AS revenue
FROM fact_sales f
JOIN dim_customer c 
    ON f.customer_id = c.customer_id
GROUP BY age_group
ORDER BY revenue DESC;

-- Total Quantity Sold per Category
SELECT
    p.product_category,
    SUM(f.quantity) AS total_quantity_sold
FROM fact_sales f
JOIN dim_product p 
    ON f.product_id = p.product_id
GROUP BY p.product_category
ORDER BY total_quantity_sold DESC;

--Best Performing Month
SELECT
    d.year,
    d.month,
    SUM(f.total_amount) AS revenue
FROM fact_sales f
JOIN dim_date d 
    ON f.date_id = d.date_id
GROUP BY d.year, d.month
ORDER BY revenue DESC
LIMIT 1;









