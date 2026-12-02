from pathlib import Path

from src.evidence.hashing import calculate_sha256
from .file_metadata import get_file_metadata
from .file_signature import detect_file_signature
from .extension_analysis import analyze_extension


def analyze_file(file_path):
    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(
            f"File not found: {file_path}"
        )

    metadata = get_file_metadata(file_path)
    signature = detect_file_signature(file_path)
    extension_info = analyze_extension(file_path)
    file_hash = calculate_sha256(file_path)

    return {
        "file_name": metadata["file_name"],
        "file_path": metadata["file_path"],
        "file_size": metadata["file_size"],
        "created_time": metadata["created_time"],
        "modified_time": metadata["modified_time"],
        "accessed_time": metadata["accessed_time"],
        "extension": metadata["extension"],
        "detected_file_type": signature,
        "suspicious_extension": extension_info[
            "suspicious_extension"
        ],
        "sha256": file_hash,
    }