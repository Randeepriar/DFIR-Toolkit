import hashlib
def calculate_sha256(file_path):
    sha256_hash = hashlib.sha256()

    with open(file_path, "rb") as file:
        while chunk := file.read(4096):
            sha256_hash.update(chunk)

    return sha256_hash.hexdigest()
def verify_integrity(file_path, expected_hash):
    current_hash = calculate_sha256(file_path)
    return current_hash == expected_hash