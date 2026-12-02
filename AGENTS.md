# Project instructions

## Project overview

This is a small command-line task tracker for learning and study.
Users can add tasks, list tasks, and mark tasks as completed.
Tasks are stored in a local JSON file.

## Stack and setup

- Language: Python 3.10 or later.
- Dependencies: Python standard library only.
- No installation or build step is required.
- Run commands from the project root.

## Project structure

- `task_tracker/__main__.py`: command-line argument parsing and output.
- `task_tracker/service.py`: task operations and validation.
- `task_tracker/storage.py`: JSON persistence.
- `tests/`: service and command-line tests.

## Implementation constraints

1. Keep the project dependency-free.
2. Preserve existing commands and their behavior.
3. Keep command-line parsing in `__main__.py`.
4. Keep task operations in the service module.
5. Keep JSON reading and writing in the storage module.
6. Preserve existing task data and the JSON record format.
7. Handle invalid input with a clear error message.
8. Keep changes focused on the requested task.
9. Add tests for new behavior and relevant edge cases.
10. Use temporary files in tests; do not modify a user's `tasks.json`.

## Verification

Run the existing and new tests from the project root:

```powershell
python -m unittest discover -s tests -v
```

Check the command-line help:

```powershell
python -m task_tracker --help
```

Report which checks you ran and their results.