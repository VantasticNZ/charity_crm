# core.py
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from config import DemoConfig, LiveConfig

db = SQLAlchemy()

def create_app(live=False):
    """Create and configure the Flask app."""
    app = Flask(__name__)
    app.config.from_object(LiveConfig if live else DemoConfig)
    db.init_app(app)
    return app
