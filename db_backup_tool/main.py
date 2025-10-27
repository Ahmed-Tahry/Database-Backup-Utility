import typer
import tempfile
import datetime
import logging
from .config import load_config
from .logger import setup_logging
from .providers.postgres import PostgresProvider
from .storage.local import LocalStorageProvider
from .storage.s3 import S3StorageProvider

app = typer.Typer()

setup_logging()

def get_db_provider(connection_config):
    if connection_config["type"] == "postgresql":
        return PostgresProvider(connection_config)
    # Add other providers here
    raise ValueError(f"Unsupported database type: {connection_config['type']}")

def get_storage_provider(storage_config):
    if storage_config["type"] == "local":
        return LocalStorageProvider(storage_config)
    if storage_config["type"] == "s3":
        return S3StorageProvider(storage_config)
    # Add other providers here
    raise ValueError(f"Unsupported storage type: {storage_config['type']}")

@app.command()
def backup(
    job_name: str = typer.Argument(..., help="The name of the backup job specified in the config file."),
):
    """
    Perform a database backup based on a predefined job.
    """
    logging.info(f"Starting backup for job: '{job_name}'")
    try:
        config = load_config()
        
        if job_name not in config.get("jobs", {}):
            logging.error(f"Job '{job_name}' not found in config.yaml.")
            raise typer.Exit(code=1)
            
        job_config = config["jobs"][job_name]
        connection_config = config["connections"][job_config["connection"]]
        storage_config = config["storage"][job_config["storage"]]

        db_provider = get_db_provider(connection_config)
        storage_provider = get_storage_provider(storage_config)

        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_filename = f"{job_name}_{timestamp}.backup"

        with tempfile.NamedTemporaryFile(delete=True) as temp_file:
            logging.info(f"Using temporary file: {temp_file.name}")
            db_provider.backup(temp_file.name)
            storage_provider.upload(temp_file.name, backup_filename)
        
        logging.info(f"Successfully completed backup for job: '{job_name}'")

    except FileNotFoundError as e:
        logging.error(f"{e}")
        raise typer.Exit(code=1)
    except Exception as e:
        logging.error(f"An unexpected error occurred: {e}")
        raise typer.Exit(code=1)

@app.command()
def restore(
    job_name: str = typer.Argument(..., help="The name of the backup job to use for the restore."),
    backup_filename: str = typer.Argument(..., help="The name of the backup file to restore."),
):
    """
    Restore a database from a backup file.
    """
    logging.info(f"Starting restore for job '{job_name}' from file '{backup_filename}'")
    try:
        config = load_config()

        if job_name not in config.get("jobs", {}):
            logging.error(f"Job '{job_name}' not found in config.yaml.")
            raise typer.Exit(code=1)

        job_config = config["jobs"][job_name]
        connection_config = config["connections"][job_config["connection"]]
        storage_config = config["storage"][job_config["storage"]]

        db_provider = get_db_provider(connection_config)
        storage_provider = get_storage_provider(storage_config)

        with tempfile.NamedTemporaryFile(delete=True) as temp_file:
            logging.info(f"Downloading backup file to temporary location: {temp_file.name}")
            storage_provider.download(backup_filename, temp_file.name)
            db_provider.restore(temp_file.name)
        
        logging.info(f"Successfully completed restore for job: '{job_name}'")

    except FileNotFoundError as e:
        logging.error(f"{e}")
        raise typer.Exit(code=1)
    except Exception as e:
        logging.error(f"An unexpected error occurred during restore: {e}")
        raise typer.Exit(code=1)

@app.command()
def configure():
    """
    (Interactive) Configure database connections, storage, and backup jobs.
    """
    logging.info("Configuration command (to be implemented).")

if __name__ == "__main__":
    app()
