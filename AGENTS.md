# Project instructions

Python 3.10+ command-line task tracker for learning; standard library only.
Run from the project root.

```powershell
python -m task_tracker --help
python -m unittest discover -s tests -v
```

Preserve existing commands and stored records, including older JSON records.
Keep the project dependency-free and use temporary data files in tests.

- [Task behavior and persistence](docs/task-behavior.md): read when changing task rules, CLI behavior, or JSON storage.
- [Verification](docs/verification.md): read when adding or changing behavior or tests.
- [README](README.md): read for user-facing commands, requirements, and the code map.

These instructions derive from the README, current implementation, tests, and the
pre-refactor `AGENTS.md` in commit `ea9554d`. They apply to this repository;
review them when those sources or the corresponding behavior change.
