---
name: run-tests
description: Use this skill when you run the gdUnit4 tests. It gives the commands for all tests, integration tests, E2E tests, and one suite.
---

# RUN-TESTS

All commands use the script `.claude/scripts/run-tests.sh`.

All tests:

```bash
bash .claude/scripts/run-tests.sh
```

Integration tests only:

```bash
bash .claude/scripts/run-tests.sh integration
```

E2E tests only:

```bash
bash .claude/scripts/run-tests.sh e2e
```

One suite:

```bash
bash .claude/scripts/run-tests.sh res://test/integration/test_player_dash.gd
```

## Result

- Exit code 0: all tests pass.
- Any other exit code: a test fails, a test leaves orphan nodes, or the run did not work. Read the output.
- The script fails when `scripts/` has code and `test/` has no test. Check the number of tests in the output.
- The reports are in `reports/`.
