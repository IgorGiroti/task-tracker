# Verification

Applies to changes to project behavior and tests. Sources: `README.md`, `tests/`,
and `AGENTS.md` at commit `ea9554d`. Review when the test setup or supported
verification commands change.

- Run `python -m unittest discover -s tests -v` from the project root.
- Use temporary data files in tests so they do not modify a user's `tasks.json`.
- Cover new behavior and relevant edge cases; report checks and results.
- The repository does not currently define lint or static type-checking commands.
