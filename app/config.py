import os


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-only-secret")
    # SQLite by default; PostgreSQL when DATABASE_URL is set (Docker Compose)
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL") or "sqlite:///taskflow.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
