import os
from flask import Flask
from .config import Config
from .api import api_bp
from .ui import ui_bp

def create_app():
    # Ensure Flask knows where templates & static files are
    app = Flask(
        __name__,
        template_folder=os.path.join(os.path.dirname(__file__), "..", "templates"),
        static_folder=os.path.join(os.path.dirname(__file__), "..", "static")
    )

    app.config.from_object(Config)

    # Register blueprints
    app.register_blueprint(api_bp, url_prefix="/api")
    app.register_blueprint(ui_bp)

    return app
