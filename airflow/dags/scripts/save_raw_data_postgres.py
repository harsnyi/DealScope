import json
import sys

from pyspark.sql import SparkSession


def main():
    spark = SparkSession.builder.appName("SaveRawDataToPostgres").getOrCreate()
    temp_file_path = sys.argv[1]
    selected_table = sys.argv[2]
    connection_props = json.loads(sys.argv[3])

    df = spark.read.parquet(temp_file_path)

    jdbc_url = connection_props.get("jdbc_url")

    df.write.jdbc(
        url=jdbc_url,
        table=selected_table,
        mode="append",
        properties=connection_props,
    )

    spark.stop()


if __name__ == "__main__":
    main()
