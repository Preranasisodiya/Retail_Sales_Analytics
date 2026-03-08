-- Total revenue
SELECT SUM(total_amount) AS total_revenue
FROM fact_sales;

-- Revenue by product category
SELECT p.product_category,
       SUM(f.total_amount) AS revenue
FROM fact_sales f
JOIN dim_product p
  ON f.product_id = p.product_id
GROUP BY p.product_category;

SELECT *
FROM fact_sales;
