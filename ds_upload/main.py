import argparse
from pathlib import Path

import boto3
from botocore.exceptions import ClientError

from logger import setup_logger


logger = setup_logger("s3-uploader")

def upload_directory(
    base_path: Path,
    bucket: str,
    prefix: str,
    date: str,
) -> None:
    s3 = boto3.client("s3")

    date_path = base_path / date
    if not date_path.exists():
        logger.warning("No data found for date %s at %s", date, date_path)
        return

    uploaded = 0
    skipped = 0
    failed = 0

    for file_path in date_path.rglob("*.html"):
        relative_path = file_path.relative_to(base_path)
        s3_key = f"{prefix}/{relative_path.as_posix()}"

        try:
            s3.head_object(Bucket=bucket, Key=s3_key)
            skipped += 1
            continue
        except ClientError as e:
            if e.response["Error"]["Code"] != "404":
                raise

        try:
            s3.upload_file(str(file_path), bucket, s3_key)
            uploaded += 1
        except Exception as e:
            logger.error("Failed to upload %s: %s", s3_key, e)
            failed += 1

    logger.info(
        "Upload summary | uploaded=%d skipped=%d failed=%d",
        uploaded,
        skipped,
        failed,
    )

    if failed > 0:
        raise RuntimeError("One or more uploads failed")


def main():
    parser = argparse.ArgumentParser(description="Upload scraped HTML to S3")
    parser.add_argument("--date", required=True, help="Scrape date (YYYY_MM_DD)")
    parser.add_argument("--bucket", required=True)
    parser.add_argument("--prefix", default="raw-html")
    parser.add_argument("--base-path", default="/output")

    args = parser.parse_args()

    upload_directory(
        base_path=Path(args.base_path),
        bucket=args.bucket,
        prefix=args.prefix,
        date=args.date,
    )


if __name__ == "__main__":
    main()
