import json
import sys

from pyspark.sql import SparkSession


def main():
    spark = SparkSession.builder.appName("LoadRawDataToWarehouse").getOrCreate()
    connection_props = json.loads(sys.argv[1])

    jdbc_url = connection_props.get("jdbc_url")

    covid_df = spark.read.jdbc(
        url=jdbc_url,
        table="raw_tables.covid_data",
        properties=connection_props,
    )

    country_df = spark.read.jdbc(
        url=jdbc_url,
        table="raw_tables.country_data",
        properties=connection_props,
    )

    result_df = (
        covid_df.join(country_df, on="id", how="inner").dropDuplicates().na.drop()
    )

    result_df.write.jdbc(
        url=jdbc_url,
        table="data_warehouse.covid_info",
        mode="append",
        properties=connection_props,
    )

    spark.stop()


if __name__ == "__main__":
    main()
