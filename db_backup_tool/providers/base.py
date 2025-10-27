from abc import ABC, abstractmethod

class DatabaseProvider(ABC):
    """
    Abstract base class for database providers.
    """

    def __init__(self, connection_config):
        self.config = connection_config

    @abstractmethod
    def backup(self, output_file_path):
        """
        Perform a backup of the database.

        Args:
            output_file_path (str): The path to write the backup file to.
        """
        pass

    @abstractmethod
    def restore(self, backup_file_path):
        """
        Restore the database from a backup file.

        Args:
            backup_file_path (str): The path to the backup file to restore from.
        """
        pass
