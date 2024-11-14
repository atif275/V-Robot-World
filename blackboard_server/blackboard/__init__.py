from flask import Flask
from flask_sqlalchemy import SQLAlchemy

# Create a single instance of SQLAlchemy outside the app context
db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///blackboard.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # Initialize SQLAlchemy with the app context
    db.init_app(app)

    # Register blueprints
    from .routes import blueprint
    app.register_blueprint(blueprint)

    # Create the database tables if they do not exist
    with app.app_context():
        db.create_all()

    return app
