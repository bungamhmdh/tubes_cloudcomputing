from flask import Flask, render_template
from config import Config
from routes.home_routes import home_bp
from routes.editor_routes import editor_bp
from routes.gallery_routes import gallery_bp
from routes.cloud_assets_routes import cloud_assets_bp
from routes.cloud_studio_routes import cloud_studio_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    app.register_blueprint(home_bp)
    app.register_blueprint(editor_bp)
    app.register_blueprint(gallery_bp)
    app.register_blueprint(cloud_assets_bp)
    app.register_blueprint(cloud_studio_bp)

    @app.get("/health")
    def health():
        return {"status": "ok", "app": "bloomora"}, 200

    @app.errorhandler(404)
    def not_found(error):
        return render_template("errors/404.html"), 404

    @app.errorhandler(500)
    def server_error(error):
        return render_template("errors/500.html"), 500

    return app

if __name__ == "__main__":
    create_app().run(debug=True)
