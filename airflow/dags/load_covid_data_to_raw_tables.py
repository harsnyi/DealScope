import os
from datetime import datetime

from airflow import DAG
from airflow.providers.apache.spark.operators.spark_submit import SparkSubmitOperator
from airflow.providers.common.sql.operators.sql import SQLExecuteQueryOperator
from airflow.providers.standard.operators.python import PythonOperator
from scripts.utils.minio import load_minio_data
from scripts.utils.temp_utils import clean_temp_folder

with DAG(
    dag_id="load_covid_data_to_postgres",
    start_date=datetime(2025, 9, 10),
    catchup=False,
    description="Loads the fetched covid data to Postgres",
    tags=["Task_3", "Practice"],
    params={
        "temp_file_path": "shared-data/tmp/load_covid_data_to_postgres",
        "bucket_name": "covid-data",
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

    create_covid_table = SQLExecuteQueryOperator(
        task_id="create_covid_table",
        conn_id="postgres_default",
        sql="""
        CREATE TABLE IF NOT EXISTS raw_tables.covid_data (
            id VARCHAR(10),
            date_col VARCHAR(50),
            last_update VARCHAR(50),
            confirmed INTEGER,
            confirmed_diff INTEGER,
            deaths INTEGER,
            deaths_diff INTEGER,
            recovered INTEGER,
            recovered_diff INTEGER,
            active INTEGER,
            active_diff INTEGER,
            fatality_rate VARCHAR(50)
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
            "raw_tables.covid_data",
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
        >> [create_covid_table, load_data_minio]
        >> save_data_to_postgres
        >> clean_temp_data
    )
