# TDD conventions

## Rules

1. Write no unit tests. Test only behavior that an acceptance criterion in `saga/` describes.
2. Write one test for each acceptance criterion. Put two header comments on the test: `# Criterion: <ID>` and `# Level: <integration or e2e>`.
3. Write the failing test first. Run it. It must fail on the assertion. Then write the minimum code that passes. Refactor only when all tests pass.
4. Mark each test with `# Given`, `# When`, `# Then`. Use one When in each test.
5. Declare all inputs and all expected values in Given. Start the name of each expected value with `expected_`.
6. Assert only on public properties, emitted signals, and changes to the scene tree. Never assert on private fields.
7. Use doubles only for time, random numbers, files, and network. Never use a double for a game module.
8. Never delete, skip, or weaken a test to make it pass. Never ignore a flaky test. Fix it.
9. Make each test deterministic. Use a fixed random seed. Count frames. Do not count seconds.
10. Make each test independent. Each test builds its own fixture. Tests share no state.

## Test levels

- `integration`: tests the behavior of one module with its real collaborators.
- `e2e`: tests the real game scenes through the scene runner.

The `saga/` task states the level of each acceptance criterion.



A criterion with the mark `check` has no test. The reviewer checks it by inspection.
