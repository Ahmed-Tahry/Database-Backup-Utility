# Technical Design: Database Backup Utility

This document outlines the technical architecture, design decisions, and implementation details for the Database Backup Utility.

## 1. The "Why": Core Principles

The primary goal was to create a reliable, extensible, and easy-to-use command-line tool for database backups. The following principles guided the technical decisions:

-   **Modularity:** The system must be easy to extend with new database types (MySQL, MongoDB) and storage destinations (Azure, GCP) without requiring significant refactoring.
-   **Reliability:** The backup and restore processes should be robust and leverage native, battle-tested database tools wherever possible.
-   **Configuration over Code:** Users should be able to define and manage complex backup workflows through a simple configuration file, without needing to modify the source code.
-   **Clarity and Maintainability:** The codebase should be well-structured, clean, and easy for other developers to understand and contribute to.

## 2. The "What": Technology Stack

-   **Language: Python 3.9+**
    -   **Why:** Python was chosen for its strong ecosystem of libraries for CLI development, cloud SDKs, and general automation. Its readability and rapid development capabilities make it ideal for this type of application.

-   **CLI Framework: Typer**
    -   **Why:** Typer provides a modern, clean, and intuitive way to build command-line interfaces with features like automatic help generation, type hints, and argument validation. It is built on top of Click, a well-regarded CLI library.

-   **Configuration: YAML (`PyYAML`)**
    -   **Why:** YAML was chosen for its human-readable syntax, which is well-suited for defining the nested structures required for connections, storage, and jobs.

-   **Cloud Integration: Boto3**
    -   **Why:** Boto3 is the official AWS SDK for Python, providing a stable and comprehensive interface for interacting with services like S3.

## 3. The "How": Architectural Design

The application is built around a modular, provider-based architecture.

### Core Components

1.  **Main CLI (`main.py`)**:
    -   This is the entry point of the application.
    -   It uses Typer to define the `backup`, `restore`, and `configure` commands.
    -   It acts as an orchestrator, responsible for parsing the configuration, initializing the correct providers, and executing the backup or restore workflow.

2.  **Configuration Loader (`config.py`)**:
    -   A simple module responsible for finding, loading, and parsing the `config.yaml` file.
    -   It centralizes configuration management, making it easy to modify how settings are loaded in the future.

3.  **Provider Abstraction (Factory Pattern)**:
    -   The core of the modular design lies in the use of abstract base classes (`DatabaseProvider`, `StorageProvider`) and factory functions (`get_db_provider`, `get_storage_provider`).
    -   **`base.py`**: Defines the interface (the "contract") that all concrete providers must adhere to. For example, any database provider *must* have a `backup()` method.
    -   **Factory Functions**: These functions in `main.py` act as a switchboard. They take a configuration dictionary, inspect the `type` field (e.g., `postgresql`, `local`, `s3`), and return an instance of the appropriate concrete provider class.
    -   This pattern decouples the main application logic from the specific implementations of the providers, which is key to achieving modularity.

### Workflow Example: `backup` command

1.  The user runs `python -m db_backup_tool.main backup my_postgres_job`.
2.  Typer parses the command and arguments, calling the `backup()` function with `job_name="my_postgres_job"`.
3.  `load_config()` is called to load `config.yaml` into a Python dictionary.
4.  The application looks up the `my_postgres_job` configuration under the `jobs` key.
5.  It retrieves the associated connection (`postgres_local`) and storage (`local_backups`) configurations.
6.  `get_db_provider()` is called with the `postgres_local` config. It sees `type: postgresql` and returns a `PostgresProvider` instance.
7.  `get_storage_provider()` is called with the `local_backups` config. It sees `type: local` and returns a `LocalStorageProvider` instance.
8.  A temporary file is created to store the raw backup data.
9.  The `PostgresProvider.backup()` method is called. It constructs and executes a `pg_dump` command using the `subprocess` module, streaming the output to the temporary file.
10. The `LocalStorageProvider.upload()` method is called. It copies the temporary file to the final destination specified in the configuration.
11. The temporary file is automatically deleted upon completion.
12. All steps are logged to the console and `backup.log`.
