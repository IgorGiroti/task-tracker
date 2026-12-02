"""JSON persistence for tasks."""

import json
from pathlib import Path


def load_tasks(path):
    path = Path(path)
    if not path.exists():
        return []
    with path.open(encoding="utf-8") as file:
        return json.load(file)


def save_tasks(path, tasks):
    with Path(path).open("w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=2)
        file.write("\n")
