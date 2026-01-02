import json
from airflow.sdk import Param
from airflow import DAG
from airflow.providers.amazon.aws.operators.lambda_function import LambdaInvokeFunctionOperator
from datetime import datetime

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

    scrape_task = LambdaInvokeFunctionOperator(
        task_id="invoke_scraper_lambda",
        function_name="scraper-lambda",
        payload=json.dumps({
            "bucket": "{{ params.bucket }}",
            "prefix": "{{ params.prefix }}",
            "config_s3": "{{ params.config_s3 }}"
        }),
        log_type="Tail",
        aws_conn_id="aws_default",
    )
