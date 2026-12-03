# Lab 2 — Knowledge visibility gap

Initial assessment on 2026-12-03, based on the local project files. This table is a sample of identified decisions, not a complete inventory of everything that might be known outside the repository.

| Decision or convention | Evidence | Classification |
| --- | --- | --- |
| Use Python 3.10 or later | `README.md`, `AGENTS.md` | In the repository |
| Use only the standard library | `README.md`, `AGENTS.md` | In the repository |
| Run commands from the project root | `README.md`, `AGENTS.md` | In the repository |
| Store tasks in JSON; use `tasks.json` by default | `README.md`, `task_tracker/storage.py` | In the repository |
| Preserve compatibility with older records without optional fields | `README.md`, `AGENTS.md` | In the repository |
| Separate CLI, task rules, and persistence | `README.md`, `AGENTS.md` | In the repository |
| Default to medium priority when none is specified | `README.md`, `task_tracker/service.py` | In the repository |
| Treat an incomplete task as overdue when its due date precedes the current local date | `README.md`, `task_tracker/service.py` | In the repository |
| Run tests with `python -m unittest discover -s tests -v` | `README.md`, `AGENTS.md` | In the repository |
| Use temporary files in tests | `AGENTS.md`, `tests/` | In the repository |

## Result and limitations

- Sample: **10 decisions**; 10 in the repository; 0 confirmed outside it.
- Observed gap in this sample: **0 ÷ 10 = 0%**. This does not prove that no decisions exist outside the repository: they were not verified in this assessment.
- **Not verified:** whether there is an established convention for recording work in progress, who maintains it, or whether any branching or publishing model has been agreed outside the project. These are excluded from the denominator because the existence of corresponding decisions has not been confirmed.
- The initial test identified a visibility gap around current progress, recorded in `FRESH_SESSION_BASELINE.md`; missing visible information is not proof that it is documented elsewhere.

Review this sample with someone familiar with the project and add confirmed external decisions before treating the percentage as representative.
