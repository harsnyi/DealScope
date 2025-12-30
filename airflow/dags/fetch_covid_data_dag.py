from datetime import datetime

from airflow import DAG
from airflow.providers.apache.spark.operators.spark_submit import SparkSubmitOperator
from airflow.providers.standard.operators.python import PythonOperator
from airflow.providers.standard.operators.trigger_dagrun import TriggerDagRunOperator
from scripts.utils.minio import upload_to_minio
from scripts.utils.temp_utils import clean_temp_folder

current_ts = datetime.now().strftime("%Y-%m-%d-%H-%M-%S")
with (
    DAG(
        dag_id="fetch_covid_data",
        start_date=datetime(2025, 9, 18),
        schedule="@daily",
        catchup=False,
        description="Covid Data ingestion, saving to MinIO",
        tags=["Task_1", "Practice"],
        params={
            "temp_file_path": "shared-data/tmp/fetch_covid_data",
            "bucket_name": "covid-data",
            "object_key": current_ts,
            "api_base_url": "https://covid-api.com/api",
            "date_to_fetch": "2020-03-14",  # In production, this would be a dynamic value, for testing it contains lot of records
        },
    ) as dag
):
    ingest_covid_data = SparkSubmitOperator(
        task_id="ingest_covid_data",
        application="/opt/airflow/dags/scripts/fetch_covid_data.py",
        conn_id="spark_default",
        application_args=[
            "{{ params.temp_file_path }}",
            "{{ params.api_base_url }}",
            "{{ params.date_to_fetch }}",
        ],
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
        trigger_dag_id="load_covid_data_to_postgres",
        wait_for_completion=False,
        conf={
            "object_key": "{{ params.object_key }}",
        },
    )

    (
        ingest_covid_data
        >> upload_data_to_minio
        >> clean_temp_data
        >> trigger_raw_data_load
    )
