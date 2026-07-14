from datetime import datetime
from flask import Blueprint, render_template, request, jsonify, current_app
from werkzeug.utils import secure_filename
from services.s3_service import S3Service, friendly_aws_error

editor_bp = Blueprint("editor", __name__, url_prefix="/editor")

@editor_bp.route("/")
def editor():
    return render_template("editor/editor.html")

@editor_bp.post("/save")
def save_bouquet():
    file = request.files.get("bouquet")
    name = secure_filename(request.form.get("name", "my-bloom")).rsplit(".", 1)[0] or "my-bloom"
    if not file or file.filename == "":
        return jsonify(ok=False, message="Bouquet PNG was not received."), 400
    if file.mimetype != "image/png":
        return jsonify(ok=False, message="Only PNG bouquet exports are allowed."), 400
    filename = f"{name}-{datetime.now():%Y%m%d-%H%M%S}.png"
    try:
        S3Service().upload_creation(file.read(), filename)
        return jsonify(ok=True, message="Your bouquet was saved to the cloud.", gallery_url="/gallery/")
    except Exception as error:
        return jsonify(ok=False, message=friendly_aws_error(error)), 503
