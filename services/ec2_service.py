from botocore.exceptions import NoCredentialsError, PartialCredentialsError, ClientError, EndpointConnectionError
from flask import current_app
from services.aws_client import get_ec2_client
from services.s3_service import friendly_aws_error

class EC2Service:
    def __init__(self):
        self.instance_id = current_app.config["EC2_INSTANCE_ID"]

    def _client(self):
        return get_ec2_client()

    def _ensure_instance(self):
        if not self.instance_id:
            raise ValueError("EC2 instance is not configured.")

    def get_instance(self):
        self._ensure_instance()
        response = self._client().describe_instances(InstanceIds=[self.instance_id])
        reservations = response.get("Reservations", [])
        if not reservations or not reservations[0].get("Instances"):
            raise ValueError("EC2 instance could not be found.")
        item = reservations[0]["Instances"][0]
        tags = {tag["Key"]: tag["Value"] for tag in item.get("Tags", [])}
        return {
            "name": tags.get("Name", "Bloom Studio"),
            "id": item["InstanceId"],
            "type": item["InstanceType"],
            "state": item["State"]["Name"],
            "public_ip": item.get("PublicIpAddress", "—"),
            "private_ip": item.get("PrivateIpAddress", "—"),
            "zone": item.get("Placement", {}).get("AvailabilityZone", "—"),
            "region": current_app.config["AWS_REGION"]
        }

    def start(self):
        self._ensure_instance()
        return self._client().start_instances(InstanceIds=[self.instance_id])

    def stop(self):
        self._ensure_instance()
        return self._client().stop_instances(InstanceIds=[self.instance_id])

    def reboot(self):
        self._ensure_instance()
        return self._client().reboot_instances(InstanceIds=[self.instance_id])
