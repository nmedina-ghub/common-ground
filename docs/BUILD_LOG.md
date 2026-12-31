# COMMON GROUND — Development Build Log

This log documents how I developed COMMON GROUND, the decisions I made, challenges I encountered, and how I used and checked AI assistance.

---

## December 17, 2026 — Project Planning

### What I Worked On
- Planned the project and its goals.
- Created the GitHub repository structure.
- Chose the technologies for the first version.

### Decisions and Reasoning
I chose Python, GitHub, and JSON because they matched my current skills. I wanted to start with the core features before adding more complexity.

### AI Use and Validation
AI suggested technologies I had not learned yet. I compared those suggestions with my skills and decided to leave out SQLite and front-end technologies for now.

---

## December 28, 2026 — Core Features

### What I Worked On
- Built student profiles and community events.
- Added student search and fellowship filtering.
- Created availability and shared availability features.
- Tested the features with fictional student data.

### Decisions and Reasoning
I used Python functions, lists, dictionaries, and JSON files. Students can enter multiple available days and time ranges. I also included Monday and Thursday as Common Ground Days because both fellowships attend in person on those days.

### AI Use and Validation
Some AI-generated code had problems with availability prompts and displaying events. I caught these issues by running the program and testing different menu options. I used AI to revise the code and checked the results myself.

---

## December 29, 2026 — Accounts and Testing

### What I Worked On
- Added account registration, login, and logout.
- Connected accounts to student profiles.
- Created personalized dashboards.
- Added cross-cohort event filtering and RSVPs.
- Created automated tests for authentication, students, and events.

### Decisions and Reasoning
I chose to require students to register and create their own profiles. I kept fictional profiles as test data and used automated and manual tests to check the main features.

### AI Use and Validation
AI suggested connecting new accounts to existing profiles, but I decided students should create their own profiles after registering. I also checked my Git history and found 7 commits, not the 9 AI had identified.

---

## December 30, 2026 — Integration Testing

### What I Worked On
- Tested registration, login, profiles, search, and filtering.
- Created a new SWE profile and an Industry City social meetup.
- Tested event visibility and RSVPs between fellowships.
- Checked attendance and shared availability.
- Restarted the program to test data persistence.

### Decisions and Reasoning
I tested the features together using different student accounts to make sure DA and SWE students could interact. I also restarted the program to confirm that information was saved.

### AI Use and Validation
AI helped me plan tests and identify expected results. I verified everything by running the program, switching accounts, and checking the terminal output. I confirmed that attendance updated correctly, shared events were visible to both fellowships, and data remained saved after restarting.

---

## Testing Summary

- All **25 automated tests passed**.
- Main features worked together during manual testing.
- Cross-cohort event visibility and RSVPs worked.
- Availability comparisons worked with the test profiles.
- Accounts, profiles, events, and attendance remained saved after restarting.

The current prototype has a working foundation that can be expanded with more features and a graphical interface in the future.