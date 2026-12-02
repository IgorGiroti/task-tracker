import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class CommandLineTests(unittest.TestCase):
    def test_list_status_options(self):
        with tempfile.TemporaryDirectory() as directory:
            path = str(Path(directory) / "tasks.json")
            base = [sys.executable, "-m", "task_tracker", "--file", path]
            for command in (["add", "Read"], ["add", "Write"], ["complete", "1"]):
                subprocess.run(base + command, check=True, capture_output=True, text=True)
            for option, expected in (("--completed", "[x] 1: Read"),
                                     ("--incomplete", "[ ] 2: Write")):
                with self.subTest(option=option):
                    result = subprocess.run(base + ["list", option], check=True,
                                            capture_output=True, text=True)
                    self.assertEqual(result.stdout.strip(), expected)
            result = subprocess.run(base + ["list", "--completed", "--incomplete"],
                                    capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("not allowed with argument", result.stderr)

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
