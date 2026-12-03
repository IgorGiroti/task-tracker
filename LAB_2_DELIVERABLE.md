# Lab 2 — Deliverable

## 1. Fresh Session Test scorecard

| Question | Before | After | Evidence / remaining gap |
| --- | --- | --- | --- |
| What is the project? | Confident | Confident | Both sessions identified the Python CLI task tracker and its features. |
| How is it organized? | Confident | Confident | Both identified the CLI, service, storage, and tests; the second also identified the topic docs. |
| How do I run it? | Confident | Confident | Both provided the Python requirement and example commands. |
| How do I verify it? | Confident | Confident | Both identified the test command and the absence of configured lint and type checks. |
| What is the current progress / in flight? | Partial | Partial | Neither found an up-to-date record identifying current development work. |

**Score: 4/5 → 4/5 confident; zero questions moved to confident.** The second session could see the baseline report, so its answers may have been influenced by the first assessment. The baseline working tree also included an uncommitted change to `LAB_REPORT.md`. Neither session performed an implementation task to measure constraint compliance. See [LAB_2_REPORT.md](LAB_2_REPORT.md) for the method and limitations.

## 2. Knowledge visibility gap

**Observed gap: 0/10 = 0%** in the sampled decisions below. No outside decisions were confirmed; this sample does not prove that none exist. Possible conventions about progress tracking, branches, or publication remain unverified and are excluded from the denominator. See [KNOWLEDGE_GAP.md](KNOWLEDGE_GAP.md) for sources and limitations.

| Decision or convention | Classification | Evidence |
| --- | --- | --- |
| Python 3.10 or later | In repository | `README.md`, `AGENTS.md` |
| Standard library only | In repository | `README.md`, `AGENTS.md` |
| Run commands from project root | In repository | `README.md`, `AGENTS.md` |
| JSON storage, defaulting to `tasks.json` | In repository | `README.md`, `task_tracker/storage.py` |
| Preserve older records without optional fields | In repository | `README.md`, `AGENTS.md` |
| Separate CLI, task rules, and persistence | In repository | `README.md`, `AGENTS.md` |
| Default priority is medium | In repository | `README.md`, `task_tracker/service.py` |
| Overdue means incomplete with a due date before the current local date | In repository | `README.md`, `task_tracker/service.py` |
| Verify with `python -m unittest discover -s tests -v` | In repository | `README.md`, `AGENTS.md` |
| Use temporary files in tests | In repository | `AGENTS.md`, `tests/` |

## 3. Refactored instructions and test

- Router: [AGENTS.md](AGENTS.md).
- Topic documents: [task behavior and persistence](docs/task-behavior.md) and [verification](docs/verification.md).
- **Rule converted into a test:** preserve older JSON records and their existing data; `test_complete_preserves_older_record_and_extra_data` verifies this when completing a task.

Verification after the refactor: `python -m unittest discover -s tests -v` — **12 tests passed**.
