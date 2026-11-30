from datetime import datetime


def normalize_timestamp(timestamp):
    if not timestamp:
        return None

    try:
        timestamp = timestamp.replace("Z", "+00:00")

        parsed_time = datetime.fromisoformat(timestamp)

        return parsed_time.isoformat()

    except ValueError:
        return timestamp


def create_event_description(event):
    event_id = event.get("event_id")
    event_data = event.get("event_data", {})

    if event_id == 4624:
        username = event_data.get(
            "TargetUserName",
            "Unknown user"
        )
        return f"Successful logon by {username}"

    elif event_id == 4625:
        username = event_data.get(
            "TargetUserName",
            "Unknown user"
        )
        return f"Failed logon attempt for {username}"

    elif event_id == 4688:
        process_name = event_data.get(
            "NewProcessName",
            "Unknown process"
        )
        return f"Process created: {process_name}"

    elif event_id == 4720:
        username = event_data.get(
            "TargetUserName",
            "Unknown user"
        )
        return f"User account created: {username}"

    elif event_id == 7045:
        service_name = event_data.get(
            "ServiceName",
            "Unknown service"
        )
        return f"Service installed: {service_name}"

    return "Windows event recorded"


def normalize_event(event):
    event["timestamp"] = normalize_timestamp(
        event.get("timestamp")
    )

    event["description"] = create_event_description(
        event
    )

    return event


def create_timeline(events):
    timeline = []

    for event in events:
        normalized_event = normalize_event(
            event.copy()
        )

        timeline.append(normalized_event)

    timeline.sort(
        key=lambda event: event["timestamp"]
        if event["timestamp"]
        else ""
    )

    return timeline