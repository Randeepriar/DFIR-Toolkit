from pathlib import Path

from src.windows_forensics.evtx_parser import parse_evtx
from src.windows_forensics.event_filter import (
    filter_important_events,
    add_event_type
)
from src.windows_forensics.timeline import create_timeline


PROJECT_ROOT = Path(__file__).resolve().parents[1]

EVTX_FILE = (
    PROJECT_ROOT
    / "sample_data"
    / "Security.evtx"
)


print("=" * 60)
print("DFIR TOOLKIT - WINDOWS FORENSICS TEST")
print("=" * 60)


print("\n[1] Testing EVTX parser...")

events = parse_evtx(EVTX_FILE)

assert len(events) > 0

print(f"PASS - Parsed {len(events)} events")


print("\n[2] Testing event filtering...")

important_events = filter_important_events(events)

assert len(important_events) > 0

print(
    f"PASS - Found {len(important_events)} important events"
)


print("\n[3] Testing event classification...")

for event in important_events:
    add_event_type(event)

assert all(
    event.get("event_type") != "Other"
    for event in important_events
)

print("PASS - Event classification successful")


print("\n[4] Testing timeline creation...")

timeline = create_timeline(important_events)

assert len(timeline) == len(important_events)

print(
    f"PASS - Created timeline with {len(timeline)} events"
)


print("\n[5] Testing timeline structure...")

required_fields = [
    "timestamp",
    "event_id",
    "event_type",
    "provider",
    "computer",
    "description",
]

first_event = timeline[0]

for field in required_fields:
    assert field in first_event

print("PASS - Timeline contains required fields")


print("\n" + "=" * 60)
print("ALL WINDOWS FORENSICS TESTS PASSED")
print("=" * 60)