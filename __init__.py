import os
from flask import Flask
from config import Config
from app.data.database import init_db


def create_app(config_class=Config):
    base_dir = os.path.dirname(os.path.abspath(__file__))
    app = Flask(
        __name__,
        template_folder=os.path.join(base_dir, "presentation", "templates"),
        static_folder=os.path.join(base_dir, "static"),
    )
    app.config.from_object(config_class)

    init_db(app.config["DATABASE_PATH"])

    from app.presentation.routes import bp as main_bp

    app.register_blueprint(main_bp)
    return app
