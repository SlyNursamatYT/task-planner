import unittest
from datetime import date, datetime

from planner.models import Priority, Status, Task


class TaskTests(unittest.TestCase):
    def test_defaults(self):
        task = Task(id=1, title="Купить молоко")
        self.assertEqual(task.status, Status.TODO)
        self.assertEqual(task.priority, Priority.MEDIUM)
        self.assertIsNone(task.due_date)
        self.assertEqual(task.description, "")

    def test_is_overdue_without_due_date(self):
        self.assertFalse(Task(id=1, title="a").is_overdue())

    def test_is_overdue_past_due(self):
        task = Task(id=1, title="a", due_date=date(2026, 1, 10))
        self.assertTrue(task.is_overdue(today=date(2026, 1, 11)))

    def test_is_overdue_due_today_is_not_overdue(self):
        task = Task(id=1, title="a", due_date=date(2026, 1, 10))
        self.assertFalse(task.is_overdue(today=date(2026, 1, 10)))

    def test_done_task_is_never_overdue(self):
        task = Task(id=1, title="a", due_date=date(2026, 1, 1), status=Status.DONE)
        self.assertFalse(task.is_overdue(today=date(2026, 2, 1)))

    def test_to_dict_and_back(self):
        task = Task(
            id=5, title="Сдать практику", description="Git и GitHub",
            status=Status.IN_PROGRESS, priority=Priority.HIGH,
            due_date=date(2026, 12, 20), created_at=datetime(2026, 12, 2, 9, 30, 0),
        )
        data = task.to_dict()
        self.assertEqual(data["status"], "in_progress")
        self.assertEqual(data["priority"], "high")
        self.assertEqual(data["due_date"], "2026-12-20")
        self.assertEqual(Task.from_dict(data), task)

    def test_from_dict_uses_defaults(self):
        task = Task.from_dict({"id": "3", "title": "Тест"})
        self.assertEqual(task.id, 3)
        self.assertEqual(task.status, Status.TODO)
        self.assertEqual(task.priority, Priority.MEDIUM)

    def test_from_dict_missing_title(self):
        with self.assertRaises(KeyError):
            Task.from_dict({"id": 1})

    def test_from_dict_invalid_status(self):
        with self.assertRaises(ValueError):
            Task.from_dict({"id": 1, "title": "a", "status": "unknown"})


if __name__ == "__main__":
    unittest.main()
