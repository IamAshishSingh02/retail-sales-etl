# Retail Sales ETL Pipeline

A robust Python-based Extract, Transform, Load (ETL) pipeline designed to process and load online retail sales data into a PostgreSQL database with comprehensive data quality validation.

## Overview

This project implements a complete ETL workflow that:

- **Extracts** raw sales data from CSV files
- **Transforms** data with cleaning, standardization, and validation
- **Loads** processed data into PostgreSQL with audit logging
- **Validates** data quality at multiple stages
- **Logs** all pipeline activities for monitoring and debugging

## Architecture
![ETL Pipeline Architecture](diagrams/etl-pipeline-architecture.png)

## Features

- **Data Extraction**: Read raw sales data from CSV files
- **Data Transformation**:
  - Standardize column names
  - Remove duplicates
  - Convert data types (dates, numerics)
  - Clean and trim text fields
  - Handle missing values
  - Calculate derived metrics (revenue per unit)
- **Data Quality Checks**:
  - Validate no null values in critical fields
  - Detect duplicate transaction IDs
  - Verify numeric constraints (positive values)
  - Validate revenue calculations (units × price)
- **Data Loading**: Persist transformed data to PostgreSQL
- **Audit Logging**: Track job execution status, timestamps, row counts, and errors
- **Comprehensive Logging**: Pipeline activity logs to file for troubleshooting

## Project Structure

```
retail-sales-etl/
├── README.md                      # Project documentation
├── requirements.txt               # Python dependencies
├── config/                        # Configuration directory
├── data/
│   ├── raw/                       # Raw input CSV files
│   │   └── online_sales.csv
│   └── processed/                 # Cleaned output CSV files
│       └── cleaned_online_sales.csv
├── logs/                          # Pipeline execution logs
│   └── pipeline.log
├── sql/                           # Database setup scripts
│   ├── create_tables.sql          # Table creation and schema
│   └── validation_queries.sql     # SQL queries for validation
└── src/                           # Python source code
    ├── main.py                    # ETL pipeline orchestration
    ├── extract.py                 # Data extraction logic
    ├── transform.py               # Data transformation logic
    ├── quality_checks.py          # Data validation logic
    └── load.py                    # Data loading logic
```

## Installation

### Prerequisites

- Python 3.7+
- PostgreSQL 12+

### Setup

1. **Clone the repository**

   ```bash
   git clone <repository-url>
   cd retail-sales-etl
   ```

2. **Create a virtual environment**

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   Create a `.env` file in the project root with your PostgreSQL credentials:

   ```
   DB_HOST=localhost
   DB_PORT=5432
   DB_NAME=retail_sales_db
   DB_USER=postgres
   DB_PASSWORD=your_password
   ```

5. **Initialize the database**
   ```bash
   psql -U postgres -f sql/create_tables.sql
   ```

## Usage

### Running the ETL Pipeline

Execute the main pipeline script:

```bash
python src/main.py
```

The pipeline will:

1. Extract data from `data/raw/online_sales.csv`
2. Transform and clean the data
3. Run quality checks
4. Save processed data to `data/processed/cleaned_online_sales.csv`
5. Load data into PostgreSQL
6. Log audit information and execution details

### Checking Logs

View pipeline execution logs:

```bash
tail -f logs/pipeline.log
```

### Running SQL Validation Queries

Validate loaded data:

```bash
psql -U postgres -d retail_sales_db -f sql/validation_queries.sql
```

## Database Schema

### retail_sales Table

| Column           | Type          | Description                      |
| ---------------- | ------------- | -------------------------------- |
| transaction_id   | INT (PK)      | Unique transaction identifier    |
| order_date       | DATE          | Date of the transaction          |
| product_category | VARCHAR(100)  | Product category                 |
| product_name     | VARCHAR(255)  | Product name                     |
| units_sold       | INT           | Quantity sold                    |
| unit_price       | NUMERIC(10,2) | Price per unit                   |
| total_revenue    | NUMERIC(12,2) | Total revenue (units × price)    |
| region           | VARCHAR(100)  | Geographic region                |
| payment_method   | VARCHAR(100)  | Payment method used              |
| revenue_per_unit | NUMERIC(10,2) | Derived metric (revenue ÷ units) |
| created_at       | TIMESTAMP     | Record creation timestamp        |

### etl_audit_log Table

Tracks all pipeline executions:

| Column        | Type         | Description                       |
| ------------- | ------------ | --------------------------------- |
| audit_id      | SERIAL (PK)  | Audit log identifier              |
| job_name      | VARCHAR(100) | Pipeline job name                 |
| start_time    | TIMESTAMP    | Job start time                    |
| end_time      | TIMESTAMP    | Job end time                      |
| status        | VARCHAR(20)  | Execution status (SUCCESS/FAILED) |
| source_count  | INT          | Number of records extracted       |
| target_count  | INT          | Number of records loaded          |
| error_message | TEXT         | Error details if failed           |

## Data Quality Checks

The pipeline validates the following conditions:

✓ No empty DataFrames  
✓ transaction_id has no null values  
✓ No duplicate transaction IDs  
✓ order_date has no null values  
✓ units_sold > 0  
✓ unit_price > 0  
✓ total_revenue ≥ 0  
✓ Revenue calculation accuracy: |expected_revenue - total_revenue| ≤ 0.05

If any check fails, the pipeline halts and logs the error.

## Dependencies

- **pandas**: Data manipulation and CSV operations
- **psycopg2-binary**: PostgreSQL database adapter
- **python-dotenv**: Environment variable management

See [requirements.txt](requirements.txt) for specific versions.

## Error Handling

The pipeline includes comprehensive error handling:

- Catches all exceptions during pipeline execution
- Logs detailed error messages
- Records failed pipeline attempts in the audit log
- Ensures pipeline status is always tracked for monitoring

## Monitoring and Maintenance

### View Audit Logs

```sql
SELECT * FROM etl_audit_log ORDER BY start_time DESC LIMIT 10;
```

### Check Data Quality

```sql
SELECT COUNT(*) as total_records FROM retail_sales;
SELECT COUNT(DISTINCT transaction_id) as unique_transactions FROM retail_sales;
```
