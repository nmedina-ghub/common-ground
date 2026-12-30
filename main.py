
from students import (
    add_student,
    view_students,
    search_students,
    filter_by_cohort
)

from events import (
    create_event,
    view_events,
    filter_events_by_cohort_audience,
    respond_to_event,
    get_event_attendance
)

from availability import (
    view_availability,
    find_shared_availability
)


DAYS = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
]


def display_student(student):
    """Display one student profile."""

    print("\n------------------------------")
    print(f"Student ID: {student['student_id']}")
    print(f"Name: {student['name']}")
    print(f"Fellowship: {student['cohort']}")
    print(f"Skills: {', '.join(student['skills'])}")
    print(f"Currently learning: {student['learning']}")
    print(f"Needs help with: {student['needs_help']}")

    print("Availability:")

    for available_time in student["availability"]:

        if isinstance(available_time, dict):
            print(
                f"  {available_time['day']}: "
                f"{available_time['start_time']} - "
                f"{available_time['end_time']}"
            )
        else:
            print(f"  {available_time}")

    print("------------------------------")


def create_profile():
    """Collect information and create a student profile."""

    print("\n--- Create Student Profile ---")

    name = input("Name: ").strip()

    print("\nChoose your fellowship:")
    print("1. Data Analytics")
    print("2. Software Engineering")

    cohort_choice = input("Enter 1 or 2: ").strip()

    if cohort_choice == "1":
        cohort = "Data Analytics"
    elif cohort_choice == "2":
        cohort = "Software Engineering"
    else:
        print("Invalid fellowship selection.")
        return

    skills = input("Skills you can offer (separate with commas): ")
    learning = input("What are you currently learning? ")
    needs_help = input("What would you like help with? ")

    availability = []

    print("\n--- Enter Availability ---")
    print("Select all days you are available.")
    print("Separate your choices with commas.")

    for number, day in enumerate(DAYS, start=1):
        print(f"{number}. {day}")

    day_choices = input(
        "\nChoose your days (example: 1, 2, 4): "
    ).strip()

    try:
        selected_days = [
            int(choice.strip())
            for choice in day_choices.split(",")
        ]

        if not selected_days:
            raise ValueError

        if any(day < 1 or day > 7 for day in selected_days):
            raise ValueError

        if len(selected_days) != len(set(selected_days)):
            print("You selected the same day more than once.")
            return

    except ValueError:
        print("Invalid selection. Enter day numbers from 1 to 7.")
        return

    for day_number in selected_days:

        day = DAYS[day_number - 1]

        print(f"\n--- {day} Availability ---")

        start_time = input(
            "Available from (example: 3:00 PM): "
        ).strip()

        end_time = input(
            "Available until (example: 5:00 PM): "
        ).strip()

        availability.append({
            "day": day,
            "start_time": start_time.upper(),
            "end_time": end_time.upper()
        })

    skills = [
        skill.strip()
        for skill in skills.split(",")
        if skill.strip()
    ]

    try:
        student = add_student(
            name,
            cohort,
            skills,
            learning.strip(),
            needs_help.strip(),
            availability
        )

        print(f"\nProfile created for {student['name']}!")
        print(f"Your student ID is: {student['student_id']}")

    except ValueError as error:
        print(f"\nError: {error}")


def show_students():
    """Display all student profiles."""

    students = view_students()

    if not students:
        print("\nNo student profiles found.")
        return

    print("\n--- All Student Profiles ---")

    for student in students:
        display_student(student)


def find_student():
    """Search for students by name or skill."""

    search_term = input("\nEnter a name or skill: ")

    matches = search_students(search_term)

    if not matches:
        print("\nNo matching students found.")
        return

    print("\n--- Search Results ---")

    for student in matches:
        display_student(student)


def show_students_by_cohort():
    """Filter student profiles by fellowship."""

    print("\nChoose a fellowship:")
    print("1. Data Analytics")
    print("2. Software Engineering")

    choice = input("Enter 1 or 2: ").strip()

    if choice == "1":
        cohort = "Data Analytics"
    elif choice == "2":
        cohort = "Software Engineering"
    else:
        print("Invalid selection.")
        return

    students = filter_by_cohort(cohort)

    if not students:
        print(f"\nNo students found in {cohort}.")
        return

    print(f"\n--- {cohort} Students ---")

    for student in students:
        display_student(student)


