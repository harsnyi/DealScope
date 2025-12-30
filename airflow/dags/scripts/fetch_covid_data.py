import os
import sys

import requests
from pyspark.sql import SparkSession
from scripts.utils.logging_config import get_logger
from scripts.utils.schemas import COVID_DATA_SCHEMA

logger = get_logger(os.path.basename(__file__))


def fetch_iso_codes(iso_codes_url: str) -> list:
    """Fetch the iso codes for the top 100 countries.

    Args:
        iso_codes_url: Base url for the Covid Info ISO codes.

    Returns:
        list: List containing the gathered iso codes.

    """
    resp = requests.get(iso_codes_url)
    data = resp.json()["data"]

    if not data:
        raise ValueError("There are no fetched ISO codes to get data from.")

    return data


def fetch_all_data(base_url: str, iso_codes: list, date: str) -> list:
    """Request Covid information of the countries based on the iso codes.

    Args:
        base_url: Base url for the Covid related informations.
        iso_codes: List containing the fetched iso codes.
        date: The exact date the request will target.

    Returns:
        list: List containing the Covid info of different countries.

    """
    all_records = []

    for record in iso_codes:
        iso, name = record.values()
        try:
            logger.info(f"Processing data for {iso}")
            details_url = f"{base_url}?date={date}&iso={iso}"
            resp = requests.get(details_url)
            res_data = resp.json().get("data")

            if res_data:
                res_data["id"] = iso
                all_records.extend([res_data])
        except requests.exceptions.RequestException as e:
            logger.warning(f"Error fetching data for {name}: {e}")
            continue

    return all_records


def main():
    spark = SparkSession.builder.appName("FetchCovidData").getOrCreate()
    output_path = sys.argv[1]
    api_base_url = sys.argv[2]
    date_to_fetch = sys.argv[3]

    reports_url = f"{api_base_url}/reports/total"
    iso_codes_url = f"{api_base_url}/regions?per_page=100"

    iso_codes = fetch_iso_codes(iso_codes_url)
    all_data = fetch_all_data(reports_url, iso_codes, date_to_fetch)

    if all_data:
        df = spark.createDataFrame(all_data, schema=COVID_DATA_SCHEMA)
        df_safe = df.withColumnRenamed("date", "date_col")
        df_safe.write.parquet(output_path, mode="overwrite")
        logger.info("Data was written successfully to parquet!")

    else:
        logger.warning("No data was loaded.")

    spark.stop()


if __name__ == "__main__":
    main()
