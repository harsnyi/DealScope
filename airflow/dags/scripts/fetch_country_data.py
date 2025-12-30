import os
import sys

import requests
from pyspark.sql import SparkSession
from scripts.utils.logging_config import get_logger
from scripts.utils.schemas import COUNTRY_DATA_SCHEMA

logger = get_logger(os.path.basename(__file__))


def flatten_country_data(entry: dict) -> dict:
    """Flatten the nested country data dictionary for easier handling.

    Args:
        entry: One line of nested entry dictionary.

    Returns:
        dict: Flattened dictionary.

    """

    return {
        "id": entry["id"],
        "iso2Code": entry["iso2Code"],
        "name": entry["name"],
        "region_id": entry["region"]["id"],
        "region_iso2code": entry["region"]["iso2code"],
        "region_value": entry["region"]["value"],
        "adminregion_id": entry["adminregion"]["id"],
        "adminregion_iso2code": entry["adminregion"]["iso2code"],
        "adminregion_value": entry["adminregion"]["value"],
        "incomeLevel_id": entry["incomeLevel"]["id"],
        "incomeLevel_iso2code": entry["incomeLevel"]["iso2code"],
        "incomeLevel_value": entry["incomeLevel"]["value"],
        "lendingType_id": entry["lendingType"]["id"],
        "lendingType_iso2code": entry["lendingType"]["iso2code"],
        "lendingType_value": entry["lendingType"]["value"],
        "capitalCity": entry["capitalCity"],
        "longitude": entry["longitude"],
        "latitude": entry["latitude"],
    }


def fetch_all_data(base_url: str) -> list:
    """Fetch all the country related data by the base_url page by page.

    Args:
        base_url: Base url for the Country information API.

    Returns:
        list: The list containing the records of country data.

    """

    all_records = []
    current_page = 1
    total_pages = None

    while True:
        url = f"{base_url}&page={current_page}"
        logger.info(f"Fetching page {current_page}...")

        try:
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()

            records = data[1]
            if records:
                all_records.extend(records)

            if total_pages is None:
                total_pages = data[0].get("pages")

            if current_page >= total_pages:
                break

            current_page += 1

        except requests.exceptions.RequestException as e:
            logger.error(f"Error fetching page {current_page}: {e}")
            break

    return all_records


def main():
    spark = SparkSession.builder.appName("FetchCountryData").getOrCreate()

    output_path = sys.argv[1]
    api_base_url = sys.argv[2]
    all_data = fetch_all_data(api_base_url)

    flattened_data = [flatten_country_data(record) for record in all_data]

    if flattened_data:
        df = spark.createDataFrame(flattened_data, schema=COUNTRY_DATA_SCHEMA)
        df.write.parquet(output_path, mode="overwrite")
        logger.info("Data was written successfully to parquet!")

    else:
        logger.warning("No data was loaded.")

    spark.stop()


if __name__ == "__main__":
    main()
