from flask import Flask
from app.config import Config
from app.extensions import db, login_manager, migrate, mail

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Initialize extensions
    db.init_app(app)
    
    # Import models to register them with SQLAlchemy
    from app import models
    
    login_manager.init_app(app)
    migrate.init_app(app, db)
    mail.init_app(app)

    login_manager.login_view = 'auth.login'
    login_manager.login_message_category = 'info'

    # Register Blueprints
    from app.routes.auth import auth_bp
    from app.routes.public import public_bp
    from app.routes.freelancer import freelancer_bp
    from app.routes.client import client_bp
    from app.routes.proposals import proposals_bp
    from app.routes.messages import messages_bp
    from app.routes.admin import admin_bp
    
    app.register_blueprint(auth_bp)
    app.register_blueprint(public_bp)
    app.register_blueprint(freelancer_bp)
    app.register_blueprint(client_bp)
    app.register_blueprint(proposals_bp)
    app.register_blueprint(messages_bp)
    app.register_blueprint(admin_bp)

    return app
