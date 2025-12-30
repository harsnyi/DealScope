import os
from datetime import datetime

from airflow import DAG
from airflow.providers.apache.spark.operators.spark_submit import SparkSubmitOperator
from airflow.providers.common.sql.operators.sql import SQLExecuteQueryOperator
from airflow.providers.standard.operators.trigger_dagrun import TriggerDagRunOperator

with DAG(
    dag_id="clean_and_load_data_to_warehouse",
    start_date=datetime(2025, 9, 18),
    catchup=False,
    description="Loads the raw data to the Data Warehouse table",
    tags=["Task_4", "Practice"],
    params={
        "postgres_properties": {
            "jdbc_url": os.environ.get("POSTGRES_JDBC_URL"),
            "user": os.environ.get("POSTGRES_USER"),
            "password": os.environ.get("POSTGRES_PASSWORD"),
            "driver": "org.postgresql.Driver",
        },
    },
) as dag:
    create_data_warehouse_schema = SQLExecuteQueryOperator(
        task_id="create_warehouse_schema",
        conn_id="postgres_default",
        sql="""
        CREATE SCHEMA IF NOT EXISTS data_warehouse;
        """,
    )

    load_raw_data_to_warehouse = SparkSubmitOperator(
        task_id="load_raw_data_to_warehouse",
        application="/opt/airflow/dags/scripts/load_raw_data_to_warehouse.py",
        conn_id="spark_default",
        application_args=[
            "{{ params.postgres_properties | tojson }}",
        ],
        packages="org.postgresql:postgresql:42.7.8",
    )

    trigger_raw_tables_drop = TriggerDagRunOperator(
        task_id="trigger_raw_tables_drop",
        trigger_dag_id="clear_raw_tables",
        wait_for_completion=False,
    )

    (
        create_data_warehouse_schema
        >> load_raw_data_to_warehouse
        >> trigger_raw_tables_drop
    )
