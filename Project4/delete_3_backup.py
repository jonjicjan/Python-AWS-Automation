from botocore.exceptions import ClientError

from config import BUCKET_NAME, RETENTION_COUNT
from s3_service import (
    get_s3_client,
    handle_client_error,
    list_backup_folders,
    list_objects_with_prefix,
)


def delete_3_backup():
    """Keep the newest N backups and delete older ones (retention policy)."""
    s3 = get_s3_client()

    try:
        folders = list_backup_folders(s3)
        if len(folders) <= RETENTION_COUNT:
            print(f"No old backups to delete. Keeping all {len(folders)} backup(s).")
            return

        old_folders = folders[:-RETENTION_COUNT]
        for folder in old_folders:
            for item in list_objects_with_prefix(folder, s3):
                s3.delete_object(Bucket=BUCKET_NAME, Key=item["Key"])
            print(f"Deleted old backup: {folder}")

        print(f"Retention cleanup complete. Kept latest {RETENTION_COUNT} backup(s).")
    except ClientError as error:
        handle_client_error("apply retention policy", error)
