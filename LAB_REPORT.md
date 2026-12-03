# Harness engineering experiment

## Task and setup

The same task was given to a fresh agent session in each run:

> Add an option to list only completed or incomplete tasks, with tests.

Each run started from commit `927e397`. The bare run had no `AGENTS.md`. The harnessed run used the full instructions in [AGENTS.md](AGENTS.md). The ablated run used the same instructions with the verification section removed. The original README already documented the test command, so it was available to the agent in every run.

## Diagnostic log

| Run | Harness state | Runs? | Correct? | Where time went | Guesses observed |
| --- | --- | --- | --- | --- | --- |
| Bare | None | Yes; the test suite ran | Yes, according to the tests: 8 passed | Inspected the project, implemented filters, updated the README, and ran tests. A little over 1 minute. | Chose mutually exclusive `--completed` and `--incomplete` flags; the task did not specify their names or interface. |
| Harnessed | Full minimal harness | Yes; tests and help commands ran | Yes, according to the tests: 8 passed | Read the harness and project files, implemented filters, updated the README, and ran tests and help checks. 57 seconds. | Chose the same flags and mutual exclusion. |
| Ablated | Full harness minus verification section | Yes; the test suite ran | Yes, according to the tests: 8 passed | Inspected the project, implemented filters, updated the README, and ran tests. 50 seconds. | Chose the same flags; included tests for conflicting flags and no matching results. |

## Bare-run layer attribution

No failure is evident from the supplied run output: the agent implemented the feature and reported eight passing tests. The task did not prescribe the filter interface, so the agent's choice of flag names and mutual exclusion belongs to the **instruction layer** as an unspecified detail, not an observed error. No tool, environment, state, or feedback failure was observed in the supplied output; in particular, the bare agent discovered and ran the test command.

## Reflection

All three runs produced similar implementations and reported eight passing tests, so this experiment did not show a correctness improvement from the harness or degradation after removing its verification section. The small codebase and straightforward task may have made the work easy to navigate without a harness, and the existing README provided the test command to every run, but this experiment cannot establish which factors caused the outcome. A useful follow-up would repeat each condition on a more complex task with project-specific rules; the single run per condition, approximate bare-run timing, and different time limits also limit conclusions about performance.
