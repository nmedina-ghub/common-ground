
import unittest
import tempfile
from pathlib import Path
from unittest.mock import patch

import students
import events


class TestEvents(unittest.TestCase):

    def setUp(self):
        self.temp_folder = tempfile.TemporaryDirectory()

        self.students_file = Path(
            self.temp_folder.name
        ) / "students.json"

        self.events_file = Path(
            self.temp_folder.name
        ) / "events.json"

        self.students_patch = patch.object(
            students,
            "DATA_FILE",
            self.students_file
        )

        self.events_patch = patch.object(
            events,
            "DATA_FILE",
            self.events_file
        )

        self.students_patch.start()
        self.events_patch.start()

        students.save_students([
            {
                "student_id": 1,
                "name": "Alex Rivera",
                "cohort": "Data Analytics",
                "skills": ["Python"],
                "learning": "Visualization",
                "needs_help": "HTML",
                "availability": []
            },
            {
                "student_id": 2,
                "name": "Jordan Lee",
                "cohort": "Software Engineering",
                "skills": ["HTML"],
                "learning": "Python",
                "needs_help": "Pandas",
                "availability": []
            }
        ])

    def tearDown(self):
        self.students_patch.stop()
        self.events_patch.stop()
        self.temp_folder.cleanup()

    def create_test_event(self, audience="Both"):
        return events.create_event(
            "Cross-Cohort Meetup",
            "Meet students from both fellowships.",
            "Social Meetup",
            "2027-01-07",
            "5:00 PM",
            "7:00 PM",
            "Marcy Lab School",
            "Alex Rivera",
            audience
        )

    def test_create_event(self):
        event = self.create_test_event()

        self.assertEqual(event["event_id"], 1)
        self.assertEqual(event["cohort_audience"], "Both")
        self.assertEqual(event["day"], "Thursday")
        self.assertTrue(event["common_ground_day"])

    def test_reject_invalid_event_time(self):
        with self.assertRaises(ValueError):
            events.create_event(
                "Test Event",
                "Testing invalid times.",
                "Social Meetup",
                "2027-01-07",
                "7:00 PM",
                "5:00 PM",
                "Marcy Lab School",
                "Alex Rivera",
                "Both"
            )

    def test_reject_wrong_fellowship(self):
        self.create_test_event("Software Engineering")

        with self.assertRaises(ValueError):
            events.respond_to_event(1, 1, "Yes")

    def test_reject_nonexistent_student(self):
        self.create_test_event("Both")

        with self.assertRaises(ValueError):
            events.respond_to_event(1, 999, "Yes")

    def test_allow_both_fellowships(self):
        self.create_test_event("Both")

        first_response = events.respond_to_event(1, 1, "Yes")
        second_response = events.respond_to_event(1, 2, "Maybe")

        self.assertEqual(first_response, "Yes")
        self.assertEqual(second_response, "Maybe")

    def test_filter_includes_both_events_for_each_cohort(self):
        self.create_test_event("Both")

        da_events = events.filter_events_by_cohort_audience(
            "Data Analytics"
        )

        se_events = events.filter_events_by_cohort_audience(
            "Software Engineering"
        )

        self.assertEqual(len(da_events), 1)
        self.assertEqual(len(se_events), 1)

    def test_update_existing_response(self):
        self.create_test_event("Both")

        events.respond_to_event(1, 1, "Yes")
        events.respond_to_event(1, 1, "Maybe")

        saved_events = events.view_events()

        self.assertEqual(len(saved_events[0]["responses"]), 1)
        self.assertEqual(
            saved_events[0]["responses"][0]["response"],
            "Maybe"
        )

    def test_attendance_counts(self):
        self.create_test_event("Both")

        events.respond_to_event(1, 1, "Yes")
        events.respond_to_event(1, 2, "Maybe")

        attendance = events.get_event_attendance(1)

        self.assertEqual(attendance["Yes"], 1)
        self.assertEqual(attendance["Maybe"], 1)
        self.assertEqual(attendance["No"], 0)


if __name__ == "__main__":
    unittest.main()
