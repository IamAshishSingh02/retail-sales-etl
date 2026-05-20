def run_quality_checks(df):
  """
  Run basic data quality checks before loading data into PostgreSQL.
  """

  if df.empty:
    raise ValueError("Data quality failed: DataFrame is empty")

  if df["transaction_id"].isnull().any():
    raise ValueError("Data quality failed: transaction_id contains null values")

  if df["transaction_id"].duplicated().any():
    raise ValueError("Data quality failed: duplicate transaction_id found")

  if df["order_date"].isnull().any():
    raise ValueError("Data quality failed: order_date contains null values")

  if (df["units_sold"] <= 0).any():
    raise ValueError("Data quality failed: units_sold must be greater than 0")

  if (df["unit_price"] <= 0).any():
    raise ValueError("Data quality failed: unit_price must be greater than 0")

  if (df["total_revenue"] < 0).any():
    raise ValueError("Data quality failed: total_revenue cannot be negative")

  expected_revenue = df["units_sold"] * df["unit_price"]
  revenue_difference = (expected_revenue - df["total_revenue"]).abs()

  if (revenue_difference > 0.05).any():
    raise ValueError("Data quality failed: total_revenue does not match units_sold * unit_price")

  return True