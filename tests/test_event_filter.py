from pathlib import Path

from src.windows_forensics.evtx_parser import parse_evtx
from src.windows_forensics.event_filter import (
    filter_important_events
)


PROJECT_ROOT = Path(__file__).resolve().parents[1]

evtx_file = (
    PROJECT_ROOT
    / "sample_data"
    / "Security.evtx"
)

events = parse_evtx(evtx_file)

important_events = filter_important_events(events)

print("Total events:", len(events))
print("Important events:", len(important_events))

print("\nImportant Event IDs:")

for event in important_events[:10]:
    print(
        event["event_id"],
        event["timestamp"]
    )