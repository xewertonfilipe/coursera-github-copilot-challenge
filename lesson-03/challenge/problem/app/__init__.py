"""
Application factory for Todo app.
Initializes and configures the Flask application.
"""

from flask import Flask
from app.models.todo_model import db
from app.routes.todo_routes import todo_bp
import config


def create_app(config_name='DevelopmentConfig'):
    """
    Application factory function.
    Creates and configures a Flask app instance.
    
    Args:
        config_name (str): Name of the configuration class to use.
                          Defaults to 'DevelopmentConfig'.
    
    Returns:
        Flask: Configured Flask application instance.
    """
    # Create Flask app instance with custom template folder
    app = Flask(__name__, template_folder='templates')
    
    # Load configuration from config module
    app.config.from_object(getattr(config, config_name))
    
    # Initialize SQLAlchemy with app
    db.init_app(app)
    
    # Create database tables within app context
    with app.app_context():
        db.create_all()
    
    # Register blueprints
    app.register_blueprint(todo_bp)
    
    return app
