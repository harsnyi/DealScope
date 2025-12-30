import os
from datetime import datetime

from airflow import DAG
from airflow.providers.apache.spark.operators.spark_submit import SparkSubmitOperator
from airflow.providers.common.sql.operators.sql import SQLExecuteQueryOperator
from airflow.providers.standard.operators.python import PythonOperator
from scripts.utils.minio import load_minio_data
from scripts.utils.temp_utils import clean_temp_folder

with DAG(
    dag_id="load_country_data_to_postgres",
    start_date=datetime(2025, 9, 10),
    catchup=False,
    description="Loads the fetched country data to Postgres",
    tags=["Task_3", "Practice"],
    params={
        "temp_file_path": "shared-data/tmp/load_country_data_to_postgres",
        "bucket_name": "country-data",
        "postgres_properties": {
            "jdbc_url": os.environ.get("POSTGRES_JDBC_URL"),
            "user": os.environ.get("POSTGRES_USER"),
            "password": os.environ.get("POSTGRES_PASSWORD"),
            "driver": "org.postgresql.Driver",
        },
    },
) as dag:
    create_raw_table_schema = SQLExecuteQueryOperator(
        task_id="create_raw_table_schema",
        conn_id="postgres_default",
        sql="""
        CREATE SCHEMA IF NOT EXISTS raw_tables;
        """,
    )
    create_country_data_table = SQLExecuteQueryOperator(
        task_id="create_country_data_table",
        conn_id="postgres_default",
        sql="""
        CREATE TABLE IF NOT EXISTS raw_tables.country_data (
            id VARCHAR(10),
            iso2Code VARCHAR(5),
            name TEXT,
            region_id VARCHAR(10),
            region_iso2code VARCHAR(5),
            region_value TEXT,
            adminregion_id VARCHAR(10),
            adminregion_iso2code VARCHAR(5),
            adminregion_value TEXT,
            incomeLevel_id VARCHAR(10),
            incomeLevel_iso2code VARCHAR(5),
            incomeLevel_value TEXT,
            lendingType_id VARCHAR(10),
            lendingType_iso2code VARCHAR(5),
            lendingType_value TEXT,
            capitalCity TEXT,
            longitude TEXT,
            latitude TEXT
        );
        """,
    )
    load_data_minio = PythonOperator(
        task_id="load_data_minio",
        python_callable=load_minio_data,
    )

    save_data_to_postgres = SparkSubmitOperator(
        task_id="save_data_to_postgres",
        application="/opt/airflow/dags/scripts/save_raw_data_postgres.py",
        conn_id="spark_default",
        application_args=[
            "{{ params.temp_file_path }}",
            "raw_tables.country_data",
            "{{ params.postgres_properties | tojson }}",
        ],
        packages="org.postgresql:postgresql:42.7.8",
    )

    clean_temp_data = PythonOperator(
        task_id="clean_temp_data",
        python_callable=clean_temp_folder,
    )

    (
        create_raw_table_schema
        >> [create_country_data_table, load_data_minio]
        >> save_data_to_postgres
        >> clean_temp_data
    )
