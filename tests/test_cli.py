import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class CommandLineTests(unittest.TestCase):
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
