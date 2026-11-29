from pathlib import Path
from src.evidence.manifest import create_evidence_record, save_evidence_record


PROJECT_ROOT = Path(__file__).resolve().parents[1]

file_path = PROJECT_ROOT / "sample_data" / "sample.txt"
manifest_path = PROJECT_ROOT / "sample_data" / "evidence_manifest.json"

record = create_evidence_record(file_path, "E-001")
save_evidence_record(record, manifest_path)

print("Trusted manifest created:")
print(record)