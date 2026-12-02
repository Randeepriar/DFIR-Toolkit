from pathlib import Path

from src.file_forensics.file_metadata import get_file_metadata
from src.file_forensics.file_signature import detect_file_signature
from src.file_forensics.extension_analysis import analyze_extension
from src.file_forensics.file_analyzer import analyze_file
from src.evidence.hashing import calculate_sha256


PROJECT_ROOT = Path(__file__).resolve().parents[1]

TEST_FILE = (
    PROJECT_ROOT
    / "sample_data"
    / "sample.txt"
)


print("=" * 60)
print("DFIR TOOLKIT - FILE FORENSICS TEST")
print("=" * 60)


print("\n[1] Testing file metadata...")

metadata = get_file_metadata(TEST_FILE)

assert metadata["file_name"] == "sample.txt"
assert metadata["file_size"] > 0
assert metadata["extension"] == ".txt"

print("PASS - File metadata extracted")
print(metadata)


print("\n[2] Testing file signature detection...")

signature = detect_file_signature(TEST_FILE)

print(f"Detected file type: {signature}")

assert isinstance(signature, str)

print("PASS - File signature detection completed")


print("\n[3] Testing extension analysis...")

extension_info = analyze_extension(TEST_FILE)

assert extension_info["extension"] == ".txt"
assert extension_info["suspicious_extension"] is False

print("PASS - Extension analysis completed")
print(extension_info)


print("\n[4] Testing SHA-256 hash calculation...")

file_hash = calculate_sha256(TEST_FILE)

assert len(file_hash) == 64

print(f"SHA-256: {file_hash}")
print("PASS - SHA-256 hash calculated successfully")


print("\n[5] Testing complete file analysis...")

analysis = analyze_file(TEST_FILE)

required_fields = [
    "file_name",
    "file_path",
    "file_size",
    "created_time",
    "modified_time",
    "accessed_time",
    "extension",
    "detected_file_type",
    "suspicious_extension",
    "sha256",
]

for field in required_fields:
    assert field in analysis

assert analysis["file_name"] == "sample.txt"
assert analysis["sha256"] == file_hash

print("PASS - Complete file analysis successful")
print(analysis)


print("\n[6] Testing missing file handling...")

missing_file = (
    PROJECT_ROOT
    / "sample_data"
    / "does_not_exist.txt"
)

try:
    analyze_file(missing_file)

    assert False, (
        "Expected FileNotFoundError was not raised"
    )

except FileNotFoundError:
    print("PASS - Missing file handled correctly")


print("\n" + "=" * 60)
print("ALL FILE FORENSICS TESTS PASSED")
print("=" * 60)