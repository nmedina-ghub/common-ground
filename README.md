# COMMON GROUND

A student-centered platform connecting Marcy Lab School's Data Analytics and Software Engineering Fellows through events, shared skills, and collaboration.

## About the Project

COMMON GROUND is an early mockup and Python-based prototype designed to help Data Analytics (DA) and Software Engineering (SWE) Fellows at Marcy Lab School connect outside their individual cohorts.

The idea is to create a shared space where students can meet one another, exchange skills, ask for help, discover collaboration opportunities, and build relationships across both fellowships.

This version establishes the foundation of the platform through student accounts, profiles, community events, RSVPs, and shared availability.

The current project is a starting point, not the final vision. The long-term goal is to expand COMMON GROUND into a more complete platform with additional features and a more developed user experience.

## Features

### 1. Student Accounts and Authentication

- Register an account using a username and password.
- Log in and log out of an account.
- Create a student profile after registering.
- Connect each account to one student profile.
- Return to the correct student dashboard when logging back in.
- Switch between accounts by logging out and signing in again.
- Validate usernames, passwords, and duplicate account registrations.
- Store passwords as salted PBKDF2-HMAC-SHA256 hashes instead of plain text.

### 2. Student Profiles

- Create a profile with a name and fellowship.
- Select Data Analytics or Software Engineering.
- Share skills that you can offer other students.
- List current learning goals.
- Identify subjects or skills where you would like help.
- Add availability for multiple days of the week.
- View all student profiles.
- Search for students by name or skill.
- Filter students by fellowship.

### 3. Community Events

- Create Project Collaboration or Social Meetup events.
- Choose whether an event is for Data Analytics, Software Engineering, or both fellowships.
- Include an event description, date, start time, end time, and location.
- Automatically assign the logged-in student as the event host.
- View all community events.
- Filter events based on fellowship.
- Allow students to RSVP using their own student profiles.
- Choose Yes, Maybe, or No as an RSVP response.
- Update an existing RSVP without creating duplicate responses.
- View attendance totals for each event.

### 4. Student Availability

- Add availability for multiple days of the week.
- Enter specific start and end times for each available day.
- View student availability across both fellowships.
- Compare Data Analytics and Software Engineering schedules.
- Identify overlapping time ranges between students from different fellowships.
- Highlight Monday and Thursday as Common Ground Days.

### 5. Automated Testing

- Use Python's built-in `unittest` framework.
- Test authentication and account management.
- Test student profile creation, searching, and validation.
- Test event creation, filtering, RSVP responses, and attendance.
- Check that invalid information is rejected.
- Use temporary test data to avoid changing the project's regular JSON data files during automated tests.

The project currently includes 25 automated tests:
- 11 authentication tests.
- 8 event tests.
- 6 student tests.

## Technologies Used

- **Python 3** – Main programming language.
- **JSON** – Stores student accounts, profiles, events, and RSVP information.
- **Git** – Tracks project changes and development history.
- **GitHub** – Hosts the repository and manages version control.
- **Python unittest** – Runs automated tests.

The project currently uses Python's standard library and does not require additional third-party packages.

## Project Structure

```text
common-ground/
│
├── data/
│   ├── accounts.json
│   ├── events.json
│   └── students.json
│
├── docs/
│   └── BUILD_LOG.md
│
├── tests/
│   ├── test_authentication.py
│   ├── test_events.py
│   └── test_students.py
│
├── .gitignore
├── README.md
├── authentication.py
├── availability.py
├── events.py
├── main.py
└── students.py
```

### Folder Descriptions

- **data/** – Stores account information, student profiles, event information, and RSVP responses in JSON files.
- **docs/** – Contains project documentation and the development build log.
- **tests/** – Contains automated tests for authentication, student profiles, and events.

### Python File Descriptions

- **authentication.py** – Handles account registration, login, password hashing, and connections between accounts and student profiles.
- **availability.py** – Displays student availability and identifies overlapping time slots between the two fellowships.
- **events.py** – Handles event creation, event filtering, RSVP responses, and attendance tracking.
- **main.py** – Runs the program, manages registration and login, and displays the student dashboard.
- **students.py** – Handles student profile creation, profile searching, fellowship filtering, and availability validation.

## Getting Started

### Requirements

- Python 3 installed on your computer.
- Git installed to clone the repository.

No additional Python packages are currently required.

### 1. Clone the Repository

```bash
git clone https://github.com/nmedina-ghub/common-ground.git
```

### 2. Open the Project Folder

```bash
cd common-ground
```

### 3. Run the Program

```bash
python3 main.py
```

Follow the terminal prompts to register a new account or log in with an existing account.

After registering, you will be prompted to create your student profile.

### 4. Run the Automated Tests

From the main project folder, run:

```bash
python3 -m unittest discover -s tests -v
```

Python will run the automated tests and display whether each test passes or fails.

## Data Storage and Limitations

COMMON GROUND currently uses JSON files to save information between program runs.

The three main data files are:

- `accounts.json` – Stores usernames, password salts, password hashes, and linked student IDs.
- `students.json` – Stores student profiles, skills, learning goals, help requests, and availability.
- `events.json` – Stores community events and student RSVP responses.

Because this is a local prototype, the data is stored on the computer running the program. It is not connected to a shared online database, so information does not automatically synchronize between different users' computers.

The repository uses sample and test records. Real student information and real passwords should not be entered into this public prototype.

## Project Status and Future Development

COMMON GROUND is currently an early-stage, local command-line mockup. It serves as a proof of concept for the platform's main ideas and demonstrates how its core features could work.

This version establishes the foundation for a larger project, but it is not the final product.

Future development could include:

- A graphical, web-based interface and dashboard.
- More ways for students to discover and connect with other fellows.
- Expanded peer-support and skill-sharing features.
- Additional event planning and collaboration tools.
- Direct communication between students.
- Notifications and event reminders.
- More complete student profile management.
- A shared online system that allows students to access the platform from different devices.

These are potential future features and are not currently implemented.

The goal is to continue building on this foundation and eventually develop COMMON GROUND into a more complete student-centered platform.

## Development Process

This project was developed through hands-on Python practice, testing, debugging, and AI-assisted learning.

AI tools were used as a learning resource to help understand programming concepts, troubleshoot errors, and explore possible solutions. Code suggestions were reviewed, tested, and adjusted before being included in the project.

The `docs/BUILD_LOG.md` file is intended to document the development process, including decisions, challenges, changes, and lessons learned.