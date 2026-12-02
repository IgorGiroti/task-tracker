import tempfile
import unittest
from pathlib import Path

from task_tracker.service import add_task, complete_task, list_tasks


class TaskServiceTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.path = Path(self.directory.name) / "tasks.json"

    def test_adds_tasks_with_unique_ids_and_persists_them(self):
        first = add_task(self.path, "  Read  ")
        second = add_task(self.path, "Write")
        self.assertEqual((first["id"], second["id"]), (1, 2))
        self.assertEqual(first["title"], "Read")
        self.assertEqual(list_tasks(self.path), [first, second])

    def test_rejects_blank_title(self):
        with self.assertRaises(ValueError):
            add_task(self.path, "  ")

    def test_completes_existing_task(self):
        add_task(self.path, "Read")
        complete_task(self.path, 1)
        self.assertTrue(list_tasks(self.path)[0]["completed"])

    def test_lists_tasks_by_completion_status(self):
        add_task(self.path, "Read")
        incomplete = add_task(self.path, "Write")
        completed = complete_task(self.path, 1)
        self.assertEqual(list_tasks(self.path), [completed, incomplete])
        self.assertEqual(list_tasks(self.path, completed=True), [completed])
        self.assertEqual(list_tasks(self.path, completed=False), [incomplete])

    def test_filter_with_no_matches_returns_empty_list(self):
        add_task(self.path, "Read")
        self.assertEqual(list_tasks(self.path, completed=True), [])

    def test_missing_task_raises_error(self):
        with self.assertRaises(ValueError):
            complete_task(self.path, 99)
