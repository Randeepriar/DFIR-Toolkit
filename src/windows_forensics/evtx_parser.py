import xml.etree.ElementTree as ET
from pathlib import Path

from Evtx.Evtx import Evtx


def parse_event_xml(xml_data):
    root = ET.fromstring(xml_data)

    system = root.find("./{*}System")

    if system is None:
        return None

    event_id_element = system.find("./{*}EventID")
    provider_element = system.find("./{*}Provider")
    computer_element = system.find("./{*}Computer")
    time_element = system.find("./{*}TimeCreated")

    event_id = None
    provider = None
    computer = None
    timestamp = None

    if event_id_element is not None:
        event_id = event_id_element.text

    if provider_element is not None:
        provider = provider_element.attrib.get("Name")

    if computer_element is not None:
        computer = computer_element.text

    if time_element is not None:
        timestamp = time_element.attrib.get("SystemTime")

    event_data = {}

    event_data_element = root.find("./{*}EventData")

    if event_data_element is not None:

        for data in event_data_element.findall("./{*}Data"):

            name = data.attrib.get("Name")
            value = data.text

            if name:
                event_data[name] = value

    return {
        "timestamp": timestamp,
        "event_id": int(event_id) if event_id else None,
        "provider": provider,
        "computer": computer,
        "event_data": event_data,
    }


def parse_evtx(file_path):
    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(
            f"EVTX file not found: {file_path}"
        )

    events = []

    with Evtx(str(file_path)) as log:

        for record in log.records():

            xml_data = record.xml()

            event = parse_event_xml(xml_data)

            if event:
                events.append(event)

    return events