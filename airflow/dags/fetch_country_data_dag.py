from datetime import datetime

from airflow import DAG
from airflow.providers.apache.spark.operators.spark_submit import SparkSubmitOperator
from airflow.providers.standard.operators.python import PythonOperator
from airflow.providers.standard.operators.trigger_dagrun import TriggerDagRunOperator
from scripts.utils.minio import upload_to_minio
from scripts.utils.temp_utils import clean_temp_folder

current_ts = datetime.now().strftime("%Y-%m-%d-%H-%M-%S")
with DAG(
    dag_id="fetch_country_data",
    start_date=datetime(2025, 9, 18),
    schedule="@monthly",
    catchup=False,
    description="Fetch Country related data with the Worldbank API",
    tags=["Task_2", "Practice"],
    params={
        "temp_file_path": "shared-data/tmp/fetch_country_data",
        "bucket_name": "country-data",
        "object_key": current_ts,
        "api_base_url": "https://api.worldbank.org/v2/country?format=json",
    },
) as dag:
    ingest_country_data = SparkSubmitOperator(
        task_id="ingest_country_data",
        application="/opt/airflow/dags/scripts/fetch_country_data.py",
        conn_id="spark_default",
        application_args=["{{ params.temp_file_path }}", "{{ params.api_base_url }}"],
    )

    upload_data_to_minio = PythonOperator(
        task_id="upload_data_to_minio",
        python_callable=upload_to_minio,
        op_kwargs={"extension": ".parquet"},
    )

    clean_temp_data = PythonOperator(
        task_id="clean_temp_data",
        python_callable=clean_temp_folder,
    )

    trigger_raw_data_load = TriggerDagRunOperator(
        task_id="trigger_raw_data_load",
        trigger_dag_id="load_country_data_to_postgres",
        wait_for_completion=False,
        conf={
            "object_key": "{{ params.object_key }}",
        },
    )

    (
        ingest_country_data
        >> upload_data_to_minio
        >> clean_temp_data
        >> trigger_raw_data_load
    )