def add_community_event():
    """Collect information and create a community event."""

    print("\n--- Create Community Event ---")

    name = input("Event name: ").strip()
    description = input("Event description: ").strip()

    print("\nChoose event type:")
    print("1. Project Collaboration")
    print("2. Social Meetup")

    event_choice = input("Enter 1 or 2: ").strip()

    if event_choice == "1":
        event_type = "Project Collaboration"
    elif event_choice == "2":
        event_type = "Social Meetup"
    else:
        print("Invalid event type.")
        return

    date = input("Event date (YYYY-MM-DD): ").strip()
    start_time = input("Start time (example: 3:00 PM): ").strip()
    end_time = input("End time (example: 5:00 PM): ").strip()
    location = input("Event location: ").strip()
    host_name = input("Event host name: ").strip()

    print("\nChoose cohort audience:")
    print("1. Data Analytics")
    print("2. Software Engineering")
    print("3. Both")

    audience_choice = input("Enter 1, 2, or 3: ").strip()

    if audience_choice == "1":
        cohort_audience = "Data Analytics"
    elif audience_choice == "2":
        cohort_audience = "Software Engineering"
    elif audience_choice == "3":
        cohort_audience = "Both"
    else:
        print("Invalid cohort audience.")
        return

    try:
        event = create_event(
            name,
            description,
            event_type,
            date,
            start_time,
            end_time,
            location,
            host_name,
            cohort_audience
        )

        print(f"\nEvent created: {event['name']}")

        if event["common_ground_day"]:
            print("This event is on a Common Ground Day!")

    except ValueError as error:
        print(f"\nError: {error}")


def show_events():
    """Display all community events and attendance."""

    events = view_events()

    if not events:
        print("\nNo community events found.")
        return

    print("\n--- All Community Events ---")

    for event in events:

        attendance = get_event_attendance(event["event_id"])

        print("\n------------------------------")
        print(f"Event ID: {event['event_id']}")
        print(f"Event: {event['name']}")
        print(f"Description: {event['description']}")
        print(f"Type: {event['event_type']}")
        print(f"Date: {event['date']} ({event['day']})")
        print(
            f"Time: {event.get('start_time', 'Not provided')} - "
            f"{event.get('end_time', 'Not provided')}"
        )
        print(f"Location: {event['location']}")
        print(f"Host: {event.get('host_name', 'Not provided')}")
        print(f"Cohort Audience: {event['cohort_audience']}")

        print("\nAttendance:")
        print(f"Yes: {attendance['Yes']}")
        print(f"Maybe: {attendance['Maybe']}")
        print(f"No: {attendance['No']}")

        if event["common_ground_day"]:
            print("Common Ground Day: Yes")

        print("------------------------------")


def show_events_by_cohort():
    """Display events available to a selected fellowship."""

    print("\nChoose a fellowship:")
    print("1. Data Analytics")
    print("2. Software Engineering")

    choice = input("Enter 1 or 2: ").strip()

    if choice == "1":
        cohort_audience = "Data Analytics"
    elif choice == "2":
        cohort_audience = "Software Engineering"
    else:
        print("Invalid selection.")
        return

    events = filter_events_by_cohort_audience(cohort_audience)

    if not events:
        print("\nNo events found for this fellowship.")
        return

    print(f"\n--- Events for {cohort_audience} ---")

    for event in events:

        print("\n------------------------------")
        print(f"Event ID: {event['event_id']}")
        print(f"Event: {event['name']}")
        print(f"Date: {event['date']} ({event['day']})")
        print(
            f"Time: {event.get('start_time', 'Not provided')} - "
            f"{event.get('end_time', 'Not provided')}"
        )
        print(f"Host: {event.get('host_name', 'Not provided')}")
        print(f"Location: {event['location']}")
        print(f"Cohort Audience: {event['cohort_audience']}")
        print("------------------------------")


