from flask import Flask
from flask_cors import CORS

from app.config import Config
from app.extensions import db, migrate
from app.routes.health_routes import health_bp
from app.routes.auth_routes import auth_bp
from app.routes.user_routes import user_bp
from app.routes.admin_routes import admin_bp
from app.routes.organization_routes import organization_bp
from app.routes.factory_routes import factory_bp
from app.routes.production_line_routes import production_line_bp
from app.routes.machine_routes import machine_bp
from app.routes.sensor_routes import sensor_bp
from app.routes.sensor_reading_routes import sensor_reading_bp
from app.routes.dataset_routes import dataset_bp
from app.routes.analytics_routes import analytics_bp
from app.routes.alert_routes import alert_bp
from app.routes.ml_routes import ml_bp
from app.routes.cloud_resource_routes import cloud_resource_bp
from app.routes.optimization_routes import optimization_bp
from app.routes.simulation_routes import simulation_bp

from app.routes.audit_routes import audit_bp
from app.routes.report_routes import report_bp

import app.models


def create_app():
    app = Flask(__name__)

    app.config.from_object(Config)

    allowed_origins = [
        "http://localhost:5173",
        "https://industrial-iot-management.vercel.app",
    ]

    CORS(
        app,
        resources={
            r"/api/*": {
                "origins": allowed_origins,
                "methods": ["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
                "allow_headers": ["Content-Type", "Authorization"],
            }
        },
        supports_credentials=True,
    )


    db.init_app(app)
    migrate.init_app(app, db)

    app.register_blueprint(health_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(user_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(organization_bp)
    app.register_blueprint(factory_bp)
    app.register_blueprint(production_line_bp)
    app.register_blueprint(machine_bp)
    app.register_blueprint(sensor_bp)
    app.register_blueprint(sensor_reading_bp)
    app.register_blueprint(dataset_bp)
    app.register_blueprint(analytics_bp)
    app.register_blueprint(alert_bp)
    app.register_blueprint(ml_bp)
    app.register_blueprint(cloud_resource_bp)
    app.register_blueprint(
    optimization_bp
    )
    app.register_blueprint(simulation_bp)
    app.register_blueprint(audit_bp)
    app.register_blueprint(report_bp)

    return app