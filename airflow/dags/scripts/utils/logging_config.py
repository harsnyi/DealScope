import logging

LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
DATE_FORMAT = "%Y-%m-%d %H:%M:%S"


def get_logger(file_name: str) -> logging.Logger:
    """Return a logger with unified formatting.

    Args:
        file_name: File name which will be the Logger's name.

    Returns:
        logging.Logger: Logger instance.

    """
    logging.basicConfig(
        level=logging.INFO,
        format=LOG_FORMAT,
        datefmt=DATE_FORMAT,
    )

    name = file_name.replace(".py", "")

    return logging.getLogger(name)
