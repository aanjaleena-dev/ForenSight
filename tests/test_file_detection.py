from modules.file_detection import detect_file_type


def test_jpeg_detection(tmp_path):

    file = tmp_path / "photo.jpg"

    file.write_bytes(b"\xFF\xD8\xFF" + b"\x00" * 20)

    result = detect_file_type(file)

    assert result["detected_type"] == "JPEG Image"
    assert result["extension_mismatch"] is False


def test_png_detection(tmp_path):

    file = tmp_path / "image.png"

    file.write_bytes(
        b"\x89PNG\r\n\x1a\n" + b"\x00" * 20
    )

    result = detect_file_type(file)

    assert result["detected_type"] == "PNG Image"
    assert result["extension_mismatch"] is False


def test_pdf_detection(tmp_path):

    file = tmp_path / "document.pdf"

    file.write_bytes(b"%PDF-1.7" + b"\x00" * 20)

    result = detect_file_type(file)

    assert result["detected_type"] == "PDF Document"
    assert result["extension_mismatch"] is False


def test_extension_mismatch(tmp_path):

    file = tmp_path / "document.jpg"

    file.write_bytes(b"%PDF-1.7" + b"\x00" * 20)

    result = detect_file_type(file)

    assert result["detected_type"] == "PDF Document"
    assert result["extension_mismatch"] is True


def test_unknown_file(tmp_path):

    file = tmp_path / "unknown.xyz"

    file.write_bytes(b"Random unknown content")

    result = detect_file_type(file)

    assert result["detected_type"] == "Unknown"
    assert result["extension_mismatch"] is None


def test_empty_file(tmp_path):

    file = tmp_path / "empty.txt"

    file.write_bytes(b"")

    result = detect_file_type(file)

    assert result["detected_type"] == "Unknown"
    assert result["extension_mismatch"] is None