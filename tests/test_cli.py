import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class CommandLineTests(unittest.TestCase):
    def test_priority_due_and_invalid_date(self):
        with tempfile.TemporaryDirectory() as directory:
            path = str(Path(directory) / "tasks.json")
            base = [sys.executable, "-m", "task_tracker", "--file", path]
            subprocess.run(base + ["add", "Late", "--priority", "high", "--due", "2000-01-01"], check=True, capture_output=True, text=True)
            result = subprocess.run(base + ["list", "--priority", "high", "--overdue"], check=True, capture_output=True, text=True)
            self.assertEqual(result.stdout.strip(), "[ ] 1: Late (priority=high, due=2000-01-01)")
            result = subprocess.run(base + ["add", "Bad", "--due", "invalid"], capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("valid YYYY-MM-DD", result.stderr)

    def test_list_status_filters_and_conflicting_flags(self):
        with tempfile.TemporaryDirectory() as directory:
            path = str(Path(directory) / "tasks.json")
            base = [sys.executable, "-m", "task_tracker", "--file", path]
            for title in ("Read", "Write"):
                subprocess.run(base + ["add", title], check=True, capture_output=True, text=True)
            subprocess.run(base + ["complete", "1"], check=True, capture_output=True, text=True)
            for flag, expected in (("--completed", "[x] 1: Read"),
                                   ("--incomplete", "[ ] 2: Write")):
                with self.subTest(flag=flag):
                    result = subprocess.run(base + ["list", flag], check=True, capture_output=True, text=True)
                    self.assertEqual(result.stdout.strip(), expected)
            result = subprocess.run(base + ["list", "--completed", "--incomplete"],
                                    capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("not allowed", result.stderr)

    def test_add_complete_and_list(self):
        with tempfile.TemporaryDirectory() as directory:
            path = str(Path(directory) / "tasks.json")
            base = [sys.executable, "-m", "task_tracker", "--file", path]
            subprocess.run(base + ["add", "Read"], check=True, capture_output=True, text=True)
            subprocess.run(base + ["complete", "1"], check=True, capture_output=True, text=True)
            result = subprocess.run(base + ["list"], check=True, capture_output=True, text=True)
            self.assertEqual(result.stdout.strip(), "[x] 1: Read")


if __name__ == "__main__":
    unittest.main()
