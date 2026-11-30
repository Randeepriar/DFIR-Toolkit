from pathlib import Path

from src.windows_forensics.evtx_parser import parse_evtx


PROJECT_ROOT = Path(__file__).resolve().parents[1]

evtx_file = (
    PROJECT_ROOT
    / "sample_data"
    / "Security.evtx"
)

events = parse_evtx(evtx_file)

print("Total events:", len(events))

if events:
    print("\nFirst event:")
    print(events[0])