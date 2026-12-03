# Task tracker

This project is for IA learning/study and experimentation purposes only.

A small command-line task list written in Python. Tasks are stored in a JSON file so they remain available between commands. This project uses only the Python standard library.

## Requirements

Python 3.10 or later.

## Try it

From this folder, run:

```powershell
python -m task_tracker add "Read the lab instructions"
python -m task_tracker add "Choose an experiment task"
python -m task_tracker list
python -m task_tracker complete 1
python -m task_tracker list
python -m task_tracker list --completed
python -m task_tracker list --incomplete
```

Use `--completed` or `--incomplete` with `list` to show only tasks with that status. Without a filter, `list` shows all tasks.

Tasks can also have a priority and a due date:

```powershell
python -m task_tracker add "Submit report" --priority high --due 2030-01-31
python -m task_tracker list --priority high --overdue
```

Priority is `low`, `medium` (the default), or `high`; due dates use `YYYY-MM-DD`. Filters can be combined. `--overdue` selects incomplete tasks with a due date before the current local date. Existing records without these optional fields remain valid and have medium priority and no due date.

By default, data is stored in `tasks.json` in the current directory. Pass `--file PATH` before the command to use another file, for example `python -m task_tracker --file demo.json list`.

## Tests

```powershell
python -m unittest discover -s tests -v
```

## Code map

- `task_tracker/storage.py`: reading and writing task data.
- `task_tracker/service.py`: adding, listing, and completing tasks.
- `task_tracker/__main__.py`: command-line interface.
- `tests/`: tests for the service and command-line interface.

