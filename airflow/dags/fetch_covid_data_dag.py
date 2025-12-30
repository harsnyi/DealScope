from datetime import datetime

from airflow import DAG
from airflow.providers.standard.operators.python import PythonOperator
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

    clean_temp_data = PythonOperator(
        task_id="clean_temp_data",
        python_callable=clean_temp_folder,
    )


    (
        clean_temp_data
    )
