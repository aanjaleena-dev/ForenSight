import os
import uuid
from pathlib import Path

from werkzeug.utils import secure_filename


ALLOWED_EXTENSIONS = {
    ".jpg", ".jpeg", ".png", ".gif",
    ".bmp", ".tif", ".tiff", ".webp",
    ".pdf", ".zip"
}


def validate_file(filename):
    """
    Validate the uploaded filename and extension.
    """

    if not filename:
        raise ValueError("No filename provided.")

    safe_filename = secure_filename(filename)

    if not safe_filename:
        raise ValueError("Invalid filename.")

    extension = Path(safe_filename).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise ValueError("Unsupported file extension.")

    return safe_filename


def save_uploaded_file(file, upload_folder):
    """
    Save an uploaded file using a random storage filename.

    The original filename is not used as the storage path.
    """

    original_filename = validate_file(file.filename)

    os.makedirs(upload_folder, exist_ok=True)

    extension = Path(original_filename).suffix.lower()

    stored_filename = f"{uuid.uuid4().hex}{extension}"

    destination = os.path.join(
        upload_folder,
        stored_filename
    )

    file.save(destination)

    file_size = os.path.getsize(destination)

    return {
        "original_filename": original_filename,
        "stored_filename": stored_filename,
        "file_path": destination,
        "file_size": file_size
    }