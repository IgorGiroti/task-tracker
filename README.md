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

Use `--completed` or `--incomplete` with `list` to show only tasks with that status. Without either option, `list` shows all tasks.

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

