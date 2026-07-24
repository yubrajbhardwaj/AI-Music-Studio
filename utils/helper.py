import os
import uuid

from werkzeug.utils import secure_filename
from config import ALLOWED_EXTENSIONS


def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower()
        in ALLOWED_EXTENSIONS
    )


def unique_filename(filename):

    extension = filename.rsplit(".", 1)[1].lower()

    return f"{uuid.uuid4().hex}.{extension}"


def safe_filename(filename):

    return secure_filename(filename)