from botocore.exceptions import ClientError

from config import BUCKET_NAME
from s3_service import get_s3_client, handle_client_error, list_objects_with_prefix


def delete_backup_folder(backup_name=None):
    """Delete every object under a backup prefix."""
    backup_name = backup_name or input("Enter backup folder name to delete: ").strip()
    if not backup_name:
        print("Backup folder name is required.")
        return

    s3 = get_s3_client()

    try:
        objects = list_objects_with_prefix(backup_name, s3)
        if not objects:
            print(f"No objects found for backup: {backup_name}")
            return

        for item in objects:
            s3.delete_object(Bucket=BUCKET_NAME, Key=item["Key"])
            print(f"Deleted {item['Key']}")

        print(f"Backup removed: {backup_name}")
    except ClientError as error:
        handle_client_error("delete backup", error)
