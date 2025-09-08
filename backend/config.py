import os

# Debug mode
DEBUG = True

# Database (SQLite for hackathon MVP)
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///cases.db")

# Uploads + thumbnails
UPLOAD_FOLDER = os.path.join(os.getcwd(), "uploads")
THUMBNAIL_FOLDER = os.path.join(os.getcwd(), "thumbnails")

# Ensure dirs exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(THUMBNAIL_FOLDER, exist_ok=True)
