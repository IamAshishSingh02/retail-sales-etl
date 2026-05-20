import logging
from datetime import datetime

from extract import extract_sales_data
from transform import transform_sales_data
from quality_checks import run_quality_checks
from load import load_sales_data, insert_audit_log, get_target_count


logging.basicConfig(
  filename="logs/pipeline.log",
  level=logging.INFO,
  format="%(asctime)s - %(levelname)s - %(message)s"
)

RAW_FILE_PATH = "data/raw/online_sales.csv"
PROCESSED_FILE_PATH = "data/processed/cleaned_online_sales.csv"
JOB_NAME = "retail_sales_etl_pipeline"


def main():
  start_time = datetime.now()
  source_count = 0
  target_count = 0

  try:
    logging.info("ETL pipeline started")

    # Extract
    raw_df = extract_sales_data(RAW_FILE_PATH)
    source_count = len(raw_df)
    logging.info(f"Extracted {source_count} rows from source file")

    # Transform
    transformed_df = transform_sales_data(raw_df)
    logging.info("Transformation completed")

    # Data quality checks
    run_quality_checks(transformed_df)
    logging.info("Data quality checks passed")

    # Save processed data
    transformed_df.to_csv(PROCESSED_FILE_PATH, index=False)
    logging.info("Processed file saved")

    # Load into PostgreSQL
    load_sales_data(transformed_df)
    target_count = get_target_count()
    logging.info(f"Target table row count: {target_count}")

    end_time = datetime.now()

    insert_audit_log(
      JOB_NAME,
      start_time,
      end_time,
      "SUCCESS",
      source_count,
      target_count,
      None
    )

    logging.info("ETL pipeline completed successfully")

  except Exception as e:
    end_time = datetime.now()
    error_message = str(e)

    logging.error(f"ETL pipeline failed: {error_message}")

    insert_audit_log(
      JOB_NAME,
      start_time,
      end_time,
      "FAILED",
      source_count,
      target_count,
      error_message
    )

    raise


if __name__ == "__main__":
  main()