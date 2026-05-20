-- Row count validation
SELECT COUNT(*) AS retail_sales_count
FROM retail_sales;

-- Audit log validation
SELECT 
  job_name,
  status,
  source_count,
  target_count,
  error_message
FROM etl_audit_log
ORDER BY audit_id DESC
LIMIT 5;

-- Revenue validation
SELECT COUNT(*) AS mismatched_revenue_rows
FROM retail_sales
WHERE ABS((units_sold * unit_price) - total_revenue) > 0.05;

-- Revenue by region
SELECT 
  region,
  ROUND(SUM(total_revenue), 2) AS total_revenue
FROM retail_sales
GROUP BY region
ORDER BY total_revenue DESC;

-- Revenue by product category
SELECT 
  product_category,
  ROUND(SUM(total_revenue), 2) AS total_revenue
FROM retail_sales
GROUP BY product_category
ORDER BY total_revenue DESC;

-- Payment method distribution
SELECT 
  payment_method,
  COUNT(*) AS transaction_count,
  ROUND(SUM(total_revenue), 2) AS total_revenue
FROM retail_sales
GROUP BY payment_method
ORDER BY total_revenue DESC;