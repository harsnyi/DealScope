import yaml
import sys
from logger import setup_logger

logger = setup_logger(__name__)

def load_config(file_path: str):
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            config = yaml.safe_load(f)
        return config.get("categories", [])
    except FileNotFoundError:
        logger.error(f"Error: Config file '{file_path}' not found.")
        sys.exit(1)
    except yaml.YAMLError as e:
        logger.error(f"Error parsing YAML: {e}")
        sys.exit(1)
