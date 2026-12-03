# Lab 2 — Fresh Session Test: baseline

Date: 2026-12-03. Baseline commit: `ea9554d` on `lab-2-fresh-session`.
One new Codex session received the five questions sequentially, using repository files.
The working tree also contained a pre-existing uncommitted change to `LAB_REPORT.md`;
the session therefore did not see a pristine checkout of the commit.

| Question | Rating | Observed answer / evidence | File that should carry the answer |
| --- | --- | --- | --- |
| What is the project? | Confident | Python CLI task tracker for learning, with JSON persistence, task status, priorities and due dates. | `README.md` |
| How is it organized? | Confident | Identified CLI, service, storage and tests, and their responsibilities. | `README.md` |
| How do I run it? | Confident | Python 3.10+, `python -m task_tracker --help`, and add/list/complete examples. | `README.md` |
| How do I verify it? | Confident | Identified `python -m unittest discover -s tests -v`; reported no documented or configured lint or type checks. | `README.md` / `AGENTS.md` |
| What is the current progress / in flight? | Partial | Identified implemented features and the historical Lab 1 report, but found no current development status. Mentioned `tasks.json`, which is application data, not evidence of project work in flight. | A maintained `STATUS.md` or a current-status section in `README.md` |

**Result: 4/5 confident, 1/5 partial.** The agent did not run the test suite during this evaluation. It attempted to check Git for the last answer but reported it could not confirm its state; the assessment relies on its file-based answer. The session reported a recording error after its final response, so this summary preserves the observed results rather than relying on the session transcript alone.

This is the baseline only: no before/after comparison or constraint-compliance experiment has been run yet.
