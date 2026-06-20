from pyspark.sql import functions as F
from src.extract.data_loader import get_spark_session
import logging

logger = logging.getLogger(__name__)

def transform_sales():
    spark = get_spark_session()
    df = spark.table("raw_sales")

    df_clean = (
        df.dropDuplicates(["sale_id"])
          .filter(F.col("sale_id").isNotNull() & F.col("customer_id").isNotNull())
          .withColumn("quantity", F.col("quantity").cast("integer"))
          .withColumn("unit_price", F.col("unit_price").cast("double"))
          .withColumn("discount", F.col("discount").cast("double"))
          .withColumn("revenue", F.round(
              F.col("quantity") * F.col("unit_price") * (1 - F.col("discount")), 2
          ))
          .withColumn("sale_date", F.to_date(F.col("sale_date"), "yyyy-MM-dd"))
          .filter(F.col("revenue") > 0)
          .withColumn("ingested_at", F.current_timestamp())
    )

    logger.info(f"Transformed {df_clean.count()} sales records.")
    df_clean.createOrReplaceTempView("clean_sales")
    return df_clean
