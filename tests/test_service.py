import tempfile
import json
import unittest
from datetime import date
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

    def test_lists_tasks_by_completion_status(self):
        first = add_task(self.path, "Read")
        second = add_task(self.path, "Write")
        first = complete_task(self.path, first["id"])
        self.assertEqual(list_tasks(self.path), [first, second])
        self.assertEqual(list_tasks(self.path, completed=True), [first])
        self.assertEqual(list_tasks(self.path, completed=False), [second])

    def test_filter_with_no_matching_tasks(self):
        add_task(self.path, "Read")
        self.assertEqual(list_tasks(self.path, completed=True), [])

    def test_completes_existing_task(self):
        add_task(self.path, "Read")
        complete_task(self.path, 1)
        self.assertTrue(list_tasks(self.path)[0]["completed"])

    def test_missing_task_raises_error(self):
        with self.assertRaises(ValueError):
            complete_task(self.path, 99)

    def test_priority_and_overdue_filters_preserve_legacy_records(self):
        legacy = add_task(self.path, "Legacy")
        late = add_task(self.path, "Late", priority="high", due="2024-01-01")
        done = add_task(self.path, "Done", priority="high", due="2024-01-01")
        complete_task(self.path, done["id"])
        self.assertEqual(list_tasks(self.path, priority="medium"), [legacy])
        self.assertEqual(list_tasks(self.path, priority="high", overdue=True, today=date(2024, 1, 2)), [late])
        self.assertEqual(list_tasks(self.path, overdue=True, today=date(2024, 1, 1)), [])

    def test_invalid_metadata_does_not_write_a_task(self):
        for kwargs in ({"priority": "urgent"}, {"due": "2024-02-30"}, {"due": "20240101"}):
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                add_task(self.path, "Invalid", **kwargs)
        self.assertEqual(list_tasks(self.path), [])

    def test_complete_preserves_older_record_and_extra_data(self):
        original = {"id": 7, "title": "Old task", "completed": False, "note": "keep"}
        self.path.write_text(json.dumps([original]), encoding="utf-8")
        completed = complete_task(self.path, 7)
        self.assertEqual(completed, {**original, "completed": True})
        self.assertEqual(list_tasks(self.path, priority="medium"), [completed])
