import json
from pathlib import Path
from datetime import datetime

DATA_FILE = Path(__file__).parent / "data" / "events.json"

VALID_EVENT_TYPES = ["Project Collaboration", "Social Meetup"]
VALID_AUDIENCES = ["Data Analytics", "Software Engineering", "Both"]


def load_events():
    """Load events from the JSON file."""

    if not DATA_FILE.exists():
        return []

    with open(DATA_FILE, "r") as file:
        return json.load(file)


def save_events(events):
    """Save events to the JSON file."""

    with open(DATA_FILE, "w") as file:
        json.dump(events, file, indent=4)


def create_event(name, description, event_type, date, time, location, audience):
    """Create and save a new community event."""

    events = load_events()

    if not name.strip():
        raise ValueError("Event name cannot be empty.")

    if event_type not in VALID_EVENT_TYPES:
        raise ValueError("Invalid event type.")

    if audience not in VALID_AUDIENCES:
        raise ValueError("Invalid audience.")

    # Check that the date follows YYYY-MM-DD.
    try:
        event_date = datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Enter the date as YYYY-MM-DD.")

    if not time.strip():
        raise ValueError("Event time cannot be empty.")

    if not location.strip():
        raise ValueError("Event location cannot be empty.")

    # Identify Monday and Thursday collaboration days.
    weekday = event_date.strftime("%A")
    common_ground_day = weekday in ["Monday", "Thursday"]

    if events:
        event_id = max(event["event_id"] for event in events) + 1
    else:
        event_id = 1

    new_event = {
        "event_id": event_id,
        "name": name.strip(),
        "description": description.strip(),
        "event_type": event_type,
        "date": date,
        "day": weekday,
        "time": time.strip(),
        "location": location.strip(),
        "audience": audience,
        "common_ground_day": common_ground_day
    }

    events.append(new_event)
    save_events(events)

    return new_event


def view_events():
    """Return all community events."""

    return load_events()


def filter_events_by_audience(audience):
    """Find events for a specific fellowship."""

    events = load_events()
    matches = []

    for event in events:
        if event["audience"] == audience or event["audience"] == "Both":
            matches.append(event)

    return matches
