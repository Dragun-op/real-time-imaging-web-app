import os

# Base directory
BASE_DIR = os.path.abspath(os.path.dirname(__file__))

# Upload directories
UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
THUMBNAIL_FOLDER = os.path.join(BASE_DIR, "thumbnails")

# Database
DATABASE_URL = "sqlite:///" + os.path.join(BASE_DIR, "cases.db")
# for Postgres in future:
# DATABASE_URL = "postgresql://user:password@localhost/dbname"

# App settings
DEBUG = True
SECRET_KEY = os.environ.get("SECRET_KEY", "super-secret-key")

# Ensure folders exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(THUMBNAIL_FOLDER, exist_ok=True)
