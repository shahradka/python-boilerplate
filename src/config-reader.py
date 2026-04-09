from pathlib import Path

"""
Read and parse a YAML configuration file.
Args:
    config_path (str or Path): The file path to the YAML configuration file.
Returns:
    dict: Parsed configuration data from the YAML file.
Raises:
    FileNotFoundError: If the specified config file does not exist.
    yaml.YAMLError: If the YAML file cannot be parsed correctly.
Example:
    >>> config = read_config("config/config.yaml")
    >>> bucket_name = config["data_ingestion"]["bucket_name"]
"""
import yaml

from logger import get_logger

logger = get_logger(__name__)


def read_config(config_path):
    config_path = Path(config_path)
    if not config_path.exists():
        logger.error(f"Config file not found at {config_path}")
        raise FileNotFoundError(f"Config file not found at {config_path}")
    try:
        with open(config_path, "r") as file:
            config = yaml.safe_load(file)
            return config
    except yaml.YAMLError as e:
        logger.error(f"Error parsing YAML file{config_path}: {e}")
        raise


if __name__ == "__main__":
    config = read_config("config/config.yaml")
    print(config["data_ingestion"]["bucket_name"])
