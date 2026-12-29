
from students import view_students
from datetime import datetime

# Days when both fellowships are in the building.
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

        # Find students from each fellowship available on this day.
        for student in students:

            for available_time in student["availability"]:

                if available_time["day"] == day:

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

        # Compare availability between the two fellowships.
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

                # Save the time if both students are available.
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
