import io
import os
import pytest

from werkzeug.datastructures import FileStorage

from modules.upload import (
    validate_file,
    save_uploaded_file
)


def test_valid_filename():
    result = validate_file("sample.jpg")

    assert result == "sample.jpg"


def test_invalid_extension():
    with pytest.raises(ValueError):
        validate_file("malware.exe")


def test_empty_filename():
    with pytest.raises(ValueError):
        validate_file("")


def test_save_uploaded_file(tmp_path):

    uploaded_file = FileStorage(
        stream=io.BytesIO(b"Sample forensic evidence"),
        filename="evidence.pdf"
    )

    result = save_uploaded_file(
        uploaded_file,
        str(tmp_path)
    )

    assert os.path.exists(result["file_path"])
    assert result["original_filename"] == "evidence.pdf"
    assert result["file_size"] == len(b"Sample forensic evidence")