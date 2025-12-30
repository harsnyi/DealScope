import shutil


def clean_temp_folder(**kwargs) -> None:
    """Clears the temp directory.

    Args:
        **kwargs: Dag parameters.

    """
    temp_file_path = kwargs["params"]["temp_file_path"]
    shutil.rmtree(temp_file_path)
