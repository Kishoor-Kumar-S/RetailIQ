from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.dummy import DummyOperator

default_args = {
    "owner": "kishoor",
    "depends_on_past": False,
    "email_on_failure": False,
    "retries": 2,
    "retry_delay": timedelta(minutes=5),
}

with DAG(
    dag_id="retail_etl_dag",
    default_args=default_args,
    description="RetailIQ end-to-end ETL pipeline",
    schedule_interval="@daily",
    start_date=datetime(2025, 11, 1),
    catchup=False,
    tags=["retail", "etl", "pyspark"],
) as dag:

    start = DummyOperator(task_id="start")

    def extract_data():
        from src.extract.data_loader import load_raw_data
        load_raw_data()

    def transform_customers():
        from src.transform.clean_customers import transform_customers
        transform_customers()

    def transform_products():
        from src.transform.clean_products import transform_products
        transform_products()

    def transform_sales():
        from src.transform.clean_sales import transform_sales
        transform_sales()

    def build_star_schema():
        from src.models.fact_sales import build_fact_sales
        from src.models.dim_customer import build_dim_customer
        from src.models.dim_product import build_dim_product
        build_dim_customer()
        build_dim_product()
        build_fact_sales()

    def load_to_delta():
        from src.load.delta_writer import write_to_delta
        write_to_delta()

    extract_task = PythonOperator(
        task_id="extract_raw_data",
        python_callable=extract_data,
    )

    transform_customers_task = PythonOperator(
        task_id="transform_customers",
        python_callable=transform_customers,
    )

    transform_products_task = PythonOperator(
        task_id="transform_products",
        python_callable=transform_products,
    )

    transform_sales_task = PythonOperator(
        task_id="transform_sales",
        python_callable=transform_sales,
    )

    star_schema_task = PythonOperator(
        task_id="build_star_schema",
        python_callable=build_star_schema,
    )

    load_task = PythonOperator(
        task_id="load_to_delta_lake",
        python_callable=load_to_delta,
    )

    end = DummyOperator(task_id="end")

    # DAG Dependencies
    start >> extract_task
    extract_task >> [transform_customers_task, transform_products_task, transform_sales_task]
    [transform_customers_task, transform_products_task, transform_sales_task] >> star_schema_task
    star_schema_task >> load_task >> end
