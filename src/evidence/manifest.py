import json
from pathlib import Path


def create_evidence_record(file_path, evidence_id):
    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(f"Evidence file not found: {file_path}")

    file_size = file_path.stat().st_size

    from .hashing import calculate_sha256

    file_hash = calculate_sha256(file_path)

    record = {
        "evidence_id": evidence_id,
        "file_name": file_path.name,
        "file_path": str(file_path),
        "file_size": file_size,
        "sha256": file_hash,
    }

    return record


def save_evidence_record(record, output_path):
    output_path = Path(output_path)

    with open(output_path, "w") as file:
        json.dump(record, file, indent=4)
def load_evidence_record(manifest_path):
    manifest_path = Path(manifest_path)

    with open(manifest_path, "r") as file:
        record = json.load(file)

    return record