
import unittest
import tempfile
from pathlib import Path
from unittest.mock import patch

import authentication


class TestAuthentication(unittest.TestCase):

    def setUp(self):
        self.temp_folder = tempfile.TemporaryDirectory()

        self.test_file = Path(
            self.temp_folder.name
        ) / "accounts.json"

        self.file_patch = patch.object(
            authentication,
            "DATA_FILE",
            self.test_file
        )

        self.file_patch.start()

    def tearDown(self):
        self.file_patch.stop()
        self.temp_folder.cleanup()

    def test_register_account(self):
        account = authentication.register_account(
            "alex123",
            "SecurePass123"
        )

        self.assertEqual(account["account_id"], 1)
        self.assertEqual(account["username"], "alex123")
        self.assertIsNone(account["student_id"])

    def test_reject_duplicate_username(self):
        authentication.register_account(
            "alex123",
            "SecurePass123"
        )

        with self.assertRaises(ValueError):
            authentication.register_account(
                "alex123",
                "AnotherPass123"
            )

    def test_reject_short_username(self):
        with self.assertRaises(ValueError):
            authentication.register_account(
                "ab",
                "SecurePass123"
            )

    def test_reject_invalid_username_characters(self):
        with self.assertRaises(ValueError):
            authentication.register_account(
                "alex 123",
                "SecurePass123"
            )

    def test_reject_short_password(self):
        with self.assertRaises(ValueError):
            authentication.register_account(
                "alex123",
                "short"
            )

    def test_login_success(self):
        authentication.register_account(
            "alex123",
            "SecurePass123"
        )

        account = authentication.login_account(
            "alex123",
            "SecurePass123"
        )

        self.assertEqual(account["username"], "alex123")

    def test_reject_incorrect_password(self):
        authentication.register_account(
            "alex123",
            "SecurePass123"
        )

        with self.assertRaises(ValueError):
            authentication.login_account(
                "alex123",
                "WrongPassword123"
            )

    def test_reject_unknown_username(self):
        with self.assertRaises(ValueError):
            authentication.login_account(
                "unknown123",
                "SecurePass123"
            )

    def test_link_student_profile(self):
        account = authentication.register_account(
            "alex123",
            "SecurePass123"
        )

        updated_account = authentication.link_student_profile(
            account["account_id"],
            1
        )

        self.assertEqual(updated_account["student_id"], 1)

    def test_reject_second_profile_link(self):
        account = authentication.register_account(
            "alex123",
            "SecurePass123"
        )

        authentication.link_student_profile(
            account["account_id"],
            1
        )

        with self.assertRaises(ValueError):
            authentication.link_student_profile(
                account["account_id"],
                2
            )

    def test_get_account_by_id(self):
        account = authentication.register_account(
            "alex123",
            "SecurePass123"
        )

        result = authentication.get_account_by_id(
            account["account_id"]
        )

        self.assertEqual(result["username"], "alex123")


if __name__ == "__main__":
    unittest.main()
