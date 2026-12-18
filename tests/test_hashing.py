import hashlib

from modules.hashing import calculate_file_hashes


def test_hash_generation(tmp_path):

    test_file = tmp_path / "sample.txt"

    content = b"ForenSight Digital Forensics"

    test_file.write_bytes(content)

    result = calculate_file_hashes(str(test_file))

    expected_md5 = hashlib.md5(content).hexdigest()

    expected_sha256 = hashlib.sha256(content).hexdigest()

    assert result["md5"] == expected_md5

    assert result["sha256"] == expected_sha256


def test_empty_file_hashing(tmp_path):

    test_file = tmp_path / "empty.txt"

    test_file.write_bytes(b"")

    result = calculate_file_hashes(str(test_file))

    assert result["md5"] == hashlib.md5(b"").hexdigest()

    assert result["sha256"] == hashlib.sha256(b"").hexdigest()