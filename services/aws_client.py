import boto3
from flask import current_app

def _session():
    key = current_app.config.get("AWS_ACCESS_KEY_ID")
    secret = current_app.config.get("AWS_SECRET_ACCESS_KEY")
    token = current_app.config.get("AWS_SESSION_TOKEN")
    region = current_app.config.get("AWS_REGION")
    kwargs = {"region_name": region}
    if key and secret:
        kwargs["aws_access_key_id"] = key
        kwargs["aws_secret_access_key"] = secret
        if token:
            kwargs["aws_session_token"] = token
    return boto3.Session(**kwargs)

def get_s3_client():
    return _session().client("s3")

def get_ec2_client():
    return _session().client("ec2")
