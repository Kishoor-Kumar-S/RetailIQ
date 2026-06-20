from src.extract.data_loader import get_spark_session
import logging

logger = logging.getLogger(__name__)

DELTA_BASE_PATH = "data/processed"

def write_to_delta():
    spark = get_spark_session()

    tables = {
        "fact_sales":    f"{DELTA_BASE_PATH}/fact_sales",
        "dim_customer":  f"{DELTA_BASE_PATH}/dim_customer",
        "dim_product":   f"{DELTA_BASE_PATH}/dim_product",
    }

    for table_name, path in tables.items():
        df = spark.table(table_name)
        (
            df.write
              .format("delta")
              .mode("overwrite")
              .option("overwriteSchema", "true")
              .save(path)
        )
        logger.info(f"Written {table_name} → {path} ({df.count()} rows)")
