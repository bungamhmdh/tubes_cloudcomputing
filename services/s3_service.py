from io import BytesIO
from botocore.exceptions import NoCredentialsError, PartialCredentialsError, ClientError, EndpointConnectionError
from flask import current_app
from services.aws_client import get_s3_client

class S3Service:
    def __init__(self):
        self.bucket = current_app.config["S3_BUCKET_NAME"]

    def _client(self):
        return get_s3_client()

    def _ensure_bucket(self):
        if not self.bucket:
            raise ValueError("S3 bucket is not configured.")

    def list_buckets(self):
        return self._client().list_buckets().get("Buckets", [])

    def check_bucket(self):
        self._ensure_bucket()
        self._client().head_bucket(Bucket=self.bucket)
        return True

    def create_bucket(self, bucket_name):
        region = current_app.config["AWS_REGION"]
        args = {"Bucket": bucket_name}
        if region != "us-east-1":
            args["CreateBucketConfiguration"] = {"LocationConstraint": region}
        return self._client().create_bucket(**args)

    def list_objects(self, prefix=""):
        self._ensure_bucket()
        response = self._client().list_objects_v2(Bucket=self.bucket, Prefix=prefix)
        return response.get("Contents", [])

    def upload_fileobj(self, fileobj, key, content_type=None):
        self._ensure_bucket()
        extra = {"ContentType": content_type} if content_type else {}
        self._client().upload_fileobj(fileobj, self.bucket, key, ExtraArgs=extra)
        return key

    def upload_bytes(self, data, key, content_type="image/png"):
        return self.upload_fileobj(BytesIO(data), key, content_type)

    def download_file(self, key):
        self._ensure_bucket()
        buffer = BytesIO()
        self._client().download_fileobj(self.bucket, key, buffer)
        buffer.seek(0)
        return buffer

    def delete_object(self, key):
        self._ensure_bucket()
        return self._client().delete_object(Bucket=self.bucket, Key=key)

    def get_asset_url(self, key, expires=3600):
        self._ensure_bucket()
        return self._client().generate_presigned_url(
            "get_object",
            Params={"Bucket": self.bucket, "Key": key},
            ExpiresIn=expires
        )

    def upload_creation(self, data, filename):
        return self.upload_bytes(data, f"creations/{filename}")

def friendly_aws_error(error):
    if isinstance(error, (NoCredentialsError, PartialCredentialsError)):
        return "Please check your AWS credentials."
    if isinstance(error, EndpointConnectionError):
        return "Bloomora could not connect to AWS. Check your internet connection."
    if isinstance(error, ClientError):
        code = error.response.get("Error", {}).get("Code", "AWS Error")
        if code in {"AccessDenied", "UnauthorizedOperation"}:
            return "AWS permission was denied. Please check your IAM policy."
        if code in {"NoSuchBucket", "404"}:
            return "The configured S3 bucket could not be found."
        if code in {"NoSuchKey"}:
            return "The requested cloud object could not be found."
        return f"Cloud request failed: {code}."
    return str(error)
