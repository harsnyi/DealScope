import boto3
import yaml
from pathlib import Path
from scraper import Scraper

def lambda_handler(event, context):
    config_s3 = event["config_s3"]
    bucket, key = config_s3.replace("s3://", "").split("/", 1)
    
    s3 = boto3.client("s3")
    tmp_path = Path("/tmp/config.yaml")
    s3.download_file(bucket, key, str(tmp_path))

    categories = yaml.safe_load(tmp_path.read_text())["categories"]

    scraper = Scraper(categories)
    scraper.run()

    bucket = event.get("bucket")
    prefix = event.get("prefix", "raw-html")
    for file_path in Path("/tmp/output").rglob("*.html"):
        relative_path = file_path.relative_to("/tmp/output")
        s3_key = f"{prefix}/{relative_path.as_posix()}"
        s3.upload_file(str(file_path), bucket, s3_key)

    return {"statusCode": 200, "body": "Scraping + upload done"}
