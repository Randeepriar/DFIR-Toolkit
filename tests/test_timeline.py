from pathlib import Path

from src.windows_forensics.evtx_parser import parse_evtx
from src.windows_forensics.event_filter import (
    filter_important_events,
    add_event_type
)
from src.windows_forensics.timeline import create_timeline


PROJECT_ROOT = Path(__file__).resolve().parents[1]

evtx_file = (
    PROJECT_ROOT
    / "sample_data"
    / "Security.evtx"
)

events = parse_evtx(evtx_file)

important_events = filter_important_events(events)

for event in important_events:
    add_event_type(event)

timeline = create_timeline(important_events)

print("Timeline events:", len(timeline))

print("\nFirst 10 timeline events:")

for event in timeline[:10]:
    print(
        event["timestamp"],
        "|",
        event["event_id"],
        "|",
        event["event_type"],
        "|",
        event["description"]
    )