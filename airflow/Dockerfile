FROM apache/airflow:3.0.6

USER root

RUN apt-get update \
    && apt-get install -y default-jdk wget \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

USER airflow
RUN pip install --no-cache-dir "apache-airflow[postgres,apache.spark]" pyspark==4.0.0
RUN pip install --no-cache-dir apache-airflow-providers-postgres minio psycopg2-binary

ENV PYTHONPATH="/opt/airflow/dags:/opt/airflow:${PYTHONPATH}"