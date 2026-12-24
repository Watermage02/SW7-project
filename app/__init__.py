# source for setting up JWL : https://flask-jwt-extended.readthedocs.io/en/stable/basic_usage.html 
# source for setting up Blueprint: https://flask.palletsprojects.com/en/stable/blueprints/

import os
from flask import Flask, app
from flask_cors import CORS
from flasgger import Swagger
from pathlib import Path
from flask_jwt_extended import JWTManager

def create_app():
    app = Flask(__name__)
    CORS(app)  # Enable CORS for development

    secret_key = os.environ.get("JWT_SECRET_KEY")
    if not secret_key:
        raise RuntimeError("JWT_SECRET_KEY is not configured")
    app.config["JWT_SECRET_KEY"] = secret_key
    app.config["JWT_ACCESS_TOKEN_EXPIRES"] = 1800
    JWTManager(app)   
 
    project_root = Path(__file__).resolve().parent.parent
    app.config["UPLOAD_FOLDER"] = str(project_root / "uploads")
    app.config["MAX_CONTENT_LENGTH"] = 16000000 # 16 MB
    swagger_file = project_root / "openapi.yaml"
    Swagger(app, template_file=str(swagger_file))

    from app.routes.classrooms import classrooms_bp
    from app.routes.measurements import measurements_bp
    from app.routes.auth import auth_bp
    from app.routes.users import users_bp
    from app.routes.forecasting import forecasting_bp

    app.register_blueprint(classrooms_bp)
    app.register_blueprint(users_bp)
    app.register_blueprint(measurements_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(forecasting_bp)
    
    return app