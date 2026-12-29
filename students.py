
import json
from pathlib import Path
from datetime import datetime

DATA_FILE = Path(__file__).parent / "data" / "students.json"

VALID_COHORTS = [
    "Data Analytics",
    "Software Engineering"
]

VALID_DAYS = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
]


def load_students():
    """Load student profiles from the JSON file."""

    if not DATA_FILE.exists():
        return []

    with open(DATA_FILE, "r") as file:
        return json.load(file)


def save_students(students):
    """Save student profiles to the JSON file."""

    DATA_FILE.parent.mkdir(exist_ok=True)

    with open(DATA_FILE, "w") as file:
        json.dump(students, file, indent=4)


def validate_availability(availability):
    """Check that availability days and times are valid."""

    if not isinstance(availability, list) or not availability:
        raise ValueError("Enter at least one available day.")

    selected_days = []

    for available_time in availability:

        if not isinstance(available_time, dict):
            raise ValueError("Availability must include a day and times.")

        day = available_time.get("day")
        start_time = available_time.get("start_time")
        end_time = available_time.get("end_time")

        if day not in VALID_DAYS:
            raise ValueError("Invalid day of the week.")

        if day in selected_days:
            raise ValueError("You selected the same day more than once.")

        selected_days.append(day)

        try:
            start = datetime.strptime(start_time, "%I:%M %p")
            end = datetime.strptime(end_time, "%I:%M %p")

        except (ValueError, TypeError):
            raise ValueError(
                "Use a time format like 3:00 PM or 10:30 AM."
            )

        if start >= end:
            raise ValueError("End time must be after start time.")


def add_student(name, cohort, skills, learning, needs_help, availability):
    """Create and save a new student profile."""

    students = load_students()

    if not name.strip():
        raise ValueError("Student name cannot be empty.")

    if cohort not in VALID_COHORTS:
        raise ValueError("Invalid fellowship.")

    validate_availability(availability)

    if students:
        student_id = max(
            student["student_id"] for student in students
        ) + 1
    else:
        student_id = 1

    new_student = {
        "student_id": student_id,
        "name": name.strip(),
        "cohort": cohort,
        "skills": skills,
        "learning": learning,
        "needs_help": needs_help,
        "availability": availability
    }

    students.append(new_student)
    save_students(students)

    return new_student


def view_students():
    """Return all student profiles."""

    return load_students()


def search_students(search_term):
    """Find students by name or skill."""

    students = load_students()
    matches = []

    search_term = search_term.lower().strip()

    for student in students:
        name = student["name"].lower()
        skills = " ".join(student["skills"]).lower()

        if search_term in name or search_term in skills:
            matches.append(student)

    return matches


def filter_by_cohort(cohort):
    """Return students from a specific fellowship."""

    students = load_students()
    matches = []

    for student in students:
        if student["cohort"] == cohort:
            matches.append(student)

    return matches
