from abc import ABC, abstractmethod

class StorageProvider(ABC):
    """
    Abstract base class for storage providers.
    """

    def __init__(self, storage_config):
        self.config = storage_config

    @abstractmethod
    def upload(self, source_file_path, destination_file_name):
        """
        Upload a backup file to the storage destination.

        Args:
            source_file_path (str): The path to the local backup file to upload.
            destination_file_name (str): The name of the file in the storage destination.
        """
        pass

    @abstractmethod
    def download(self, source_file_name, destination_file_path):
        """
        Download a backup file from the storage destination.

        Args:
            source_file_name (str): The name of the file in the storage destination.
            destination_file_path (str): The local path to save the downloaded file.
        """
        pass
