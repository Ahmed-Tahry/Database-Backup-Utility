import subprocess
import os
import logging
from .base import DatabaseProvider

class PostgresProvider(DatabaseProvider):
    """
    Database provider for PostgreSQL.
    """

    def backup(self, output_file_path):
        """
        Perform a backup of a PostgreSQL database using pg_dump.
        """
        env = os.environ.copy()
        env["PGPASSWORD"] = self.config["password"]

        command = [
            "pg_dump",
            "-h", self.config["host"],
            "-p", str(self.config["port"]),
            "-U", self.config["user"],
            "-d", self.config["dbname"],
            "-F", "c",  # Custom format, compressed
            "-f", output_file_path,
        ]

        try:
            logging.info(f"Backing up PostgreSQL database '{self.config['dbname']}'...")
            process = subprocess.run(command, check=True, env=env, capture_output=True, text=True)
            logging.info("Backup completed successfully.")
            logging.debug(process.stdout)
        except subprocess.CalledProcessError as e:
            logging.error(f"Error during PostgreSQL backup: {e.stderr}")
            raise

    def restore(self, backup_file_path):
        """
        Restore a PostgreSQL database from a backup file using pg_restore.
        """
        env = os.environ.copy()
        env["PGPASSWORD"] = self.config["password"]

        command = [
            "pg_restore",
            "-h", self.config["host"],
            "-p", str(self.config["port"]),
            "-U", self.config["user"],
            "-d", self.config["dbname"],
            "--clean",  # Drop database objects before recreating them
            "--if-exists",
            backup_file_path,
        ]

        try:
            logging.info(f"Restoring PostgreSQL database '{self.config['dbname']}'...")
            process = subprocess.run(command, check=True, env=env, capture_output=True, text=True)
            logging.info("Restore completed successfully.")
            logging.debug(process.stdout)
        except subprocess.CalledProcessError as e:
            logging.error(f"Error during PostgreSQL restore: {e.stderr}")
            raise
