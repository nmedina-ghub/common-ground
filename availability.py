
from students import view_students
from datetime import datetime

COMMON_GROUND_DAYS = ["Monday", "Thursday"]

DAYS_OF_WEEK = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
]


def view_availability():
    """Return student profiles with their availability."""

    students = view_students()
    availability_list = []

    for student in students:
        availability_list.append({
            "name": student["name"],
            "cohort": student["cohort"],
            "availability": student["availability"]
        })

    return availability_list


def find_shared_availability():
    """Find overlapping availability between the two fellowships."""

    students = view_students()
    shared_times = []

    for day in DAYS_OF_WEEK:

        data_analytics = []
        software_engineering = []

        for student in students:

            for available_time in student["availability"]:

                # Ignore old availability entries that use plain text.
                if not isinstance(available_time, dict):
                    continue

                if available_time["day"] != day:
                    continue

                start = datetime.strptime(
                    available_time["start_time"], "%I:%M %p"
                )

                end = datetime.strptime(
                    available_time["end_time"], "%I:%M %p"
                )

                if student["cohort"] == "Data Analytics":
                    data_analytics.append({
                        "name": student["name"],
                        "start": start,
                        "end": end
                    })

                elif student["cohort"] == "Software Engineering":
                    software_engineering.append({
                        "name": student["name"],
                        "start": start,
                        "end": end
                    })

        # Compare students from both fellowships.
        for da_student in data_analytics:

            for se_student in software_engineering:

                overlap_start = max(
                    da_student["start"],
                    se_student["start"]
                )

                overlap_end = min(
                    da_student["end"],
                    se_student["end"]
                )

                if overlap_start < overlap_end:

                    shared_times.append({
                        "day": day,
                        "data_analytics_student": da_student["name"],
                        "software_engineering_student": se_student["name"],
                        "start_time": overlap_start.strftime("%I:%M %p"),
                        "end_time": overlap_end.strftime("%I:%M %p"),
                        "common_ground_day": day in COMMON_GROUND_DAYS
                    })

    return shared_times
