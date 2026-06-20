from pyspark.sql import SparkSession
import logging

logger = logging.getLogger(__name__)

def get_spark_session():
    return (
        SparkSession.builder
        .appName("RetailIQ")
        .config("spark.sql.extensions", "io.delta.sql.DeltaSparkSessionExtension")
        .config("spark.sql.catalog.spark_catalog", "org.apache.spark.sql.delta.catalog.DeltaCatalog")
        .getOrCreate()
    )

def load_raw_data():
    spark = get_spark_session()
    logger.info("Loading raw data...")

    customers_df = spark.read.option("header", True).csv("data/raw/customers.csv")
    products_df  = spark.read.option("header", True).csv("data/raw/products.csv")
    sales_df     = spark.read.option("header", True).csv("data/raw/sales.csv")

    customers_df.createOrReplaceTempView("raw_customers")
    products_df.createOrReplaceTempView("raw_products")
    sales_df.createOrReplaceTempView("raw_sales")

    logger.info(f"Loaded {customers_df.count()} customers, {products_df.count()} products, {sales_df.count()} sales records.")
    return customers_df, products_df, sales_df
