import pandas as pd

def transform_sales_data(df: pd.DataFrame) -> pd.DataFrame:
  """
  Clean and transform raw online sales data.
  """

  # Standardize column names
  df = df.rename(columns={
    "Transaction ID": "transaction_id",
    "Date": "order_date",
    "Product Category": "product_category",
    "Product Name": "product_name",
    "Units Sold": "units_sold",
    "Unit Price": "unit_price",
    "Total Revenue": "total_revenue",
    "Region": "region",
    "Payment Method": "payment_method"
  })

  # Remove duplicate rows
  df = df.drop_duplicates()

  # Convert date column
  df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce").dt.date

  # Convert numeric columns
  df["transaction_id"] = pd.to_numeric(df["transaction_id"], errors="coerce")
  df["units_sold"] = pd.to_numeric(df["units_sold"], errors="coerce")
  df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")
  df["total_revenue"] = pd.to_numeric(df["total_revenue"], errors="coerce")

  # Clean text columns
  text_columns = ["product_category", "product_name", "region", "payment_method"]
  for col in text_columns:
    df[col] = df[col].astype(str).str.strip()

  # Handle missing numeric values
  df["units_sold"] = df["units_sold"].fillna(0).astype(int)
  df["unit_price"] = df["unit_price"].fillna(0)
  df["total_revenue"] = df["total_revenue"].fillna(0)

  # Drop rows without transaction_id
  df = df.dropna(subset=["transaction_id"])
  df["transaction_id"] = df["transaction_id"].astype(int)

  # Create derived column
  df["revenue_per_unit"] = df["total_revenue"] / df["units_sold"]

  # Handle division issues
  df["revenue_per_unit"] = df["revenue_per_unit"].replace([float("inf"), -float("inf")], 0)
  df["revenue_per_unit"] = df["revenue_per_unit"].fillna(0)

  return df