from pathlib import Path
from src.evidence.hashing import calculate_sha256, verify_integrity


PROJECT_ROOT = Path(__file__).resolve().parents[1]
file_path = PROJECT_ROOT / "sample_data" / "sample.txt"

hash_value = calculate_sha256(file_path)
expected_hash = hash_value
is_valid = verify_integrity(file_path, expected_hash)

print("SHA-256:", hash_value)
print("Integrity verified:", is_valid)