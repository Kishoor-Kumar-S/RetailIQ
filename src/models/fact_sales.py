from pyspark.sql import functions as F
from src.extract.data_loader import get_spark_session
import logging

logger = logging.getLogger(__name__)

def build_fact_sales():
    spark = get_spark_session()

    fact_df = spark.sql("""
        SELECT
            s.sale_id,
            s.customer_id,
            s.product_id,
            DATE_FORMAT(s.sale_date, 'yyyyMMdd') AS date_id,
            s.quantity,
            s.unit_price,
            s.discount,
            s.revenue,
            s.sale_date,
            s.ingested_at
        FROM clean_sales s
    """)

    logger.info(f"Built fact_sales with {fact_df.count()} rows.")
    fact_df.createOrReplaceTempView("fact_sales")
    return fact_df
