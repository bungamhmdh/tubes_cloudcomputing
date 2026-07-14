from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app, send_file
from werkzeug.utils import secure_filename
from services.s3_service import S3Service, friendly_aws_error

cloud_assets_bp = Blueprint("cloud_assets", __name__, url_prefix="/cloud-assets")

def allowed(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in current_app.config["ALLOWED_EXTENSIONS"]

@cloud_assets_bp.route("/")
def assets():
    objects, connected, error = [], False, None
    try:
        service = S3Service()
        service.check_bucket()
        connected = True
        objects = service.list_objects()
    except Exception as exc:
        error = friendly_aws_error(exc)
    return render_template("cloud/assets.html", objects=objects, connected=connected, cloud_error=error,
                           bucket=current_app.config["S3_BUCKET_NAME"])

@cloud_assets_bp.post("/upload")
def upload():
    category = request.form.get("category", "")
    file = request.files.get("asset")
    if category not in current_app.config["ASSET_CATEGORIES"]:
        flash("Please choose a valid asset category.", "error")
    elif not file or not allowed(file.filename):
        flash("Please upload a valid image or SVG asset.", "error")
    else:
        filename = secure_filename(file.filename)
        try:
            S3Service().upload_fileobj(file.stream, f"assets/{category}/{filename}", file.mimetype)
            flash("Asset uploaded to Amazon S3.", "success")
        except Exception as exc:
            flash(friendly_aws_error(exc), "error")
    return redirect(url_for("cloud_assets.assets"))

@cloud_assets_bp.route("/download/<path:key>")
def download(key):
    try:
        return send_file(S3Service().download_file(key), as_attachment=True, download_name=key.split("/")[-1])
    except Exception as exc:
        flash(friendly_aws_error(exc), "error")
        return redirect(url_for("cloud_assets.assets"))

@cloud_assets_bp.post("/delete/<path:key>")
def delete(key):
    try:
        S3Service().delete_object(key)
        flash("Cloud object deleted.", "success")
    except Exception as exc:
        flash(friendly_aws_error(exc), "error")
    return redirect(url_for("cloud_assets.assets"))
