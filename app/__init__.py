import time

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.exc import OperationalError

from .config import Config

db = SQLAlchemy()


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)

    from .routes import bp  # Controller layer
    app.register_blueprint(bp)

    with app.app_context():
        _create_tables_with_retry()

    return app


def _create_tables_with_retry(retries=10, delay=3):
    """The database container may start slower than the web container."""
    for attempt in range(1, retries + 1):
        try:
            db.create_all()
            return
        except OperationalError:
            if attempt == retries:
                raise
            print(f"Database not ready (attempt {attempt}/{retries}), retrying...")
            time.sleep(delay)
