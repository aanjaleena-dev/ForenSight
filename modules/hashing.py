import hashlib


def calculate_file_hashes(file_path):
    """
    Calculate MD5 and SHA-256 hashes of a file.

    Reads the file in chunks to avoid loading
    the entire file into memory.

    Args:
        file_path (str): Path to the file.

    Returns:
        dict: MD5 and SHA-256 hash values.
    """

    md5_hash = hashlib.md5()
    sha256_hash = hashlib.sha256()

    chunk_size = 4096

    with open(file_path, "rb") as file:

        while True:

            chunk = file.read(chunk_size)

            if not chunk:
                break

            md5_hash.update(chunk)
            sha256_hash.update(chunk)

    return {
        "md5": md5_hash.hexdigest(),
        "sha256": sha256_hash.hexdigest()
    }