def show_availability():
    """Display availability for all students."""

    availability_list = view_availability()

    if not availability_list:
        print("\nNo student availability found.")
        return

    print("\n--- Student Availability ---")

    for student in availability_list:

        print(f"\n{student['name']} - {student['cohort']}")

        for available_time in student["availability"]:

            if isinstance(available_time, dict):
                print(
                    f"  {available_time['day']}: "
                    f"{available_time['start_time']} - "
                    f"{available_time['end_time']}"
                )
            else:
                print(f"  {available_time}")


def show_shared_availability():
    """Display overlapping availability between fellowships."""

    shared_times = find_shared_availability()

    if not shared_times:
        print("\nNo shared availability found.")
        return

    print("\n--- Shared Availability ---")

    for match in shared_times:

        print(f"\nDay: {match['day']}")

        print(
            "Data Analytics: "
            f"{match['data_analytics_student']}"
        )

        print(
            "Software Engineering: "
            f"{match['software_engineering_student']}"
        )

        print(
            f"Shared time: {match['start_time']} - "
            f"{match['end_time']}"
        )

        if match["common_ground_day"]:
            print("Common Ground Day!")


def rsvp_to_event():
    """Allow a student with a profile to respond to an event."""

    students = view_students()
    events = view_events()

    if not students:
        print("\nNo student profiles found. Create a profile first.")
        return

    if not events:
        print("\nNo events are available.")
        return

    print("\n--- Select Your Student Profile ---")

    for student in students:
        print(
            f"{student['student_id']}. "
            f"{student['name']} - {student['cohort']}"
        )

    try:
        student_id = int(input("\nEnter your student ID: "))
    except ValueError:
        print("Enter a valid student ID.")
        return

    print("\n--- Available Events ---")

    for event in events:
        print(f"{event['event_id']}. {event['name']}")

    try:
        event_id = int(input("\nEnter the event ID: "))
    except ValueError:
        print("Enter a valid event ID.")
        return

    print("\nChoose your response:")
    print("1. Yes")
    print("2. Maybe")
    print("3. No")

    choice = input("Enter 1, 2, or 3: ").strip()

    if choice == "1":
        response = "Yes"
    elif choice == "2":
        response = "Maybe"
    elif choice == "3":
        response = "No"
    else:
        print("Invalid response.")
        return

    try:
        saved_response = respond_to_event(
            event_id,
            student_id,
            response
        )

        print(f"\nYour response has been saved: {saved_response}")

    except ValueError as error:
        print(f"\nError: {error}")


def show_event_attendance():
    """Display attendance counts for a selected event."""

    events = view_events()

    if not events:
        print("\nNo events found.")
        return

    print("\n--- Select an Event ---")

    for event in events:
        print(f"{event['event_id']}. {event['name']}")

    try:
        event_id = int(input("\nEnter the event ID: "))
        attendance = get_event_attendance(event_id)

        print("\n--- Event Attendance ---")
        print(f"Yes: {attendance['Yes']}")
        print(f"Maybe: {attendance['Maybe']}")
        print(f"No: {attendance['No']}")

    except ValueError as error:
        print(f"\nError: {error}")


def main():
    """Display the main menu and run the program."""

    while True:

        print("\n================================")
        print("        COMMON GROUND")
        print("================================")

        print("1. Create student profile")
        print("2. View all students")
        print("3. Search students")
        print("4. Filter students by fellowship")
        print("5. Create community event")
        print("6. View all events")
        print("7. Filter events by fellowship")
        print("8. View student availability")
        print("9. Find shared availability")
        print("10. RSVP to an event")
        print("11. View event attendance")
        print("12. Exit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            create_profile()

        elif choice == "2":
            show_students()

        elif choice == "3":
            find_student()

        elif choice == "4":
            show_students_by_cohort()

        elif choice == "5":
            add_community_event()

        elif choice == "6":
            show_events()

        elif choice == "7":
            show_events_by_cohort()

        elif choice == "8":
            show_availability()

        elif choice == "9":
            show_shared_availability()

        elif choice == "10":
            rsvp_to_event()

        elif choice == "11":
            show_event_attendance()

        elif choice == "12":
            print("\nThank you for using COMMON GROUND!")
            break

        else:
            print("\nInvalid menu selection. Choose 1-12.")


if __name__ == "__main__":
    main()
