import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.getenv("FLASK_SECRET_KEY", "bloomora-dev-key")
    AWS_ACCESS_KEY_ID = os.getenv("AWS_ACCESS_KEY_ID")
    AWS_SECRET_ACCESS_KEY = os.getenv("AWS_SECRET_ACCESS_KEY")
    AWS_SESSION_TOKEN = os.getenv("AWS_SESSION_TOKEN")
    AWS_REGION = os.getenv("AWS_REGION", "ap-southeast-1")
    S3_BUCKET_NAME = os.getenv("S3_BUCKET_NAME", "")
    EC2_INSTANCE_ID = os.getenv("EC2_INSTANCE_ID", "")
    MAX_CONTENT_LENGTH = 10 * 1024 * 1024
    ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "svg", "webp"}
    ASSET_CATEGORIES = {"flowers", "wrappers", "ribbons", "decorations", "backgrounds"}
