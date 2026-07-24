import boto3
from botocore.exceptions import ClientError

from config import AWS_REGION, BUCKET_NAME


def get_s3_client():
    return boto3.client("s3", region_name=AWS_REGION)


def list_backup_folders(s3=None):
    """Return sorted unique top-level backup folder names in the bucket."""
    s3 = s3 or get_s3_client()
    response = s3.list_objects_v2(Bucket=BUCKET_NAME)

    folders = set()
    for item in response.get("Contents", []):
        key = item["Key"]
        if "/" in key:
            folders.add(key.split("/")[0])

    return sorted(folders)


def list_objects_with_prefix(prefix, s3=None):
    s3 = s3 or get_s3_client()
    response = s3.list_objects_v2(Bucket=BUCKET_NAME, Prefix=prefix)
    return response.get("Contents", [])


def handle_client_error(action, error):
    print(f"Failed to {action}: {error.response['Error']['Message']}")
