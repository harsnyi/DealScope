FROM apache/airflow:3.1.5

USER airflow

RUN pip install --no-cache-dir \
    apache-airflow-providers-postgres \
    apache-airflow-providers-amazon \
    psycopg2-binary

ENV PYTHONPATH="/opt/airflow/dags:/opt/airflow:${PYTHONPATH}"
