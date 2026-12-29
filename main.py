
from students import (
    add_student,
    view_students,
    search_students,
    filter_by_cohort
)

from events import (
    create_event,
    view_events,
    filter_events_by_audience
)


def display_student(student):
    """Display one student profile."""

    print("\n------------------------------")
    print(f"Name: {student['name']}")
    print(f"Fellowship: {student['cohort']}")
    print(f"Skills: {', '.join(student['skills'])}")
    print(f"Currently learning: {student['learning']}")
    print(f"Needs help with: {student['needs_help']}")
    print(f"Availability: {', '.join(student['availability'])}")
    print("------------------------------")


def display_event(event):
    """Display one community event."""

    print("\n------------------------------")
    print(f"Event: {event['name']}")
    print(f"Description: {event['description']}")
    print(f"Type: {event['event_type']}")
    print(f"Date: {event['date']} ({event['day']})")
    print(f"Time: {event['time']}")
    print(f"Location: {event['location']}")
    print(f"Open to: {event['audience']}")

    if event["common_ground_day"]:
        print("Common Ground Day: YES")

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
    availability = input(
        "General availability (separate with commas): "
    )

    # Turn comma-separated answers into lists.
    skills = [skill.strip() for skill in skills.split(",") if skill.strip()]
    availability = [
        day.strip() for day in availability.split(",") if day.strip()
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

    except ValueError as error:
        print(f"\nError: {error}")


def create_new_event():
    """Collect information and create a community event."""

    print("\n--- Create Community Event ---")

    name = input("Event name: ")
    description = input("Event description: ")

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

    date = input("Event date (YYYY-MM-DD): ")
    time = input("Event time: ")
    location = input("Event location: ")

    print("\nWho can attend?")
    print("1. Data Analytics")
    print("2. Software Engineering")
    print("3. Both cohorts")

    audience_choice = input("Enter 1, 2, or 3: ").strip()

    if audience_choice == "1":
        audience = "Data Analytics"
    elif audience_choice == "2":
        audience = "Software Engineering"
    elif audience_choice == "3":
        audience = "Both"
    else:
        print("Invalid audience selection.")
        return

    try:
        event = create_event(
            name,
            description,
            event_type,
            date,
            time,
            location,
            audience
        )

        print(f"\nEvent created: {event['name']}!")

        if event["common_ground_day"]:
            print("This event is on a Common Ground Day!")

    except ValueError as error:
        print(f"\nError: {error}")


def show_all_students():
    """Display every student profile."""

    students = view_students()

    if not students:
        print("\nNo student profiles found.")
        return

    for student in students:
        display_student(student)


def find_student():
    """Search for a student by name or skill."""

    search_term = input("\nEnter a name or skill: ")

    matches = search_students(search_term)

    if not matches:
        print("\nNo matching students found.")
        return

    for student in matches:
        display_student(student)


def show_all_events():
    """Display all community events."""

    events = view_events()

    if not events:
        print("\nNo events found.")
        return

    for event in events:
        display_event(event)


def show_cohort_events():
    """Display events available to a selected fellowship."""

    print("\n1. Data Analytics")
    print("2. Software Engineering")

    choice = input("Choose a fellowship: ").strip()

    if choice == "1":
        audience = "Data Analytics"
    elif choice == "2":
        audience = "Software Engineering"
    else:
        print("Invalid selection.")
        return

    events = filter_events_by_audience(audience)

    if not events:
        print("\nNo events found for this fellowship.")
        return

    for event in events:
        display_event(event)


def show_cohort():
    """Display students from a selected fellowship."""

    print("\n1. Data Analytics")
    print("2. Software Engineering")

    choice = input("Choose a fellowship: ").strip()

    if choice == "1":
        cohort = "Data Analytics"
    elif choice == "2":
        cohort = "Software Engineering"
    else:
        print("Invalid selection.")
        return

    students = filter_by_cohort(cohort)

    if not students:
        print("\nNo students found in this fellowship.")
        return

    for student in students:
        display_student(student)


def main():
    """Run the COMMON GROUND application."""

    while True:
        print("\n================================")
        print("       COMMON GROUND")
        print("================================")
        print("1. Create student profile")
        print("2. View all students")
        print("3. Search students")
        print("4. Filter by fellowship")
        print("5. Create community event")
        print("6. View all events")
        print("7. Filter events by fellowship")
        print("8. Exit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            create_profile()
        elif choice == "2":
            show_all_students()
        elif choice == "3":
            find_student()
        elif choice == "4":
            show_cohort()
        elif choice == "5":
            create_new_event()
        elif choice == "6":
            show_all_events()
        elif choice == "7":
            show_cohort_events()
        elif choice == "8":
            print("\nThanks for using COMMON GROUND!")
            break
        else:
            print("\nInvalid option. Please choose 1-8.")


if __name__ == "__main__":
    main()
