from flask import Blueprint, render_template, redirect, url_for, flash
from services.ec2_service import EC2Service
from services.s3_service import friendly_aws_error

cloud_studio_bp = Blueprint("cloud_studio", __name__, url_prefix="/cloud-studio")

@cloud_studio_bp.route("/")
def studio():
    instance, error = None, None
    try:
        instance = EC2Service().get_instance()
    except Exception as exc:
        error = friendly_aws_error(exc)
    return render_template("cloud/studio.html", instance=instance, cloud_error=error)

@cloud_studio_bp.post("/<action>")
def action(action):
    try:
        service = EC2Service()
        messages = {
            "start": "Bloom Studio is waking up.",
            "stop": "Bloom Studio is going to sleep.",
            "reboot": "Bloom Studio is restarting."
        }
        if action == "start": service.start()
        elif action == "stop": service.stop()
        elif action == "reboot": service.reboot()
        else:
            flash("Unknown studio action.", "error")
            return redirect(url_for("cloud_studio.studio"))
        flash(messages[action], "success")
    except Exception as exc:
        flash(friendly_aws_error(exc), "error")
    return redirect(url_for("cloud_studio.studio"))
