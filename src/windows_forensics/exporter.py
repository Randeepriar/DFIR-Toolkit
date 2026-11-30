import csv
from pathlib import Path


def export_timeline_to_csv(events, output_path):
    output_path = Path(output_path)

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    fieldnames = [
        "timestamp",
        "event_id",
        "event_type",
        "provider",
        "computer",
        "description",
    ]

    with open(
        output_path,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()

        for event in events:
            writer.writerow({
                "timestamp": event.get("timestamp"),
                "event_id": event.get("event_id"),
                "event_type": event.get("event_type"),
                "provider": event.get("provider"),
                "computer": event.get("computer"),
                "description": event.get("description"),
            })