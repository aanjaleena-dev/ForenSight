from pathlib import Path


# Supported file signatures

FILE_SIGNATURES = [
    {
        "signature": b"\xFF\xD8\xFF",
        "file_type": "JPEG Image",
        "extensions": [".jpg", ".jpeg"]
    },
    {
        "signature": b"\x89PNG\r\n\x1a\n",
        "file_type": "PNG Image",
        "extensions": [".png"]
    },
    {
        "signature": b"%PDF",
        "file_type": "PDF Document",
        "extensions": [".pdf"]
    },
    {
        "signature": b"PK\x03\x04",
        "file_type": "ZIP Archive",
        "extensions": [".zip"]
    },
    {
        "signature": b"GIF87a",
        "file_type": "GIF Image",
        "extensions": [".gif"]
    },
    {
        "signature": b"GIF89a",
        "file_type": "GIF Image",
        "extensions": [".gif"]
    },
    {
        "signature": b"BM",
        "file_type": "BMP Image",
        "extensions": [".bmp"]
    },
    {
        "signature": b"II*\x00",
        "file_type": "TIFF Image",
        "extensions": [".tif", ".tiff"]
    },
    {
        "signature": b"MM\x00*",
        "file_type": "TIFF Image",
        "extensions": [".tif", ".tiff"]
    }
]


def detect_file_type(file_path):

    with open(file_path, "rb") as file:
        header = file.read(16)

    detected_type = "Unknown"
    expected_extensions = []
    signature = None

    # Special detection for WEBP

    if (
        len(header) >= 12
        and header[:4] == b"RIFF"
        and header[8:12] == b"WEBP"
    ):

        detected_type = "WebP Image"
        expected_extensions = [".webp"]
        signature = header[:12].hex().upper()

    else:

        for item in FILE_SIGNATURES:

            if header.startswith(item["signature"]):

                detected_type = item["file_type"]

                expected_extensions = item["extensions"]

                signature = item["signature"].hex().upper()

                break

    # Compare detected type with filename extension

    extension = Path(file_path).suffix.lower()

    if detected_type == "Unknown":

        mismatch = None

    else:

        mismatch = extension not in expected_extensions

    return {
        "detected_type": detected_type,
        "extension": extension,
        "expected_extensions": expected_extensions,
        "extension_mismatch": mismatch,
        "signature": signature
    }