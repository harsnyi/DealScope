from datetime import datetime

from airflow import DAG
from airflow.providers.common.sql.operators.sql import SQLExecuteQueryOperator

with DAG(
    dag_id="clear_raw_tables",
    start_date=datetime(2025, 9, 18),
    catchup=False,
    description="Drops the raw tables after data warehouse insertion.",
    tags=["Task_6", "Practice"],
) as dag:
    drop_covid_data_table = SQLExecuteQueryOperator(
        task_id="drop_covid_data_table",
        conn_id="postgres_default",
        sql="""
        DROP TABLE IF EXISTS raw_tables.covid_data;
        """,
    )

    drop_country_data_table = SQLExecuteQueryOperator(
        task_id="drop_country_data_table",
        conn_id="postgres_default",
        sql="""
        DROP TABLE IF EXISTS raw_tables.country_data;
        """,
    )

    drop_covid_data_table >> drop_country_data_table
