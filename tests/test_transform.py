import pytest
from pyspark.sql import SparkSession
from pyspark.sql import functions as F

@pytest.fixture(scope="session")
def spark():
    return (
        SparkSession.builder
        .appName("RetailIQ-Tests")
        .master("local[1]")
        .getOrCreate()
    )

def test_revenue_calculation(spark):
    data = [("S001", "C001", "P001", 2, 100.0, 0.1)]
    cols = ["sale_id", "customer_id", "product_id", "quantity", "unit_price", "discount"]
    df = spark.createDataFrame(data, cols)
    df = df.withColumn("revenue", F.round(
        F.col("quantity") * F.col("unit_price") * (1 - F.col("discount")), 2
    ))
    result = df.collect()[0]["revenue"]
    assert result == 180.0, f"Expected 180.0, got {result}"

def test_null_customer_filter(spark):
    data = [("S001", None, "P001"), ("S002", "C002", "P002")]
    cols = ["sale_id", "customer_id", "product_id"]
    df = spark.createDataFrame(data, cols)
    df_clean = df.filter(F.col("customer_id").isNotNull())
    assert df_clean.count() == 1

def test_deduplication(spark):
    data = [("S001", "C001"), ("S001", "C001"), ("S002", "C002")]
    cols = ["sale_id", "customer_id"]
    df = spark.createDataFrame(data, cols)
    df_dedup = df.dropDuplicates(["sale_id"])
    assert df_dedup.count() == 2
