from pathlib import Path

from flask import Flask

from .config import Config, INSTANCE_DIR
from .extensions import db
from .seed import seed_initial_data


def create_app(config_class=Config):
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(config_class)

    # Ensure instance folder exists (SQLite DB lives here)
    Path(INSTANCE_DIR).mkdir(parents=True, exist_ok=True)

    db.init_app(app)

    from .admin.routes import admin_bp
    from .api.routes import api_bp
    from .auth.routes import auth_bp
    from .doctor.routes import doctor_bp
    from .patient.routes import patient_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(admin_bp, url_prefix="/admin")
    app.register_blueprint(doctor_bp, url_prefix="/doctor")
    app.register_blueprint(patient_bp, url_prefix="/patient")
    app.register_blueprint(api_bp, url_prefix="/api")

    @app.route("/")
    def index():
        from flask import render_template

        return render_template("index.html")

    with app.app_context():
        from . import models  # noqa: F401 - ensure models are registered

        db.create_all()
        seed_initial_data()

    return app
