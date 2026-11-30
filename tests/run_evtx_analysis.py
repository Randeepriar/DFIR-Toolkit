from pathlib import Path

from src.windows_forensics.evtx_parser import parse_evtx
from src.windows_forensics.event_filter import (
    filter_important_events,
    add_event_type
)
from src.windows_forensics.timeline import create_timeline
from src.windows_forensics.exporter import (
    export_timeline_to_csv
)


PROJECT_ROOT = Path(__file__).resolve().parents[1]

EVTX_FILE = (
    PROJECT_ROOT
    / "sample_data"
    / "Security.evtx"
)

OUTPUT_FILE = (
    PROJECT_ROOT
    / "outputs"
    / "windows_timeline.csv"
)


print("=" * 60)
print("DFIR TOOLKIT - WINDOWS EVENT LOG ANALYSIS")
print("=" * 60)

print("\n[1] Parsing EVTX file...")

events = parse_evtx(EVTX_FILE)

print(f"Total events parsed: {len(events)}")

print("\n[2] Filtering important Event IDs...")

important_events = filter_important_events(events)

print(
    f"Important events found: {len(important_events)}"
)

print("\n[3] Classifying events...")

for event in important_events:
    add_event_type(event)

print("\n[4] Creating timeline...")

timeline = create_timeline(important_events)

print(f"Timeline events: {len(timeline)}")

print("\n[5] Sample timeline:")

for event in timeline[:10]:
    print(
        f"{event['timestamp']} | "
        f"{event['event_id']} | "
        f"{event['event_type']} | "
        f"{event['description']}"
    )

print("\n[6] Exporting timeline...")

export_timeline_to_csv(
    timeline,
    OUTPUT_FILE
)

print(f"Timeline saved to: {OUTPUT_FILE}")

print("\nAnalysis complete.")