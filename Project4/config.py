import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent

BUCKET_NAME = os.getenv("AWS_S3_BUCKET", "backup-bucket-00001")
AWS_REGION = os.getenv("AWS_REGION", "ap-south-1")
LOCAL_FOLDER = os.getenv("LOCAL_BACKUP_FOLDER", str(BASE_DIR / "backup"))
RESTORE_FOLDER = os.getenv("LOCAL_RESTORE_FOLDER", str(BASE_DIR / "restore"))
RETENTION_COUNT = int(os.getenv("BACKUP_RETENTION_COUNT", "3"))
