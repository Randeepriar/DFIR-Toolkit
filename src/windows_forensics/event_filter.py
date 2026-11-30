IMPORTANT_EVENT_IDS = {
    4624: "Successful Logon",
    4625: "Failed Logon",
    4688: "Process Creation",
    4720: "User Account Created",
    7045: "Service Installed",
}


def filter_by_event_ids(events, event_ids):
    event_ids = set(event_ids)

    return [
        event
        for event in events
        if event["event_id"] in event_ids
    ]


def filter_important_events(events):
    return filter_by_event_ids(
        events,
        IMPORTANT_EVENT_IDS.keys()
    )


def add_event_type(event):
    event["event_type"] = IMPORTANT_EVENT_IDS.get(
        event.get("event_id"),
        "Other"
    )

    return event