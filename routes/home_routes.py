from flask import Blueprint, render_template
from services.s3_service import S3Service

home_bp = Blueprint("home", __name__)

@home_bp.route("/")
def home():
    recent = []
    try:
        service = S3Service()
        objects = service.list_objects("creations/")
        objects = sorted(objects, key=lambda x: x["LastModified"], reverse=True)[:4]
        recent = [{**obj, "url": service.get_asset_url(obj["Key"])} for obj in objects]
    except Exception:
        pass
    return render_template("home.html", recent=recent)
