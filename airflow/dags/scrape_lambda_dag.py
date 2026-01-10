import json
from airflow.sdk import Param
from airflow import DAG
from airflow.providers.amazon.aws.operators.lambda_function import LambdaInvokeFunctionOperator
from datetime import datetime
from airflow.providers.amazon.aws.sensors.s3 import S3KeySensor

default_args = {
    "owner": "airflow",
    "depends_on_past": False,
    "retries": 1,
}

with DAG(
    dag_id="scraper_lambda_dag",
    default_args=default_args,
    start_date=datetime(2026, 1, 1),
    catchup=False,
    params={
        "bucket": Param("deal-scope-data", type="string"),
        "prefix": Param("raw_html", type="string"),
        "config_s3": Param("s3://deal-scope-data/config/category_config.yaml", type="string"),
    },
) as dag:

    invoke_scraper = LambdaInvokeFunctionOperator(
        task_id="invoke_scraper_lambda",
        function_name="scraper-lambda",
        invocation_type="Event",
        payload=json.dumps({
            "bucket": "{{ params.bucket }}",
            "prefix": "{{ params.prefix }}",
            "config_s3": "{{ params.config_s3 }}"
        }),
        log_type="Tail",
        aws_conn_id="aws_default",
    )

    wait_for_raw_data = S3KeySensor(
        task_id="wait_for_scraped_html",
        bucket_name="deal-scope-data",
        bucket_key="raw_html/{{ ds }}/*",
        wildcard_match=True,
        poke_interval=30,
        timeout=3600,
    )
    
    invoke_scraper >> wait_for_raw_data

