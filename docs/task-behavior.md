# Task behavior and persistence

Applies to changes in `task_tracker/` and the corresponding CLI behavior.
Sources: `README.md`, `task_tracker/`, and `AGENTS.md` at commit `ea9554d`.
Review when the storage format, module responsibilities, or documented commands change.

- Keep command parsing and output in `__main__.py`, task operations and validation in `service.py`, and JSON persistence in `storage.py`.
- Preserve existing commands and JSON records. Records without optional fields remain valid: priority defaults to `medium` and due date is absent.
- Priorities are `low`, `medium`, or `high`; due dates use `YYYY-MM-DD`.
- An overdue task is incomplete and has a due date before the current local date. Filters can be combined.
- Preserve the standard-library-only dependency policy.
