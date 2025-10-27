# Database Backup Utility

A command-line utility for backing up and restoring databases from multiple sources to various storage destinations.

## Features

- **Multiple Database Support:** Designed to be extensible for various database systems. Currently supports PostgreSQL.
- **Flexible Storage Options:** Store backups locally or in the cloud. Currently supports local filesystem and AWS S3.
- **Configuration Driven:** Manage all database connections, storage locations, and backup jobs from a single `config.yaml` file.
- **Logging:** All operations are logged to `backup.log` for auditing and debugging.

## Requirements

- Python 3.9+
- `pip` for installing dependencies

For PostgreSQL backups, the `pg_dump` and `pg_restore` command-line tools must be installed and available in your system's PATH.

## Installation

1.  **Clone the repository:**
    ```sh
    git clone <your-repo-url>
    cd database-backup-utility
    ```

2.  **Install dependencies:**
    ```sh
    pip install -r requirements.txt
    ```

## Configuration

All configuration is handled in the `config.yaml` file.

1.  **Connections:** Define the connection parameters for each database you want to back up.
2.  **Storage:** Define the destinations for your backups (e.g., local paths or S3 bucket details).
3.  **Jobs:** Create backup jobs that link a specific database connection to a storage destination.

See `config.yaml` for a detailed example.

## Usage

The tool is run from the command line.

### Backup

To run a backup job defined in your `config.yaml`:

```sh
python -m db_backup_tool.main backup <job_name>
```
*   `<job_name>`: The name of the job you want to run (e.g., `daily_db_backup`).

### Restore

To restore a database from a backup file:

```sh
python -m db_backup_tool.main restore <job_name> <backup_filename>
```
*   `<job_name>`: The name of the job associated with the database you are restoring to.
*   `<backup_filename>`: The name of the backup file in your storage destination.

## Extending the Tool

The utility is designed to be modular.

-   **Add a Database:** Create a new class in the `db_backup_tool/providers` directory that inherits from `DatabaseProvider` and implement the `backup` and `restore` methods.
-   **Add a Storage Destination:** Create a new class in the `db_backup_tool/storage` directory that inherits from `StorageProvider` and implement the `upload` and `download` methods.

Update the factory functions in `db_backup_tool/main.py` to include your new providers.
