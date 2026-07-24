import os
from datetime import datetime

from botocore.exceptions import ClientError

from config import BUCKET_NAME, LOCAL_FOLDER
from s3_service import get_s3_client, handle_client_error


def backup_file():
    """Upload all files from the local backup folder to a timestamped S3 prefix."""
    if not os.path.isdir(LOCAL_FOLDER):
        print(f"Local backup folder not found: {LOCAL_FOLDER}")
        return

    files = [
        name
        for name in os.listdir(LOCAL_FOLDER)
        if os.path.isfile(os.path.join(LOCAL_FOLDER, name))
    ]

    if not files:
        print(f"No files found in {LOCAL_FOLDER}")
        return

    s3 = get_s3_client()
    backup_folder = datetime.now().strftime("Backup_%Y-%m-%d_%H-%M-%S")

    try:
        for filename in files:
            local_path = os.path.join(LOCAL_FOLDER, filename)
            s3_key = f"{backup_folder}/{filename}"
            s3.upload_file(local_path, BUCKET_NAME, s3_key)
            print(f"{filename} uploaded to s3://{BUCKET_NAME}/{s3_key}")

        print(f"Backup completed: {backup_folder}")
    except ClientError as error:
        handle_client_error("upload backup", error)
