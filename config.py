import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
OUTPUT_FOLDER = os.path.join(BASE_DIR, "outputs")
TEMP_FOLDER = os.path.join(BASE_DIR, "temp")

MAX_CONTENT_LENGTH = 20 * 1024 * 1024  # 20 MB

ALLOWED_EXTENSIONS = {
    "mp3",
    "wav",
    "m4a",
    "flac",
    "ogg"
}