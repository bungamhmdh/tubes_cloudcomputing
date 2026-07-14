from flask import Blueprint, render_template, redirect, url_for, flash, send_file
from services.s3_service import S3Service, friendly_aws_error

gallery_bp = Blueprint("gallery", __name__, url_prefix="/gallery")

@gallery_bp.route("/")
def gallery():
    items, error = [], None
    try:
        service = S3Service()
        for obj in sorted(service.list_objects("creations/"), key=lambda x: x["LastModified"], reverse=True):
            items.append({**obj, "url": service.get_asset_url(obj["Key"])})
    except Exception as exc:
        error = friendly_aws_error(exc)
    return render_template("gallery/gallery.html", items=items, cloud_error=error)

@gallery_bp.route("/view/<path:key>")
def detail(key):
    try:
        service = S3Service()
        return render_template("gallery/bouquet_detail.html", key=key, url=service.get_asset_url(key))
    except Exception as exc:
        flash(friendly_aws_error(exc), "error")
        return redirect(url_for("gallery.gallery"))

@gallery_bp.route("/download/<path:key>")
def download(key):
    try:
        data = S3Service().download_file(key)
        return send_file(data, mimetype="image/png", as_attachment=True, download_name=key.split("/")[-1])
    except Exception as exc:
        flash(friendly_aws_error(exc), "error")
        return redirect(url_for("gallery.gallery"))

@gallery_bp.post("/delete/<path:key>")
def delete(key):
    try:
        S3Service().delete_object(key)
        flash("The bloom was removed from cloud storage.", "success")
    except Exception as exc:
        flash(friendly_aws_error(exc), "error")
    return redirect(url_for("gallery.gallery"))
