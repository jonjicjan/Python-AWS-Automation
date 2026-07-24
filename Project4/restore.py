import os

from botocore.exceptions import ClientError

from config import BUCKET_NAME, RESTORE_FOLDER
from s3_service import get_s3_client, handle_client_error, list_objects_with_prefix


def restore(backup_name=None):
    """Download all objects from a backup prefix into the local restore folder."""
    backup_name = backup_name or input("Enter backup folder name: ").strip()
    if not backup_name:
        print("Backup folder name is required.")
        return

    s3 = get_s3_client()
    os.makedirs(RESTORE_FOLDER, exist_ok=True)

    try:
        objects = list_objects_with_prefix(backup_name, s3)
        if not objects:
            print(f"No objects found for backup: {backup_name}")
            return

        for item in objects:
            filename = item["Key"].split("/")[-1]
            if not filename:
                continue

            destination = os.path.join(RESTORE_FOLDER, filename)
            s3.download_file(BUCKET_NAME, item["Key"], destination)
            print(f"{filename} restored to {destination}")

        print("Restore completed.")
    except ClientError as error:
        handle_client_error("restore backup", error)
