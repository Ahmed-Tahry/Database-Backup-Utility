import logging
import sys

def setup_logging():
    """
    Configures the logging for the application.
    """
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
        handlers=[
            logging.FileHandler("backup.log"),
            logging.StreamHandler(sys.stdout)
        ]
    )
