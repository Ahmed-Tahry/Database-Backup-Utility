import yaml
from pathlib import Path

CONFIG_FILE_NAME = "config.yaml"

def load_config():
    """
    Finds and loads the configuration file (config.yaml).
    
    Searches for the file in the current directory.
    Raises FileNotFoundError if the config file cannot be found.
    """
    config_path = Path(CONFIG_FILE_NAME)
    if not config_path.is_file():
        raise FileNotFoundError(
            f"Configuration file '{CONFIG_FILE_NAME}' not found in the current directory."
        )
    
    with open(config_path, "r") as f:
        try:
            return yaml.safe_load(f)
        except yaml.YAMLError as e:
            print(f"Error parsing YAML file: {e}")
            raise
