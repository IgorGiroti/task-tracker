# Lab 2 — Final report

## Objective and setup

Evaluate whether reorganizing the repository's instructions improves a fresh agent's ability to understand the project. The baseline used commit `ea9554d`, with a pre-existing uncommitted change to `LAB_REPORT.md`. A new Codex session answered five questions sequentially using repository files. After the refactor, a second new session answered the same questions.

The second session could see `FRESH_SESSION_BASELINE.md`, including the earlier scores and identified gap. This may have influenced its answers. Both sessions attempted to check Git for the progress question, so the procedure was not limited strictly to reading project files; the baseline session reported it could not confirm Git state.

## Knowledge visibility

The initial sample in `KNOWLEDGE_GAP.md` listed ten decisions found in the repository and none confirmed outside it: **0/10 outside**. This is not an estimate of all external knowledge: external decisions were not independently verified. The initial session could not find a reliable current development status.

## Changes

- Reworked `AGENTS.md` into a short entry point linking to two topic documents, with applicability notes and review conditions.
- Added `docs/task-behavior.md` and `docs/verification.md` for task and persistence rules and verification guidance.
- Added a test that checks completion of a legacy record preserves its existing fields and extra data. The suite passed: **12 tests**.

## Fresh Session Test comparison

| Question | Before | After | Observation |
| --- | --- | --- | --- |
| What is the project? | Confident | Confident | Both sessions identified the Python CLI task tracker and its features. |
| How is it organized? | Confident | Confident | The second session also identified the new `docs/` topic documents. |
| How do I run it? | Confident | Confident | Both provided the Python requirement and commands. |
| How do I verify it? | Confident | Confident | Both identified the test command and absence of configured lint and type checks; the second mentioned temporary test files. |
| What is the current progress / in flight? | Partial | Partial | Neither found an up-to-date record identifying current work. |

**Result: 4/5 confident before and after; zero questions moved to confident.** The second session mentioned a critical testing constraint, but neither session performed a representative implementation task, so changes in constraint compliance were not measured. The added legacy-record test enforces one compatibility rule; it does not show that agents obey instructions more often.

## Conclusion

The refactor made topic guidance available, but this experiment did **not demonstrate a measurable improvement** in the Fresh Session Test. The initial instruction file was already short and the README already answered most questions, limiting the potential benefit. Current progress remains undocumented. One run per condition, the baseline report being visible to the second session, and the different working-tree states limit the comparison.
