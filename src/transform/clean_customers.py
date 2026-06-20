from pyspark.sql import functions as F
from src.extract.data_loader import get_spark_session
import logging

logger = logging.getLogger(__name__)

def transform_customers():
    spark = get_spark_session()
    df = spark.table("raw_customers")

    df_clean = (
        df.dropDuplicates(["customer_id"])
          .filter(F.col("customer_id").isNotNull())
          .withColumn("name", F.initcap(F.trim(F.col("name"))))
          .withColumn("city", F.trim(F.col("city")))
          .withColumn("segment", F.upper(F.col("segment")))
          .withColumn("ingested_at", F.current_timestamp())
    )

    logger.info(f"Transformed {df_clean.count()} customer records.")
    df_clean.createOrReplaceTempView("clean_customers")
    return df_clean
