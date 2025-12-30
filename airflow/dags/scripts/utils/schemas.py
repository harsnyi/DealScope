from pyspark.sql import types as t

COUNTRY_DATA_SCHEMA = t.StructType(
    [
        t.StructField("id", t.StringType(), True),
        t.StructField("iso2Code", t.StringType(), True),
        t.StructField("name", t.StringType(), True),
        t.StructField("region_id", t.StringType(), True),
        t.StructField("region_iso2code", t.StringType(), True),
        t.StructField("region_value", t.StringType(), True),
        t.StructField("adminregion_id", t.StringType(), True),
        t.StructField("adminregion_iso2code", t.StringType(), True),
        t.StructField("adminregion_value", t.StringType(), True),
        t.StructField("incomeLevel_id", t.StringType(), True),
        t.StructField("incomeLevel_iso2code", t.StringType(), True),
        t.StructField("incomeLevel_value", t.StringType(), True),
        t.StructField("lendingType_id", t.StringType(), True),
        t.StructField("lendingType_iso2code", t.StringType(), True),
        t.StructField("lendingType_value", t.StringType(), True),
        t.StructField("capitalCity", t.StringType(), True),
        t.StructField("longitude", t.StringType(), True),
        t.StructField("latitude", t.StringType(), True),
    ]
)

COVID_DATA_SCHEMA = t.StructType(
    [
        t.StructField("id", t.StringType(), True),
        t.StructField("date", t.StringType(), True),
        t.StructField("last_update", t.StringType(), True),
        t.StructField("confirmed", t.IntegerType(), True),
        t.StructField("confirmed_diff", t.IntegerType(), True),
        t.StructField("deaths", t.IntegerType(), True),
        t.StructField("deaths_diff", t.IntegerType(), True),
        t.StructField("recovered", t.IntegerType(), True),
        t.StructField("recovered_diff", t.IntegerType(), True),
        t.StructField("active", t.IntegerType(), True),
        t.StructField("active_diff", t.IntegerType(), True),
        t.StructField("fatality_rate", t.StringType(), True),
    ]
)
