# COMMON GROUND

A student-centered platform connecting Marcy Lab School's Data Analytics and Software Engineering Fellows through events, shared skills, and collaboration.

## About the Project

COMMON GROUND is a Python-based prototype designed to help Data Analytics (DA) and Software Engineering (SWE) Fellows connect outside their individual cohorts.

The goal is to create a shared space where students can meet, exchange skills, ask for help, discover collaboration opportunities, and build relationships.

The current version includes student accounts, profiles, community events, RSVPs, and shared availability. It is an early foundation for a larger platform, not the final product.

## Features

### 1. Accounts and Authentication
- Register, log in, and log out.
- Create a student profile after registration.
- Connect each account to one student profile.
- Return to a personalized dashboard when logging in.
- Switch between accounts.
- Validate usernames, passwords, and duplicate registrations.
- Store passwords using salted PBKDF2-HMAC-SHA256 hashes.

### 2. Student Profiles
- Create a profile with a name and fellowship.
- Share skills, learning goals, and areas where help is needed.
- Add availability for multiple days and time ranges.
- View, search, and filter student profiles.

### 3. Community Events
- Create Project Collaboration and Social Meetup events.
- Set the event audience to DA, SWE, or both fellowships.
- Add descriptions, dates, times, and locations.
- Automatically assign the logged-in student as host.
- View and filter events by fellowship.
- RSVP using your own student profile with Yes, Maybe, or No.
- Update existing RSVPs and view attendance totals.

### 4. Student Availability
- Enter availability for multiple days.
- View schedules across both fellowships.
- Compare schedules to find overlapping time ranges.
- Highlight Monday and Thursday as Common Ground Days.

### 5. Automated Testing
The project uses Python's built-in `unittest` framework to test authentication, student profiles, and events.

**25 automated tests currently pass:**
- 11 authentication tests.
- 8 event tests.
- 6 student tests.

Tests cover account management, profile creation and validation, event creation, filtering, RSVPs, and attendance.

## Technologies Used

- **Python 3** – Main programming language.
- **JSON** – Stores accounts, profiles, events, and RSVP information.
- **Git** – Tracks development changes.
- **GitHub** – Hosts the project repository.
- **Python unittest** – Runs automated tests.

The project uses Python's standard library and does not currently require third-party packages.

## Project Structure

```text
common-ground/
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

### Main Python Files

- **authentication.py** – Handles registration, login, password hashing, and account-to-profile connections.
- **students.py** – Manages student profiles, searching, fellowship filtering, and availability validation.
- **events.py** – Handles event creation, filtering, RSVPs, and attendance.
- **availability.py** – Displays availability and finds overlapping schedules.
- **main.py** – Runs the program and manages the login process and student dashboard.

## Getting Started

### Requirements
- Python 3 installed.
- Git installed.

No additional Python packages are required.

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

Follow the terminal prompts to register or log in. New users will be prompted to create a student profile after registering.

### 4. Run the Automated Tests

From the project folder, run:

```bash
python3 -m unittest discover -s tests -v
```

The terminal will display the results of each test.

## Data Storage and Limitations

COMMON GROUND uses JSON files to save information between program runs:

- `accounts.json` – Account usernames, password salts, password hashes, and linked student IDs.
- `students.json` – Student profiles, skills, learning goals, help requests, and availability.
- `events.json` – Community events and RSVP responses.

This version runs locally in the terminal. It does not use a shared online database, so information does not automatically synchronize between different computers.

This prototype is not intended for real student accounts or sensitive personal information. The repository uses fictional sample data for testing.

## Project Status and Future Development

The current version is an early-stage command-line prototype that demonstrates the main features of COMMON GROUND.

Future development could include:
- A graphical, web-based interface and dashboard.
- More ways to discover students and connect across fellowships.
- Expanded peer support and skill sharing.
- Additional event planning and collaboration tools.
- Direct student communication and notifications.
- A shared online system accessible from different devices.

These features are ideas for future development and are not currently implemented.

The goal is to build on the current foundation and eventually create a more complete student-centered platform.

## Development Process

I developed this project through hands-on Python practice, testing, debugging, and AI-assisted learning.

I used AI tools to understand concepts, troubleshoot errors, and explore solutions. I reviewed and tested suggestions before using them in the project.

The [`docs/BUILD_LOG.md`](docs/BUILD_LOG.md) file documents my development sessions, decisions, challenges, and lessons learned.