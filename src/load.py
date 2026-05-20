import os
import psycopg2
from dotenv import load_dotenv


load_dotenv()


def get_connection():
  return psycopg2.connect(
    host=os.getenv("DB_HOST", "localhost"),
    port=os.getenv("DB_PORT", "5433"),
    database=os.getenv("DB_NAME", "retail_sales_etl"),
    user=os.getenv("DB_USER", "postgres"),
    password=os.getenv("DB_PASSWORD")
  )


def load_sales_data(df):
  """
  Load transformed sales data into PostgreSQL.
  """
  conn = get_connection()
  cur = conn.cursor()

  insert_query = """
    INSERT INTO retail_sales (
      transaction_id,
      order_date,
      product_category,
      product_name,
      units_sold,
      unit_price,
      total_revenue,
      region,
      payment_method,
      revenue_per_unit
    )
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    ON CONFLICT (transaction_id) DO UPDATE SET
      order_date = EXCLUDED.order_date,
      product_category = EXCLUDED.product_category,
      product_name = EXCLUDED.product_name,
      units_sold = EXCLUDED.units_sold,
      unit_price = EXCLUDED.unit_price,
      total_revenue = EXCLUDED.total_revenue,
      region = EXCLUDED.region,
      payment_method = EXCLUDED.payment_method,
      revenue_per_unit = EXCLUDED.revenue_per_unit;
  """

  for _, row in df.iterrows():
    cur.execute(insert_query, (
      row["transaction_id"],
      row["order_date"],
      row["product_category"],
      row["product_name"],
      row["units_sold"],
      row["unit_price"],
      row["total_revenue"],
      row["region"],
      row["payment_method"],
      row["revenue_per_unit"]
    ))

  conn.commit()
  cur.close()
  conn.close()


def get_target_count():
  """
  Get number of rows loaded into target table.
  """
  conn = get_connection()
  cur = conn.cursor()

  cur.execute("SELECT COUNT(*) FROM retail_sales;")
  count = cur.fetchone()[0]

  cur.close()
  conn.close()

  return count


def insert_audit_log(job_name, start_time, end_time, status, source_count, target_count, error_message=None):
  """
  Insert ETL job execution details into audit table.
  """
  conn = get_connection()
  cur = conn.cursor()

  query = """
    INSERT INTO etl_audit_log (
      job_name,
      start_time,
      end_time,
      status,
      source_count,
      target_count,
      error_message
    )
    VALUES (%s, %s, %s, %s, %s, %s, %s);
  """

  cur.execute(query, (
    job_name,
    start_time,
    end_time,
    status,
    source_count,
    target_count,
    error_message
  ))

  conn.commit()
  cur.close()
  conn.close()