import os
import shutil
import logging
from pathlib import Path
from .base import StorageProvider

class LocalStorageProvider(StorageProvider):
    """
    Storage provider for the local filesystem.
    """

    def upload(self, source_file_path, destination_file_name):
        """
        Copy a backup file to a local directory.
        """
        destination_dir = Path(self.config["path"])
        destination_dir.mkdir(parents=True, exist_ok=True)
        
        destination_path = destination_dir / destination_file_name
        
        try:
            logging.info(f"Copying backup to local storage: {destination_path}")
            shutil.copy(source_file_path, destination_path)
            logging.info("Copy completed successfully.")
        except Exception as e:
            logging.error(f"Error copying file to local storage: {e}")
            raise

    def download(self, source_file_name, destination_file_path):
        """
        Copy a backup file from a local directory.
        """
        source_dir = Path(self.config["path"])
        source_path = source_dir / source_file_name
        
        if not source_path.is_file():
            raise FileNotFoundError(f"Backup file not found in local storage: {source_path}")
            
        try:
            logging.info(f"Copying backup from local storage: {source_path}")
            shutil.copy(source_path, destination_file_path)
            logging.info("Copy completed successfully.")
        except Exception as e:
            logging.error(f"Error copying file from local storage: {e}")
            raise
