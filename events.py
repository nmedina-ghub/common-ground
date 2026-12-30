
import json
from pathlib import Path
from datetime import datetime
from students import view_students

DATA_FILE = Path(__file__).parent / "data" / "events.json"

VALID_EVENT_TYPES = [
    "Project Collaboration",
    "Social Meetup"
]

VALID_COHORT_AUDIENCES = [
    "Data Analytics",
    "Software Engineering",
    "Both"
]

VALID_RESPONSES = ["Yes", "Maybe", "No"]


def load_events():
    """Load events from the JSON file."""

    if not DATA_FILE.exists():
        return []

    with open(DATA_FILE, "r") as file:
        events = json.load(file)

    # Keep older event records compatible with the current code.
    for event in events:

        if "cohort_audience" not in event:
            event["cohort_audience"] = event.get("audience", "Both")

        if "responses" not in event:
            event["responses"] = []

        if "host_name" not in event:
            event["host_name"] = "Not provided"

        if "start_time" not in event:
            event["start_time"] = "Not provided"

        if "end_time" not in event:
            event["end_time"] = "Not provided"

        if "common_ground_day" not in event:
            event["common_ground_day"] = (
                event.get("day") in ["Monday", "Thursday"]
            )

    return events


def save_events(events):
    """Save events to the JSON file."""

    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(DATA_FILE, "w") as file:
        json.dump(events, file, indent=4)


def create_event(
    name,
    description,
    event_type,
    date,
    start_time,
    end_time,
    location,
    host_name,
    cohort_audience
):
    """Create and save a community event."""

    events = load_events()

    if not name.strip():
        raise ValueError("Event name cannot be empty.")

    if event_type not in VALID_EVENT_TYPES:
        raise ValueError("Invalid event type.")

    if cohort_audience not in VALID_COHORT_AUDIENCES:
        raise ValueError("Invalid cohort audience.")

    if not host_name.strip():
        raise ValueError("Host name cannot be empty.")

    if not location.strip():
        raise ValueError("Event location cannot be empty.")

    try:
        event_date = datetime.strptime(date, "%Y-%m-%d")
    except (ValueError, TypeError):
        raise ValueError("Enter the date as YYYY-MM-DD.")

    try:
        start = datetime.strptime(start_time, "%I:%M %p")
        end = datetime.strptime(end_time, "%I:%M %p")
    except (ValueError, TypeError):
        raise ValueError("Use a time format like 3:00 PM.")

    if start >= end:
        raise ValueError("End time must be after start time.")

    if events:
        event_id = max(
            event["event_id"] for event in events
        ) + 1
    else:
        event_id = 1

    weekday = event_date.strftime("%A")

    new_event = {
        "event_id": event_id,
        "name": name.strip(),
        "description": description.strip(),
        "event_type": event_type,
        "date": date,
        "day": weekday,
        "start_time": start_time.strip().upper(),
        "end_time": end_time.strip().upper(),
        "location": location.strip(),
        "host_name": host_name.strip(),
        "cohort_audience": cohort_audience,
        "common_ground_day": weekday in ["Monday", "Thursday"],
        "responses": []
    }

    events.append(new_event)
    save_events(events)

    return new_event


def view_events():
    """Return all community events."""

    return load_events()


def filter_events_by_cohort_audience(cohort_audience):
    """Find events available to a selected fellowship."""

    if cohort_audience not in VALID_COHORT_AUDIENCES[:2]:
        raise ValueError("Choose a valid fellowship.")

    events = load_events()
    matches = []

    for event in events:
        if (
            event["cohort_audience"] == cohort_audience
            or event["cohort_audience"] == "Both"
        ):
            matches.append(event)

    return matches


def respond_to_event(event_id, student_id, response):
    """Save or update a student's event response."""

    students = view_students()
    events = load_events()

    # Find the student's existing profile.
    student = None

    for person in students:
        if person["student_id"] == student_id:
            student = person
            break

    if student is None:
        raise ValueError("Student profile not found.")

    if response not in VALID_RESPONSES:
        raise ValueError("Choose Yes, Maybe, or No.")

    # Find the selected event.
    selected_event = None

    for event in events:
        if event["event_id"] == event_id:
            selected_event = event
            break

    if selected_event is None:
        raise ValueError("Event not found.")

    # Make sure the student's fellowship can attend.
    if (
        selected_event["cohort_audience"] != "Both"
        and selected_event["cohort_audience"] != student["cohort"]
    ):
        raise ValueError(
            "This event is not available to your fellowship."
        )

    # Check whether this student already responded.
    existing_response = None

    for saved_response in selected_event["responses"]:
        if saved_response["student_id"] == student_id:
            existing_response = saved_response
            break

    if existing_response:
        # Update the response instead of creating a duplicate.
        existing_response["response"] = response
    else:
        selected_event["responses"].append({
            "student_id": student_id,
            "student_name": student["name"],
            "response": response
        })

    save_events(events)

    return response


def get_event_attendance(event_id):
    """Count Yes, Maybe, and No responses for an event."""

    events = load_events()

    for event in events:
        if event["event_id"] == event_id:

            attendance = {
                "Yes": 0,
                "Maybe": 0,
                "No": 0
            }

            for saved_response in event["responses"]:
                response = saved_response["response"]

                if response in attendance:
                    attendance[response] += 1

            return attendance

    raise ValueError("Event not found.")
