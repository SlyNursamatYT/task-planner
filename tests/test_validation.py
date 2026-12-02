import unittest
from datetime import date

from planner.validation import (
    MAX_TITLE_LENGTH, ValidationError, parse_choice, parse_due_date, validate_title,
)


class ValidateTitleTests(unittest.TestCase):
    def test_strips_spaces(self):
        self.assertEqual(validate_title("  Сдать отчёт  "), "Сдать отчёт")

    def test_empty(self):
        with self.assertRaises(ValidationError):
            validate_title("   ")

    def test_too_long(self):
        with self.assertRaises(ValidationError):
            validate_title("x" * (MAX_TITLE_LENGTH + 1))

    def test_max_length_is_allowed(self):
        self.assertEqual(len(validate_title("x" * MAX_TITLE_LENGTH)), MAX_TITLE_LENGTH)


class ParseDueDateTests(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(parse_due_date("2026-12-31"), date(2026, 12, 31))

    def test_empty_means_no_date(self):
        self.assertIsNone(parse_due_date("  "))

    def test_wrong_format(self):
        with self.assertRaises(ValidationError):
            parse_due_date("31.12.2026")

    def test_nonexistent_date(self):
        with self.assertRaises(ValidationError):
            parse_due_date("2026-02-30")


class ParseChoiceTests(unittest.TestCase):
    ALLOWED = ["low", "medium", "high"]

    def test_case_insensitive(self):
        self.assertEqual(parse_choice(" HIGH ", self.ALLOWED), "high")

    def test_invalid(self):
        with self.assertRaises(ValidationError):
            parse_choice("urgent", self.ALLOWED)


if __name__ == "__main__":
    unittest.main()
