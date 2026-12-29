from students import (
    add_student,
    view_students,
    search_students,
    filter_by_cohort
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
        print("5. Exit")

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
            print("\nThanks for using COMMON GROUND!")
            break
        else:
            print("\nInvalid option. Please choose 1-5.")


if __name__ == "__main__":
    main()
