from botocore.exceptions import ClientError

from s3_service import get_s3_client, handle_client_error, list_backup_folders


def list_backup():
    """Print all backup folders stored in S3."""
    s3 = get_s3_client()

    try:
        folders = list_backup_folders(s3)
        if not folders:
            print("No backups found.")
            return

        print("Backup history:")
        for folder in folders:
            print(f"  - {folder}")
    except ClientError as error:
        handle_client_error("list backups", error)
