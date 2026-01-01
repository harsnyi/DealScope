FROM apache/airflow:3.1.5

USER root

RUN apt-get update \
    && apt-get install -y default-jdk wget \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

USER airflow

RUN pip install --no-cache-dir \
    apache-airflow-providers-postgres \
    psycopg2-binary

ENV PYTHONPATH="/opt/airflow/dags:/opt/airflow:${PYTHONPATH}"
