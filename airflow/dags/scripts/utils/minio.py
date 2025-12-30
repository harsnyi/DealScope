import os

from airflow.providers.amazon.aws.hooks.s3 import S3Hook
from minio import Minio
from scripts.utils.logging_config import get_logger

logger = get_logger(os.path.basename(__file__))


def upload_to_minio(extension: str, **kwargs) -> None:
    """Upload the data in the temp folder based by its extension.

    Args:
        extension: File extension of the files we would like to upload.
        **kwargs: Dag parameters.

    """

    hook = S3Hook(aws_conn_id="minio_conn")

    temp_file_path = kwargs["params"]["temp_file_path"]
    bucket_name = kwargs["params"]["bucket_name"]
    bucket_prefix = kwargs["params"]["object_key"]

    for f in os.listdir(temp_file_path):
        if f.endswith(extension):
            local_file_path = os.path.join(temp_file_path, f)
            object_key = f"{bucket_prefix}/{f}"

            hook.load_file(
                filename=local_file_path,
                key=object_key,
                bucket_name=bucket_name,
            )
            logger.info(
                f"Uploaded {local_file_path} to s3://{bucket_name}/{bucket_prefix}"
            )


def load_minio_data(**kwargs) -> None:
    """Load data from minIO to a temp directory.

    Args:
        **kwargs: Dag parameters.

    """
    object_key = kwargs["dag_run"].conf.get("object_key")
    bucket_name = kwargs["params"]["bucket_name"]
    temp_file_path = kwargs["params"]["temp_file_path"]

    client = Minio(
        "minio:9000",
        access_key=os.environ.get("MINIO_ROOT_USER"),
        secret_key=os.environ.get("MINIO_ROOT_PASSWORD"),
        secure=False,
    )

    os.makedirs(temp_file_path, exist_ok=True)

    objects = client.list_objects(bucket_name, prefix=object_key, recursive=True)
    for obj in objects:
        logger.info(f"Object name: {obj.object_name}")
        local_path = os.path.join(temp_file_path, os.path.basename(obj.object_name))
        client.fget_object(bucket_name, obj.object_name, local_path)

    logger.info("Data loading was successful.")
