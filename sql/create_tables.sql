DROP TABLE IF EXISTS retail_sales;
DROP TABLE IF EXISTS etl_audit_log;

CREATE TABLE retail_sales (
    transaction_id INT PRIMARY KEY,
    order_date DATE NOT NULL,
    product_category VARCHAR(100),
    product_name VARCHAR(255),
    units_sold INT,
    unit_price NUMERIC(10,2),
    total_revenue NUMERIC(12,2),
    region VARCHAR(100),
    payment_method VARCHAR(100),
    revenue_per_unit NUMERIC(10,2),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE etl_audit_log (
    audit_id SERIAL PRIMARY KEY,
    job_name VARCHAR(100),
    start_time TIMESTAMP,
    end_time TIMESTAMP,
    status VARCHAR(20),
    source_count INT,
    target_count INT,
    error_message TEXT
);