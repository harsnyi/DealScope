import os
from datetime import datetime

from airflow import DAG
from airflow.providers.apache.spark.operators.spark_submit import SparkSubmitOperator
from airflow.providers.standard.operators.python import PythonOperator
from scripts.utils.minio import upload_to_minio
from scripts.utils.temp_utils import clean_temp_folder

current_ts = datetime.now().strftime("%Y-%m-%d-%H-%M-%S")
with DAG(
    dag_id="load_insight_to_minio",
    start_date=datetime(2025, 9, 18),
    catchup=False,
    description="Loads the insight from the warehouse to MinIO",
    tags=["Task_5", "Practice"],
    params={
        "temp_file_path": "shared-data/tmp/load_insight_to_minio",
        "bucket_name": "insights-data",
        "object_key": current_ts,
        "postgres_properties": {
            "jdbc_url": os.environ.get("POSTGRES_JDBC_URL"),
            "user": os.environ.get("POSTGRES_USER"),
            "password": os.environ.get("POSTGRES_PASSWORD"),
            "driver": "org.postgresql.Driver",
        },
    },
) as dag:
    generate_insight = SparkSubmitOperator(
        task_id="generate_insight",
        application="/opt/airflow/dags/scripts/load_insight_to_csv.py",
        conn_id="spark_default",
        application_args=[
            "{{ params.temp_file_path }}",
            "{{ params.postgres_properties | tojson }}",
        ],
        packages="org.postgresql:postgresql:42.7.8",
    )

    upload_insight_to_minio = PythonOperator(
        task_id="upload_insight_to_minio",
        python_callable=upload_to_minio,
        op_kwargs={"extension": ".csv"},
    )

    clean_temp_data = PythonOperator(
        task_id="clean_temp_data",
        python_callable=clean_temp_folder,
    )

    generate_insight >> upload_insight_to_minio >> clean_temp_data
