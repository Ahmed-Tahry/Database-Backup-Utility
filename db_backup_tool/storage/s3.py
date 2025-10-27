import boto3
import logging
from botocore.exceptions import NoCredentialsError
from .base import StorageProvider

class S3StorageProvider(StorageProvider):
    """
    Storage provider for Amazon S3.
    """

    def __init__(self, storage_config):
        super().__init__(storage_config)
        self.s3_client = boto3.client("s3", region_name=self.config["region"])
        self.bucket_name = self.config["bucket"]

    def upload(self, source_file_path, destination_file_name):
        """
        Upload a backup file to an S3 bucket.
        """
        try:
            logging.info(f"Uploading backup to S3 bucket '{self.bucket_name}'...")
            self.s3_client.upload_file(source_file_path, self.bucket_name, destination_file_name)
            logging.info("Upload to S3 completed successfully.")
        except FileNotFoundError:
            logging.error(f"The file was not found: {source_file_path}")
            raise
        except NoCredentialsError:
            logging.error("AWS credentials not found.")
            logging.error("Please configure your AWS credentials (e.g., via environment variables).")
            raise
        except Exception as e:
            logging.error(f"An error occurred during S3 upload: {e}")
            raise

    def download(self, source_file_name, destination_file_path):
        """
        Download a backup file from an S3 bucket.
        """
        try:
            logging.info(f"Downloading backup from S3 bucket '{self.bucket_name}'...")
            self.s3_client.download_file(self.bucket_name, source_file_name, destination_file_path)
            logging.info("Download from S3 completed successfully.")
        except NoCredentialsError:
            logging.error("AWS credentials not found.")
            raise
        except Exception as e:
            logging.error(f"An error occurred during S3 download: {e}")
            raise
