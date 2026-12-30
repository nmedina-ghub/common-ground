
import unittest
import tempfile
from pathlib import Path
from unittest.mock import patch

import students


class TestStudents(unittest.TestCase):

    def setUp(self):
        self.temp_folder = tempfile.TemporaryDirectory()
        self.test_file = Path(self.temp_folder.name) / "students.json"

        self.file_patch = patch.object(
            students,
            "DATA_FILE",
            self.test_file
        )

        self.file_patch.start()

    def tearDown(self):
        self.file_patch.stop()
        self.temp_folder.cleanup()

    def create_test_student(self):
        return students.add_student(
            "Alex Rivera",
            "Data Analytics",
            ["Python", "Excel"],
            "Data Visualization",
            "HTML and CSS",
            [
                {
                    "day": "Monday",
                    "start_time": "4:00 PM",
                    "end_time": "6:00 PM"
                }
            ]
        )

    def test_add_student(self):
        student = self.create_test_student()

        self.assertEqual(student["student_id"], 1)
        self.assertEqual(student["name"], "Alex Rivera")
        self.assertEqual(len(students.view_students()), 1)

    def test_reject_invalid_cohort(self):
        with self.assertRaises(ValueError):
            students.add_student(
                "Alex Rivera",
                "Computer Science",
                ["Python"],
                "Visualization",
                "HTML",
                [
                    {
                        "day": "Monday",
                        "start_time": "4:00 PM",
                        "end_time": "6:00 PM"
                    }
                ]
            )

    def test_reject_invalid_availability(self):
        with self.assertRaises(ValueError):
            students.add_student(
                "Alex Rivera",
                "Data Analytics",
                ["Python"],
                "Visualization",
                "HTML",
                [
                    {
                        "day": "Monday",
                        "start_time": "6:00 PM",
                        "end_time": "4:00 PM"
                    }
                ]
            )

    def test_reject_duplicate_availability_days(self):
        with self.assertRaises(ValueError):
            students.add_student(
                "Alex Rivera",
                "Data Analytics",
                ["Python"],
                "Visualization",
                "HTML",
                [
                    {
                        "day": "Monday",
                        "start_time": "4:00 PM",
                        "end_time": "6:00 PM"
                    },
                    {
                        "day": "Monday",
                        "start_time": "7:00 PM",
                        "end_time": "8:00 PM"
                    }
                ]
            )

    def test_search_student(self):
        self.create_test_student()

        results = students.search_students("Python")

        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["name"], "Alex Rivera")

    def test_filter_by_cohort(self):
        self.create_test_student()

        results = students.filter_by_cohort("Data Analytics")

        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["cohort"], "Data Analytics")


if __name__ == "__main__":
    unittest.main()
