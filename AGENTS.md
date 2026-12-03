# Project instructions

Python 3.10+ command-line task tracker; standard library only. Run from this directory.

- Start: `python -m task_tracker --help`
- Verify: `python -m unittest discover -s tests -v`
- Preserve existing commands and JSON records, including older records without optional fields.
- Keep CLI parsing in `task_tracker/__main__.py`, task rules in `service.py`, and persistence in `storage.py`.
- Use temporary data files in tests; cover new behavior and relevant edge cases.
- See [README.md](README.md) for usage and the code map.
