import json
import sys

from pyspark.sql import SparkSession
from pyspark.sql import functions as f


def main():
    spark = SparkSession.builder.appName("LoadInsightsToCsv").getOrCreate()
    temp_file_path = sys.argv[1]
    connection_props = json.loads(sys.argv[2])

    jdbc_url = connection_props.get("jdbc_url")

    covid_info_df = spark.read.jdbc(
        url=jdbc_url,
        table="data_warehouse.covid_info",
        properties=connection_props,
    )

    covid_info_df = (
        covid_info_df.select(
            "id", "date_col", "confirmed", "deaths", "incomelevel_value"
        )
        .sort(f.col("deaths"), ascending=False)
        .limit(15)
    )

    covid_info_df.coalesce(1).write.option("header", "true").csv(f"{temp_file_path}")

    spark.stop()


if __name__ == "__main__":
    main()
