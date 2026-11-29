from pathlib import Path
from src.evidence.manifest import load_evidence_record
from src.evidence.hashing import verify_integrity


PROJECT_ROOT = Path(__file__).resolve().parents[1]

file_path = PROJECT_ROOT / "sample_data" / "sample.txt"
manifest_path = PROJECT_ROOT / "sample_data" / "evidence_manifest.json"

record = load_evidence_record(manifest_path)

print("Loaded manifest:")
print(record)

integrity_verified = verify_integrity(
    file_path,
    record["sha256"]
)

print("\nIntegrity verified:", integrity_verified)